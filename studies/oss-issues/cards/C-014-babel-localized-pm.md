# C-014 — Babel parse_time drops localized PM marker emitted by format_time

**Status:** evidence_pending; latest release confirmed, current HEAD source directly inspected but not executed after environment disconnected. Do not post until HEAD is run. 1,475 stars. Babel 2.19.0 (latest published); Linux/Python3.12.16 actually ran public API. [Repro](../repros/babel_localized_pm_roundtrip.py). For 21:43:15:

- ar_EG short: '9:43 م' -> 09:43; medium '9:43:15 م' -> 09:43:15.
- ko_KR short: '오후 9:43' -> 09:43; medium '오후 9:43:15' -> 09:43:15.
- en_US control passed for 21:43.

Expected from matching locale and short/medium format: 21:43 (short) and 21:43:15 (medium). Both input strings are official formatter's output. HEAD 9406446c506924122ae8766e2ae891bb671a8e97 [dates.py](https://github.com/python-babel/babel/blob/9406446c506924122ae8766e2ae891bb671a8e97/babel/dates.py) explicitly checks hardcoded lowercase 'pm' / 'am' rather than locale markers. Therefore source-level evidence confirms the mechanism. However actual HEAD execution remains pending, not claimed. Since Babel source checkout requires importing CLDR data, compare exact HEAD code with matching source/data or generate data, state if used released CLDR data distinct from HEAD. [Public contribution guide](https://github.com/python-babel/babel/blob/master/CONTRIBUTING.md) welcomes bug reports, no AI restriction in inspected files. Searches in all states: parse_time Arabic PM, Korean, localization, day period, AM/PM, parse_time in:title; closest #442 older English period/case errors, #1517 compact digits format, #1129 no seconds. None directly report localization of PM marker in these valid locale-format generated strings; rerun before external submission. No false claim of actual HEAD until executed.
