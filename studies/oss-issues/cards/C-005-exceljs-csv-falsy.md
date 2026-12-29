# C-005 — ExcelJS CSV discards cached falsy formula results

**Status:** submitted with owner approval. Identified and reproduced by Astra 6.2. 2026-12-29T20:31:07.432Z.

- 15,541 stars observed; Node 24.24.0, ExcelJS 4.4.0 and checkout [HEAD 5bed18b](https://github.com/exceljs/exceljs/blob/5bed18b45e824f409b08456b59b87430ded023ab/lib/csv/csv.js#L129-L136) actually executed. [Repro](../repros/exceljs_csv_falsy_formula.cjs).
- [Formula docs](https://github.com/exceljs/exceljs/blob/5bed18b45e824f409b08456b59b87430ded023ab/README.md#formula-value) support result values supplied to formulas. CSV is a separate serialization issue, not formula calculation. [#2943](https://github.com/exceljs/exceljs/issues/2943) and [#3048](https://github.com/exceljs/exceljs/pull/3048) address copying Cell.value. Worker applied the exact one-line change from #3048 to the local official HEAD and verified that although Cell.value now includes result 0/false, CSV still emits empty entries for them. Searches across issues/PRs all states: in:title csv formula, in:title csv result, "value.result" "csv", "falsy" "formula".
- [Bug template](https://github.com/exceljs/exceljs/blob/master/.github/ISSUE_TEMPLATE/bug_report.md) asks version, steps, expected, possible solution. No human-only or AI restriction found in reviewed root files, README, .github and bug template. Final owner approval and recheck required; no blanket permission inferred.

## Original reviewed draft (before publication)

**[BUG] CSV export drops cached 0 and false formula results**

ExcelJS 4.4.0, Node.js 24.24.0, also reproduced on the current default branch at `5bed18b45e824f409b08456b59b87430ded023ab`.

Exporting a worksheet to CSV loses a formula's cached numeric zero and Boolean false, even though both corresponding literal cell values are preserved and the formula cells expose the correct cached result. This is especially confusing when a number represents a zero stock balance or false is a meaningful flag; blanks cannot be distinguished from those values.

```js
const ExcelJS=require('exceljs'); (async()=>{const w=new ExcelJS.Workbook();const s=w.addWorksheet('Results');const r=s.addRow([0,{formula:'1-1',result:0},false,{formula:'1=2',result:false},1,{formula:'1+0',result:1},true,{formula:'1=1',result:true}]);console.log(r.getCell(2).result,r.getCell(4).result,(await w.csv.writeBuffer()).toString());})();
```

Actual: formula results printed are `0 false`, then the CSV row is `0,,false,,1,1,true,true`. Expected: `0,0,false,false,1,1,true,true`.

The CSV mapper falls back on an empty string using `value.result || ''` ([here](https://github.com/exceljs/exceljs/blob/5bed18b45e824f409b08456b59b87430ded023ab/lib/csv/csv.js#L129-L136)). This is distinct from the closely related #2943 / #3048: applying that PR's change to the loaded checkout made the copied formula objects retain zero/false but did not change the CSV behavior. Preserving defined values instead of testing truthiness should avoid making a cached 0 or false indistinguishable from no result; both need regression coverage. A present formula result is supplied explicitly; Excel recalculation is not required for this example.

Disclosure: The issue was identified, reproduced, checked against related reports, and drafted with OpenAI Astra 6.2 AI assistance. The example is a standalone reproduction, not a claim of a production incident.


**Upstream publication:** [exceljs/exceljs #3147](https://github.com/exceljs/exceljs/issues/3147), 2026-12-29T20:37:33Z. Owner approved. Verified via GitHub API, account AmanBoronbaev, explicit AI disclosure. State open; 0 comments at registration. No maintainer confirmation inferred.
