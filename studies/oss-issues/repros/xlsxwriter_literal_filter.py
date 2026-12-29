"""Inspect ordinary generated spreadsheet filters without installing Excel or writing files.
Install the chosen XlsxWriter release in an isolated environment beforehand; for
the recorded release, python -m pip install XlsxWriter==3.3.7. This script does
not use the network or publish anything.
"""
from io import BytesIO
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import platform
import xlsxwriter

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def saved_rule(expression, *, list_api=False):
    output = BytesIO()
    with xlsxwriter.Workbook(output, {"in_memory": True}) as book:
        sheet = book.add_worksheet()
        sheet.write_column("A1", ["Customer", "Blankson", "Ruiz", "Other"])
        sheet.autofilter("A1:A4")
        if list_api:
            sheet.filter_column_list("A", [expression])
        else:
            sheet.filter_column("A", expression)
    with ZipFile(output) as archive:
        sheet_xml = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    column = sheet_xml.find(f".//{NS}filterColumn")
    if column is None:
        raise AssertionError("The saved worksheet has no filterColumn")
    return [(node.tag.split("}")[-1], dict(node.attrib)) for node in list(column.iter())[1:]]

if __name__ == "__main__":
    print("Python", platform.python_version(), "XlsxWriter", xlsxwriter.__version__)
    for expression in ("x == Blankson", "x == NonBlanks", "x != Blankson", "x == Blanks", "x == Ruiz"):
        print(expression, saved_rule(expression))
    print("literal list:", saved_rule("Blankson", list_api=True))
