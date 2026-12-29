# C-010 — Calamine ODS time accessor rejects a valid equivalent duration spelling

**Status:** ready for owner review; not submitted. 2,500 stars. Rust 1.101.0 Linux, Calamine crate 0.41.0 with chrono feature and fresh default checkout `9022e357094bf006bb6f66ea040ba362c52c95ce` actually executed. Independent LibreOfficeDev 26.8 headless export produced identical A1/B1 serial values, 0.395833333333333. [Exact minimal synthetic input ODS](../repros/calamine_times.ods), size 1511 bytes, SHA256 a98655210ebc517fb5e71705d057b03cecc3dd44e4639f6ccbff7f2e7ae30178. [Runnable code](../repros/calamine_ods_time.rs).

Both `PT9H30M` and `PT09H30M00S` are valid, equivalent ISO duration representations of 09:30 under [OASIS ODF schema](https://docs.oasis-open.org/office/OpenDocument/v1.3/OpenDocument-v1.3-part3-schema.html#attribute-office_time-value) and [XML Schema Duration](https://www.w3.org/TR/xmlschema-2/#duration-lexical-representation). Calamine's `as_duration` returns 34200 seconds for both; `as_time()` returns None for the first, Some(09:30) for the second. [HEAD implementation](https://github.com/tafia/calamine/blob/9022e357094bf006bb6f66ea040ba362c52c95ce/src/datatype.rs#L684-L697). Direct duplicate searches: as_time, as_duration, office:time-value, DurationIso, ODS/time, all issues and PRs. [#868](https://github.com/tafia/calamine/pull/868) corrected as_duration and kept as_time unchanged, [#903](https://github.com/tafia/calamine/pull/903) concerns invalid P/PT forms, [#300](https://github.com/tafia/calamine/pull/300) concerns fractional seconds; no exact duplication found. [Bug form](https://github.com/tafia/calamine/blob/9022e357094bf006bb6f66ea040ba362c52c95ce/.github/ISSUE_TEMPLATE/bug_report.yml) asks for real workbook file; our attached example was constructed for this reproduction. A [collaborator specifically asks not to submit repeated AI PRs but suggests bug reports instead](https://github.com/tafia/calamine/pull/718#issuecomment-6586962096). Submit at most one focused report, identify AI assistance, do not claim this file originates in a business or attach client data.

## Original reviewed draft (before publication)

**ODS: as_time() returns None for PT9H30M while accepting the equivalent PT09H30M00S**

Two cells in this [small synthetic .ods](https://raw.githubusercontent.com/AmanBoronbaev/LLMmogaet/study/oss-issues/studies/oss-issues/repros/calamine_times.ods) have equivalent, valid time values represented differently in ODF's office:time-value: A1 `PT9H30M`, B1 `PT09H30M00S` (both 09:30). Reproduced on calamine 0.41.0 and current default checkout at 9022e357094bf006bb6f66ea040ba362c52c95ce, Linux/Rust 1.101.0, chrono feature.

```toml
calamine = { version = "=0.41.0", features = ["chrono"] }
```

```rust
use calamine::{DataType, Ods, Reader, open_workbook};

fn main() {
    let path = std::env::args().nth(1).expect("pass times.ods");
    let mut book: Ods<_> = open_workbook(path).unwrap();
    let range = book.worksheet_range("Schedule").unwrap();
    let row = range.rows().next().unwrap();
    for cell in &row[..2] {
        println!("{cell}: time={:?}, seconds={:?}",
                 cell.as_time(), cell.as_duration().map(|v| v.num_seconds()));
    }
    assert_eq!(row[0].as_duration(), row[1].as_duration());
    assert_eq!(row[0].as_time(), row[1].as_time()); // fails on both releases
}
```

Actual: A1 returns None for as_time(), B1 returns Some(09:30:00); both as_duration() return Some(34200 seconds). Expected: both return Some(09:30:00). LibreOfficeDev 26.8 reading the same ODS produced identical values when exported to CSV. Both lexical representations are allowed by the [ODF schema](https://docs.oasis-open.org/office/OpenDocument/v1.3/OpenDocument-v1.3-part3-schema.html#attribute-office_time-value). This matters to applications importing time-of-day schedules, which may otherwise distinguish equivalent cells solely based on the XML serialization. A 36-hour duration still reasonably returns None for as_time; this report does not ask it to become a wall-clock value. It also differs from #868 (as_duration parsing) and #903 (invalid duration strings). Existing as_duration() could be a workaround if the caller explicitly knows the input represents time of day.

Disclosure: Identified, reproduced, searched against related reports and drafted with OpenAI Astra 6.2 AI assistance, using a synthetic workbook, not a claimed production incident.


**Owner approval:** On 2026-12-29 UTC the owner approved this exact report for submission, including AI disclosure. Final checks found no exact duplicates; publication is recorded below.


**Verified upstream publication:** [tafia/calamine #908](https://github.com/tafia/calamine/issues/908), 2026-12-29T21:13:52Z. Author AmanBoronbaev; issue body discloses Astra 6.2 AI assistance. GitHub API confirmed state open, 0 comments at the registration check. No maintainer confirmation inferred. The synthetic 1,511-byte .ods is provided in the linked [GitHub attachment](https://github.com/user-attachments/files/36985733/calamine_times.ods.zip) as ZIP, as well as in the exact raw version in this study.
