# C-021 — Math.js format ignores a custom callback for bigint elements

**Status:** validated_policy_held (screening.csv: policy_hold). Release and current HEAD were independently executed and agree. Do not submit: actual use-case requirement is not fulfilled. 15,119 stars observed. Latest npm mathjs 15.3.0 actually executed, Node.js (worker environment); current source at b4e83bebb5411630b2278fb9e4737f1999e693ae was initially inspected only due cloud disconnect; a subsequent independent fresh checkout and execution verified exactly the same results (Node.js 24.24.0, git clone, npm ci --omit=dev --ignore-scripts, import ./src/defaultInstance.js, no source modifications). [Minimal runnable reproduction](../repros/mathjs_bigint_custom_format.cjs).

Actual release and independent HEAD verification:
- `math.format([10n,16n],fmt)` returns `[10, 16]` with callback count 0.
- Same numbers [10,16] return `[0xa, 0x10]` with callback count 2.
- `format(16n,{notation:'hex'})` returns `16` while `format(16,{notation:'hex'})` returns `0x10`. This is a secondary related observation; don't open separate issue.

[Format contract](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/src/function/string/format.js#L74-L79) explicitly describes callback invoked for all numeric elements. Bigint is a supported numerical type. [HEAD util](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/src/utils/string.js#L63-L111) has the apparent same routes; the separate subsequent execution confirms both behavior and controls. Expected: two callback calls and `[0xa, 0x10]` for both arrays; if supported BigInt has intentionally different formatting, docs should describe that limitation instead of claiming all numeric elements. The current HEAD reproduced the same behavior.

All-state searches bigint/format/notation/hex/precision/callback, #3374 arithmetic datatype inconsistency, #3207 implemented bigint, #3508 v16 breaking changes mentions construction not this callback; #3241 map array versus matrix not this behavior. No exact duplicate in observed returns. [CONTRIBUTING](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/CONTRIBUTING.md) mandates AI disclosure/detailed human line-by-line review for code submissions; the real [current issue template](https://github.com/josdejong/mathjs/blob/b4e83bebb5411630b2278fb9e4737f1999e693ae/.github/ISSUE_TEMPLATE/new_issue.md) explicitly requests a few sentences describing actual use of mathjs in the contributor’s own activities due to AI-generated reports. This is a synthetic research example and the account holder’s actual use is not established. We cannot honestly supply that requested context; no external submission attempted.

## Historical technical draft (DO NOT post; personal-use requirement not established)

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

Disclosure: Standalone reproduction and investigation with OpenAI Astra 6.2 AI assistance under the account owner's authorized scope, no claim of personal execution or production use. This draft remained unsubmitted. No real personal-use context was invented.


**Final gate decision:** latest and HEAD outputs: `[10, 16] 0`, `[0xa, 0x10] 2`, `16 0x10` on the tested code. Verified technical observation, but retained only as private research evidence due the actual-use case request in the project’s issue template. No issue was created. This does not count toward the 15 target.
