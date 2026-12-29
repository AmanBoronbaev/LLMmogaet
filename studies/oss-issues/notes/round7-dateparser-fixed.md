# Dateparser release regression already fixed on current default branch

Executable reproduction (Python3.12.16):

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from dateparser.search import search_dates
import dateparser
base = datetime(2026, 11, 4, 12, 30, tzinfo=ZoneInfo('America/New_York'))
for aware in [True, False]:
 settings={'RELATIVE_BASE':base,'RETURN_TIME_SPAN':True,'TO_TIMEZONE':'UTC','RETURN_AS_TIMEZONE_AWARE':aware}
 results=search_dates('past 2 days',languages=['en'],settings=settings)
 print(dateparser.__version__, aware, [(name,d.isoformat(),str(d.tzinfo)) for name,d in results])
```

Actual output from released module and then separate fresh checkout (not an assertion from source):

```
cd349a2e47ee1cbcf32dae7a3b7cbd2e7fbfdaac
1.5.1 True [('2 days', '2026-11-02T17:30:00+00:00', "<StaticTzInfo 'UTC'>"), ('past 2 days (start)', '2026-11-02T12:30:00-05:00', 'America/New_York'), ('past 2 days (end)', '2026-11-04T12:30:00-05:00', 'America/New_York')]
1.5.1 False [('2 days', '2026-11-02T17:30:00', 'None'), ('past 2 days (start)', '2026-11-02T12:30:00-05:00', 'America/New_York'), ('past 2 days (end)', '2026-11-04T12:30:00-05:00', 'America/New_York')]
1.5.1 True [('2 days', '2026-11-02T17:30:00+00:00', "<StaticTzInfo 'UTC'>"), ('past 2 days (start)', '2026-11-02T17:30:00+00:00', "<StaticTzInfo 'UTC'>"), ('past 2 days (end)', '2026-11-04T17:30:00+00:00', "<StaticTzInfo 'UTC'>")]
1.5.1 False [('2 days', '2026-11-02T17:30:00', 'None'), ('past 2 days (start)', '2026-11-02T17:30:00', 'None'), ('past 2 days (end)', '2026-11-04T17:30:00', 'None')]
```

The released version wrongly returns the original New York timezone on span boundaries even when `TO_TIMEZONE=UTC` and `RETURN_AS_TIMEZONE_AWARE=False`. However HEAD cd349a2e47ee1cbcf32dae7a3b7cbd2e7fbfdaac correctly converts boundaries (17:30 UTC) and returns naive datetimes when requested. Docs describe these options. Mark fixed before filing, no external issue.
