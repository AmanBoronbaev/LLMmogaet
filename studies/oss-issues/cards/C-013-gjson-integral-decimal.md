# C-013 — GJSON loses integral precision with decimal/exponent notation

**Status:** submitted under authorized scope. Go1.27.5 on Linux; GJSON v1.22.2 and master 7d337541863e8960fbe235a1aa8802083d5d91ab both actually run by Astra 6.2. Repository 15,572 stars on observation. [Runnable code](../repros/gjson_integral_decimal.go) retains the exact public call used. Captured output on both versions:

```
9007199254740993 valid=true raw=9007199254740993 want=9007199254740993 Int=9007199254740993 Uint=9007199254740993
9007199254740993.0 valid=true raw=9007199254740993.0 want=9007199254740993 Int=9007199254740992 Uint=9007199254740992
9.007199254740993e15 valid=true raw=9.007199254740993e15 want=9007199254740993 Int=9007199254740992 Uint=9007199254740992
42.0 valid=true raw=42.0 want=42 Int=42 Uint=42
```

[README](https://github.com/tidwall/gjson#64-bit-integers) promises all 64 bits for Int/Uint for large JSON integers. #29 and #375 document design; general float Value() issue is different and not being re-raised. #189 general decimal API, #351 Value, #394 overflow, #406 zero padding and #114 scientific notation Value() differ. Search open/closed issue and PR, including decimal Int, scientific notation, exponent, 9007199254740993, no exact reported discrepancy found. Mathematical oracle big.Rat establishes these are integral numbers in range, although the documentation may deliberately only mean lexical integer tokens. Hence ask whether the distinction is intentional; if intentional, an example/limitation documentation would help. Avoid asserting stronger compatibility than established.

[CONTRIBUTING](https://github.com/tidwall/gjson/blob/master/CONTRIBUTING.md) and [maintainer profile guidelines](https://github.com/tidwall#contributing-to-my-software) welcome succinct bug reports with repro, deter drive-by low-effort and verbose messages, no AI prohibition/human-only review requirement identified. Keep submission short; no PR without discussion.

## Short original draft

**Int and Uint round exact integer-valued numbers with decimal or exponent notation**

On v1.22.2 and master 7d337541863e (Go 1.27.5), Int()/Uint() lose precision for equivalent integral JSON numbers written with decimal/exponent notation, while reading the plain integer exactly. Since the [README](https://github.com/tidwall/gjson#64-bit-integers) describes full 64-bit integer support, is this representational distinction intentional?

```go
for _, s := range []string{"9007199254740993", "9007199254740993.0", "9.007199254740993e15"} {
    r := gjson.Get("{\"n\":"+s+"}", "n")
    fmt.Println(s, r.Int(), r.Uint())
}
```

Actual: first 9007199254740993, other two 9007199254740992 (both methods). All three are exact integers 9007199254740993, independently checked with math/big.Rat. The latter two remain valid JSON numbers. If only lexical integer tokens are supported precisely, documenting the distinction would help avoid silently corrupted numeric IDs.

AI disclosure: Standalone reproduction was found, executed and drafted with OpenAI Astra 6.2, under the account owner's scoped authorization; no claim of personal execution or production incident.


**Verified upstream submission:** [GJSON #425](https://github.com/tidwall/gjson/issues/425), 2026-12-29T21:27:00Z. Author AmanBoronbaev, explicit AI assistance, open, 0 comments at registration. No maintainer confirmation inferred.
