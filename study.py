"""Collect public PR metadata and reproduce the disclosure study tables."""

import argparse
import csv
import json
import re
import subprocess
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
AUTHOR = "AmanBoronbaev"
START = "2026-12-02T14:56:00Z"
ADDITIONAL_START = "2026-12-02T16:01:51Z"  # gonum/plot #811
ADDITIONAL_TARGET = 50
MIN_STARS = 1000
TARGET = 50
WINDOW = timedelta(days=30)
GROUPS = {"yes": "С отметкой", "no": "Без отметки"}
COLUMNS = [
    "pr", "phase", "opened_at", "stars_at_entry", "checked_at_entry",
    "group", "opening_label", "source", "opening_revision_id",
]
PR_URL = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)/pull/([1-9]\d*)")
# Other wording with a tool name is checked in context before enrollment.
DISCLOSURE = re.compile(
    r"^(?:AI assistance:\s*OpenAI Codex\b|Prepared with assistance from OpenAI Codex\.)",
    re.I | re.M,
)
POSSIBLE = re.compile(
    r"\b(?:AI|A\.I\.|LLMs?|ChatGPT|GPT(?:-?\d[\w.-]*)?|Codex|Copilot|Claude|Gemini|"
    r"Cursor|OpenAI|Anthropic|DeepSeek|Devin|CodeRabbit|Greptile|ИИ|нейросет\w*|"
    r"agentic|agents?)\b|artificial intelligence|language models?|machine.generated|"
    r"(?:generated|assisted|co.authored)[ -]by", re.I,
)


def utcnow():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def instant(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def api(*args):
    command = ["gh", "api", *args]
    transient_errors = ("eof", "connection reset", "timed out", "timeout", "http 502", "http 503", "http 504")
    for attempt in range(3):
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode == 0:
            return json.loads(result.stdout)
        if attempt == 2 or not any(reason in result.stderr.lower() for reason in transient_errors):
            raise RuntimeError(f"GitHub API request failed: {result.stderr.strip()}")
        time.sleep(2 ** attempt)


def fetch(urls, *, opening=False):
    fields = """
        url author {login} createdAt state closedAt mergedAt
    """
    if opening:
        fields += """
            title body lastEditedAt
            commits(first:100) {totalCount nodes{commit{message}}}
            userContentEdits(last:1) {nodes {id editedAt deletedAt diff}}
            timelineItems(first:1,itemTypes:[RENAMED_TITLE_EVENT]) {
              nodes {... on RenamedTitleEvent {previousTitle}}
            }
        """
    urls = sorted(set(urls))
    records = {}
    for start in range(0, len(urls), 10):
        batch = urls[start:start + 10]
        queries = []
        for i, url in enumerate(batch):
            match = PR_URL.fullmatch(url)
            if not match:
                raise ValueError(f"Invalid public PR URL: {url}")
            owner, name, number = match.groups()
            queries.append(
                f'p{i}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)})'
                '{isPrivate stargazerCount owner{login} pullRequest(number:' +
                number + '){' + fields + '}}'
            )
        payload = api("graphql", "-f", "query={" + " ".join(queries) + "}")
        for i, url in enumerate(batch):
            repo = payload["data"][f"p{i}"]
            if not repo or repo["isPrivate"] or repo["owner"]["login"].lower() == AUTHOR.lower():
                raise ValueError(f"Cannot verify a public external repository for {url}")
            pr = repo["pullRequest"]
            if not pr or pr["url"] != url or (pr["author"] or {}).get("login") != AUTHOR:
                raise ValueError(f"Cannot verify author and PR identity for {url}")
            records[url] = pr, repo["stargazerCount"]
    return records


def classify(pr):
    """Use the opening text. Return 'review' when the source needs interpretation."""
    edits = pr["userContentEdits"]["nodes"]
    revision = ""
    if edits:
        first = edits[0]
        if first["editedAt"] != pr["createdAt"] or first["deletedAt"] or first["diff"] is None:
            return "review", "opening unavailable", ""
        body, revision = first["diff"], first["id"]
    elif pr["lastEditedAt"]:
        return "review", "opening unavailable", ""
    else:
        body = pr["body"]
    renames = pr["timelineItems"]["nodes"]
    title = renames[0]["previousTitle"] if renames else pr["title"]
    if DISCLOSURE.search(body):
        return "yes", "opening author statement", revision
    if POSSIBLE.search(title + "\n" + body):
        return "review", "inspect opening text", revision
    return "no", "no opening statement detected", revision


def additional_series(rows):
    eligible = (r for r in rows if r["phase"] == "prospective" and r["opened_at"] >= ADDITIONAL_START)
    return sorted(eligible, key=lambda r: (r["opened_at"], r["pr"]))[:ADDITIONAL_TARGET]


def validate(rows):
    seen = set()
    groups = Counter()
    for row in rows:
        url = row["pr"]
        match = PR_URL.fullmatch(url)
        if not match or match[1].lower() == AUTHOR.lower() or url in seen:
            raise ValueError(f"Unexpected or duplicate PR: {url}")
        seen.add(url)
        historical = row["phase"] == "historical"
        if row["phase"] not in ("historical", "prospective") or historical != (row["opened_at"] < START):
            raise ValueError(f"Invalid phase for {url}")
        group = row["group"]
        if group not in GROUPS or row["opening_label"] not in GROUPS:
            raise ValueError(f"Unknown group for {url}")
        if historical and group != "yes":
            raise ValueError("Only historically attributed PRs are eligible.")
        if not historical and (group != row["opening_label"] or int(row["stars_at_entry"]) < MIN_STARS):
            raise ValueError(f"Ineligible prospective PR: {url}")
        if not row["source"] or instant(row["checked_at_entry"]) < instant(row["opened_at"]):
            raise ValueError(f"Invalid entry metadata for {url}")
        groups[group] += 1
    if max(groups.values(), default=0) > TARGET:
        raise ValueError("Group exceeds 50 PRs.")
    series = additional_series(rows)
    repos = {r["pr"].split("/pull/")[0].lower() for r in series}
    if len(repos) != len(series):
        raise ValueError("The additional series requires a different repository for each PR.")


def register(rows, url, group):
    existing = next((r for r in rows if r["pr"] == url), None)
    if existing:
        if existing["group"] != group:
            raise ValueError("Already registered in a different group.")
        return
    if sum(r["group"] == group for r in rows) >= TARGET:
        raise ValueError("This group already contains 50 PRs.")
    pr, stars = fetch([url], opening=True)[url]
    if pr["createdAt"] < START or stars < MIN_STARS:
        raise ValueError("New registrations are for prospective, eligible PRs.")
    label, source, revision = classify(pr)
    if label == "review" or label != group:
        raise ValueError("Inspect the original title and body before coding this PR. "
                         "Record a contextual decision and its source in the registry.")
    if group == "no":
        commits = pr["commits"]
        if len(commits["nodes"]) != commits["totalCount"] or any(
            POSSIBLE.search(n["commit"]["message"]) for n in commits["nodes"]
        ):
            raise ValueError("Inspect commit attribution before enrolling this PR.")
    rows.append(dict(zip(COLUMNS, (
        url, "prospective", pr["createdAt"], stars, utcnow(), group, label, source, revision,
    ))))


def refresh(rows):
    validate(rows)
    rows.sort(key=lambda row: (row["opened_at"], row["pr"]))
    records = fetch(row["pr"] for row in rows)
    outcomes = {}
    for row in rows:
        pr, _ = records[row["pr"]]
        if pr["createdAt"] != row["opened_at"]:
            raise ValueError(f"Opening timestamp changed: {pr['url']}")
        outcomes[row["pr"]] = {
            "state": pr["state"], "closed_at": pr["closedAt"], "merged_at": pr["mergedAt"],
        }
    snapshot = {"as_of": utcnow(), "outcomes": outcomes}
    report = render(rows, snapshot)
    write_csv(DATA / "registry.csv", rows)
    (DATA / "outcomes.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    (ROOT / "RESULTS.md").write_text(report, encoding="utf-8")


def render(rows, snapshot):
    validate(rows)
    cohort = rows
    outcomes = snapshot["outcomes"]
    if set(outcomes) != {row["pr"] for row in cohort}:
        raise ValueError("Registry and snapshot refer to different PRs")
    stamp = snapshot["as_of"]
    now = instant(stamp)
    series_size = len(additional_series(cohort))
    lines = [
        "# Слияния по группам", "", f"Срез GitHub на {stamp[:10]} в {stamp[11:19]} UTC. "
        f"В выборке **{len(cohort)} из {2 * TARGET} PR**, "
        f"репозиториев — {len({r['pr'].split('/pull/')[0] for r in cohort})}.", "",
        f"В дополнительной серии опубликовано **{series_size} из {ADDITIONAL_TARGET} PR** в разных проектах. "
        "Серия включает код, тесты и документацию начиная с Gonum #811.", "",
        "| Группа исследования | PR | Влиты | Закрыты без слияния | Открыты | Влиты к дате среза | До 50 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    def states(part):
        return Counter(outcomes[row["pr"]]["state"] for row in part)

    for row in cohort:
        outcome = outcomes[row["pr"]]
        if outcome["state"] not in {"OPEN", "CLOSED", "MERGED"} or (
                (outcome["state"] == "MERGED") != bool(outcome["merged_at"])):
            raise ValueError(f"Inconsistent state for {row['pr']}")
        for name in ("closed_at", "merged_at"):
            if outcome[name] and not (instant(row["opened_at"]) <= instant(outcome[name]) <= now):
                raise ValueError(f"Invalid {name} for {row['pr']}")
    for key, name in GROUPS.items():
        part = [r for r in cohort if r["group"] == key]
        n, s = len(part), states(part)
        percent = f"{s['MERGED'] / n:.1%}" if n else "—"
        lines.append(f"| {name} | {n} | {s['MERGED']} | {s['CLOSED']} | {s['OPEN']} | {percent} | {TARGET - n} |")
    all_states = states(cohort)
    lines += ["", f"Влито **{all_states['MERGED']}**, открыто **{all_states['OPEN']}**, "
              f"закрыто без слияния **{all_states['CLOSED']}**. Возраст открытых PR различается.",
              "", "## Слияние за первые 30 суток", "",
              "| Группа | PR с полным окном | Влиты за 30 суток | Доля | Окно ещё идёт |",
              "|---|---:|---:|---:|---:|"]
    def window_counts(part):
        mature = [r for r in part if instant(r["opened_at"]) + WINDOW <= now]
        successes = sum(1 for r in mature if outcomes[r["pr"]]["merged_at"] and
                        instant(outcomes[r["pr"]]["merged_at"]) <= instant(r["opened_at"]) + WINDOW)
        return successes, len(mature)

    rates = {}
    for key, name in GROUPS.items():
        part = [r for r in cohort if r["group"] == key]
        successes, mature = window_counts(part)
        if mature:
            rates[key] = successes / mature
        rate = f"{rates[key]:.1%}" if mature else "—"
        lines.append(f"| {name} | {mature} | {successes} | {rate} | {len(part) - mature} |")
    if len(rates) == 2:
        lines += ["", f"Разница долей (с отметкой минус без отметки) — "
                      f"{100 * (rates['yes'] - rates['no']):+.1f} процентного пункта."]
    else:
        lines += ["", "Для сравнения долей нужно хотя бы одно полное окно наблюдения в каждой группе."]
    lines += ["", "## Состав выборки", "",
              "В колонках за 30 суток знаменатель включает только PR с полным окном наблюдения.", "",
              "| Подвыборка | С отметкой, сейчас | Без отметки, сейчас | С отметкой, за 30 суток | Без отметки, за 30 суток |",
              "|---|---:|---:|---:|---:|"]
    for name, part in (
        ("Исторические PR", [r for r in cohort if r["phase"] == "historical"]),
        ("Новые PR", [r for r in cohort if r["phase"] == "prospective"]),
        ("Группа совпадает с отметкой при открытии", [r for r in cohort if r["group"] == r["opening_label"]]),
        ("Репозитории от 1 000 звёзд при регистрации", [r for r in cohort if int(r["stars_at_entry"]) >= MIN_STARS]),
    ):
        current, fixed_window = [], []
        for key in GROUPS:
            arm = [r for r in part if r["group"] == key]
            current.append(f"{states(arm)['MERGED']} / {len(arm)}" if arm else "—")
            successes, mature = window_counts(arm)
            fixed_window.append(f"{successes} / {mature}" if mature else "—")
        lines.append(f"| {name} | {' | '.join(current + fixed_window)} |")
    lines += ["", "В группе с отметкой есть один исторический PR, где упоминание впервые появилось "
                  "в коммите после открытия. Строка о совпадении групп исключает этот случай.",
              "", "## Публичные PR", "",
              "| PR | Подача, UTC | Атрибуция | Статус |",
              "|---|---|---|---|"]
    state_text = {"MERGED": "Влит", "CLOSED": "Закрыт без слияния", "OPEN": "Открыт"}
    for row in sorted(cohort, key=lambda r: (r["opened_at"], r["pr"]), reverse=True):
        url = row["pr"]
        owner, repo, number = PR_URL.fullmatch(url).groups()
        exposure = "При открытии" if row["opening_label"] == "yes" else "Без отметки при открытии"
        if row["group"] != row["opening_label"]:
            exposure = "В более позднем коммите"
        lines.append(f"| [{owner}/{repo} #{number}]({url}) | {row['opened_at'][:10]} | "
                     f"{exposure} | {state_text[outcomes[url]['state']]} |")
    lines += ["", "[Реестр PR](data/registry.csv) · [Снимок исходов](data/outcomes.json) · "
                  "[Протокол исследования](PROTOCOL.md)", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("report", help="Reproduce the published tables offline.")
    commands.add_parser("refresh", help="Refresh outcomes for registered PRs.")
    add = commands.add_parser("register", help="Register one new contribution made for this study.")
    add.add_argument("pr")
    add.add_argument("--group", choices=list(GROUPS), required=True)
    args = parser.parse_args()
    rows = read_csv(DATA / "registry.csv")
    if args.command == "report":
        print(render(rows, json.loads((DATA / "outcomes.json").read_text())), end="")
    else:
        if args.command == "register":
            register(rows, args.pr, args.group)
        refresh(rows)
