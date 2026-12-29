# C-021 — Math.js format ignores a custom callback for bigint elements

**Status:** evidence_pending until current HEAD runtime has actually been executed. Do not submit until verified on HEAD and final AI-policy/duplicate check. 15,119 stars observed. Latest npm mathjs 15.3.0 actually executed, Node.js (worker environment); current source at b4e83bebb5411630b2278fb9e4737f1999e693ae checked but **not run** because cloud executor disconnected. [Minimal runnable reproduction](../repros/mathjs_bigint_custom_format.cjs).

Actual release:
- `math.format([10n,16n],fmt)` returns `[10, 16]` with callback count 0.
- Same numbers [10,16] return `[0xa, 0x10]` with callback count 2.
- `format(16n,{notation:'hex'})` returns `16` while `format(16,{notation:'hex'})` returns `0x10`. This is a secondary related observation; don't open separate issue.

[Format contract](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/src/function/string/format.js#L74-L79) explicitly describes callback invoked for all numeric elements. Bigint is a supported numerical type. [HEAD util](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/src/utils/string.js#L63-L111) has the apparent same routes; source reading does not substitute for running. Expected: two callback calls and `[0xa, 0x10]` for both arrays; if supported BigInt has intentionally different formatting, docs should describe that limitation instead of claiming all numeric elements. If current HEAD behaves correctly, exclude as already fixed.

All-state searches bigint/format/notation/hex/precision/callback, #3374 arithmetic datatype inconsistency, #3207 implemented bigint, #3508 v16 breaking changes mentions construction not this callback; #3241 map array versus matrix not this behavior. No exact duplicate in observed returns. [CONTRIBUTING](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/CONTRIBUTING.md) mandates AI disclosure/detailed human line-by-line review for code submissions; its issue-specific scope should be rechecked along with pinned issues/discussions and org policy. Do not submit if a human author/test requirement applies to agent-discovered issues.

## Proposed concise draft (DO NOT post before HEAD runtime)

**format(value, callback) does not invoke callback for bigint elements**

The custom callback used by math.format is [documented](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/src/function/string/format.js#L74-L79) as applying to all numeric elements. On 15.3.0, ordinary numbers invoke it while bigint elements do not.

```js
const math = require('mathjs');
let calls = 0;
const fmt = x => { calls++; return '0x' + x.toString(16); };
console.log(math.format([10n,16n],fmt), calls);
calls = 0;
console.log(math.format([10,16],fmt), calls);
console.log(math.format(16n,{notation:'hex'}), math.format(16,{notation:'hex'}));
```

Actual first lines: [10, 16] 0 and [0xa, 0x10] 2. Expected: [0xa, 0x10] 2 for both arrays unless bigint intentionally has a different contract. A related hexadecimal notation option yields 16 rather than 0x10 for the bigint. This matters for preserving custom formatting of precise integer values in reports. The reproduction uses exact small integers so this is not a precision-loss question.

Disclosure: Standalone reproduction and investigation with OpenAI Astra 6.2 AI assistance under the account owner's authorized scope, no claim of personal execution or production use. Add exact current HEAD test result before any submission.
