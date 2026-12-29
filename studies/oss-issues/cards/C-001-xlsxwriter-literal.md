# C-001 · XlsxWriter: фильтр по фамилии Blankson сохраняется как «любая непустая ячейка»

**Статус: submitted. [Реальная заявка XlsxWriter #1257](https://github.com/jmcnamara/XlsxWriter/issues/1257)**, 2026-12-29T20:07:17Z. Владелец аккаунта одобрил публикацию после ознакомления с карточкой. Запуски выполнил помощник; о личном запуске владельцем или проверке в Excel не заявлялось. XlsxWriter: 4 009 звёзд при проверке 29 декабря 2026 UTC. Интерес для пользователя: если экспорт записывает фильтр клиента по фамилии, Excel-файл получает существенно более широкое правило, чем запрашивал автор. Это не утверждение об уязвимости или о том, какие строки автоматически отображаются при открытии.

**Проверка:** Linux x86_64, CPython 3.12.16, XlsxWriter [3.3.7 на PyPI](https://pypi.org/project/XlsxWriter/3.3.7/) ([release commit](https://github.com/jmcnamara/XlsxWriter/commit/c111f6cd1c484381ec1423c9fd7b42fcdccd3204)), отдельно default [98ef1f8](https://github.com/jmcnamara/XlsxWriter/commit/98ef1f82b83302eb34d67f034e9f688f411e5b4c). На релизе и default выполнена запись настоящего XLSX через публичный API. На релизе правило прочитано XML-парсером стандартной библиотеки и независимо openpyxl 3.1.5. Минимальный тест повторён также с установленной 3.3.5. Данные вымышленные. Microsoft Excel и LibreOffice не запускались.

[Запускаемый пример](../repros/xlsxwriter_literal_filter.py) (не меняет файлы): `python studies/oss-issues/repros/xlsxwriter_literal_filter.py`. Коммерческие данные для воспроизведения не нужны.

| Вход | Что фактически сохранено в sheet XML |
|---|---|
| `x == Blankson` | Тот же customFilter `notEqual` и значение один пробел, что у `x == NonBlanks` |
| `x != Blankson` | Тот же фильтр пустых (`blank="1"`), что у `x == Blanks` |
| `x == Ruiz` | Равенство строке `Ruiz` |
| `filter_column_list("A", ["Blankson"])` | Равенство строке `Blankson` (рабочий обход для точного совпадения) |

[Договор](https://xlsxwriter.readthedocs.io/working_with_autofilters.html), [источник в версии](https://github.com/jmcnamara/XlsxWriter/blob/98ef1f82b83302eb34d67f034e9f688f411e5b4c/dev/docs/source/working_with_autofilters.rst#L105-L130): зарезервированы значения `Blanks` и `NonBlanks`; шаблоны для сопоставления по началу строки задаются отдельно. [Ветка обработки токена](https://github.com/jmcnamara/XlsxWriter/blob/98ef1f82b83302eb34d67f034e9f688f411e5b4c/xlsxwriter/worksheet.py#L5615-L5644) проверяет совпадение с **началом** строки, а затем сравнивает полное значение. Результат ошибочен и при явно введённых одиночных фамилиях без wildcard.

**Поиск старых issues и PR** (все статусы, 29.12 UTC). [Blankson — issues](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20Blankson&type=issues) / [PR](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20Blankson&type=pullrequests); [Blanks + autofilter — issues](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20%22Blanks%22%20autofilter&type=issues) / [PR](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20%22Blanks%22%20autofilter&type=pullrequests); [filter_column — issues](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20filter_column&type=issues) / [PR](https://github.com/search?q=repo%3Ajmcnamara%2FXlsxWriter%20filter_column&type=pullrequests). Проверены также NonBlanks и prefix. [#505](https://github.com/jmcnamara/XlsxWriter/issues/505) — полное служебное слово Blanks при OR/в списке; [#886](https://github.com/jmcnamara/XlsxWriter/issues/886) — ручное скрытие строк. [Пояснение мейнтейнера о полном слове Blanks](https://github.com/jmcnamara/XlsxWriter/issues/505#issuecomment-380623595). Это другое поведение. Прямого дубля в проверенном поиске не найдено; перепроверить перед открытием.

**Правила:** [Bug reports and pull requests](https://github.com/jmcnamara/XlsxWriter/blob/98ef1f82b83302eb34d67f034e9f688f411e5b4c/CONTRIBUTING.md#L1-L36) просит актуальную версию и минимальный пример; PR — только по предварительному согласию сопровождающего. [Форма баг-репорта](https://github.com/jmcnamara/XlsxWriter/blob/98ef1f82b83302eb34d67f034e9f688f411e5b4c/.github/ISSUE_TEMPLATE/bug_report.yml) не требует отметки «проверено в Microsoft Excel». Такую отметку не ставить. В README, CONTRIBUTING и шаблонах не найдено отдельного запрета или явного согласия на AI-assisted issues. Это не разрешение на массовую рассылку. Пилот предполагает только одиночную осмысленную подачу с открытой атрибуцией и ответственностью человека.

---

## Pre-publication draft (archived; the verified issue is linked above)

**Title:** Bug: filter_column() saves the nonblank rule for the literal surname Blankson

**Current behavior:** With customer names in A2:A4, `filter_column("A", "x == Blankson")` writes the same condition as `x == NonBlanks`. In the generated worksheet XML both become `<customFilter operator="notEqual" val=" "/>`. The inverse `x != Blankson` writes a blanks-only filter. This report is about the saved rule, not about XlsxWriter hiding rows automatically.

**Expected behavior:** Blankson is an ordinary string, not the reserved value Blanks or NonBlanks. An equality filter should store that name, just as it stores Ruiz. Passing `["Blankson"]` to `filter_column_list` already produces that result.

**Minimal reproducible code:**

```python
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import xlsxwriter

def criterion(expression):
    f = BytesIO()
    with xlsxwriter.Workbook(f, {"in_memory": True}) as workbook:
        ws = workbook.add_worksheet()
        ws.write_column("A1", ["Customer", "Blankson", "Ruiz", "Other"])
        ws.autofilter("A1:A4")
        ws.filter_column("A", expression)
    with ZipFile(f) as archive:
        xml = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    node = xml.find(".//{*}filterColumn")
    return [(part.tag.split("}")[-1], part.attrib) for part in list(node.iter())[1:]]

for expr in ["x == Blankson", "x == NonBlanks", "x == Ruiz"]:
    print(expr, criterion(expr))
```

**Environment / verification:** Linux, CPython 3.12.16; reproduced on XlsxWriter 3.3.7 and main 98ef1f8. The saved rule was inspected as XML; on the release openpyxl 3.1.5 also read the nonblank rule. Microsoft Excel was not used.

**AI assistance:** Astra 6.2 helped identify the behavior, run the reproducer, check earlier reports and draft this description. No claim of manual testing in Excel.


## Verified outcome — maintainer fixed the bug

[Owner acknowledged the report](https://github.com/jmcnamara/XlsxWriter/issues/1257#issuecomment-8198905851) at 20:28:49 UTC. [Actual fix on main](https://github.com/jmcnamara/XlsxWriter/commit/63ff35ec3e81d110317dab1f38e503f259155188) was committed 21:05:58 UTC: exact string membership instead of prefix regex; regression tests include Blankson equality and inequality. Issue closed at 21:06:35 and [owner publicly confirms the fix](https://github.com/jmcnamara/XlsxWriter/issues/1257#issuecomment-8199890237) at 21:06:51, authorAssociation OWNER.

The patch adds #1257 to changelog under **3.3.8 – Unreleased**. Release not counted or claimed. Recorded as substantive human response, confirmed and fixed_default, not as a released fix. From actual issue creation 20:07:17 UTC to fix commit 21:05:58 is 58 minutes 41 seconds.
