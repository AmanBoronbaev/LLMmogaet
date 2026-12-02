import unittest

import study


def entry(number, group="no", opened="2026-12-03T00:00:00Z"):
    return dict(zip(study.COLUMNS, (
        f"https://github.com/example/project-{number}/pull/{number}", "prospective", opened,
        1000, opened, group, group, "original description", "",
    )))


class StudyTests(unittest.TestCase):
    def test_closed_and_late_merges_are_distinct_from_30_day_merges(self):
        rows = [entry(1), entry(2), entry(3), entry(4, opened="2027-01-03T00:00:00Z")]
        states = [
            ("MERGED", "2027-01-02T00:00:00Z"),
            ("MERGED", "2027-01-02T00:00:01Z"),
            ("CLOSED", None),
            ("OPEN", None),
        ]
        outcomes = {
            r["pr"]: {"state": state, "merged_at": merged, "closed_at": merged}
            for r, (state, merged) in zip(rows, states)
        }
        outcomes[rows[2]["pr"]]["closed_at"] = "2026-12-05T00:00:00Z"
        report = study.render(rows, {"as_of": "2027-01-04T00:00:00Z", "outcomes": outcomes})
        self.assertIn("| Без отметки | 4 | 2 | 1 | 1 | 50.0% | 46 |", report)
        self.assertIn("| Без отметки | 3 | 1 | 33.3% | 1 |", report)

    def test_template_and_edits(self):
        created = "2026-12-03T00:00:00Z"
        pr = {"createdAt": created, "title": "Fix a plot", "body": "Current description",
              "userContentEdits": {"nodes": []}, "timelineItems": {"nodes": []},
              "lastEditedAt": None}
        self.assertEqual(study.classify(pr)[0], "no")
        pr["body"] = "- [ ] AI"
        self.assertEqual(study.classify(pr)[0], "review")
        pr["userContentEdits"]["nodes"] = [{
            "id": "original", "editedAt": created, "deletedAt": None,
            "diff": "AI assistance: OpenAI Codex prepared the example.",
        }]
        self.assertEqual(study.classify(pr), ("yes", "opening author statement", "original"))
        pr["userContentEdits"]["nodes"][0]["diff"] = None
        self.assertEqual(study.classify(pr)[0], "review")

    def test_distinct_repositories_apply_to_the_additional_series(self):
        first = entry(1, opened=study.ADDITIONAL_START)
        same_repo = entry(2) | {"pr": first["pr"].replace("/pull/1", "/pull/2")}
        before = first | {"opened_at": "2026-12-02T15:31:47Z"}
        study.validate([before, same_repo])
        with self.assertRaisesRegex(ValueError, "different repository"):
            study.validate([first, same_repo])

        full = [entry(i, group="yes", opened=study.ADDITIONAL_START) for i in range(1, 51)]
        study.validate(full + [same_repo])
        self.assertEqual(len(study.additional_series(full + [same_repo])), 50)

    def test_quotas_duplicates_history_and_threshold(self):
        valid = [entry(i) for i in range(1, 51)]
        study.validate(valid)
        for invalid in (
            valid + [entry(51)], [entry(1), entry(1)], [entry(1) | {"stars_at_entry": 999}],
            [entry(1, opened="2026-11-18T00:00:00Z") | {"phase": "historical"}],
        ):
            with self.subTest(rows=len(invalid)), self.assertRaises(ValueError):
                study.validate(invalid)
        late = entry(1, "yes", "2026-11-18T00:00:00Z") | {
            "phase": "historical", "opening_label": "no", "stars_at_entry": 334,
        }
        study.validate([late])


if __name__ == "__main__":
    unittest.main()
