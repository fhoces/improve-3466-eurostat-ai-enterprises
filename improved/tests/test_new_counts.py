"""Tests with made-up numbers: a file of counts for 2026 under the new activity label must be used, not passed over.
Run: python3 tests/test_new_counts.py"""
import importlib.util, os, tempfile
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("eu", os.path.join(HERE, "..", "code", "01_eu_share.py"))
eu = importlib.util.module_from_spec(spec); spec.loader.exec_module(eu)


def made_up(path, label):
    book = openpyxl.Workbook(); s = book.active
    s.append(["made up"]); s.append(["YEAR", "COUNTRY", "VARIABLE", "SIZEENT", "ACTIVITY", "UNIT", "VALUE", "FLAGS"])
    for year, activity, value in ((2025, "C10TS951XK", 1.0), (2026, label, 2.0)):
        s.append([year, "AT", "ENT", "EGE10", activity, "KENT", value, None])
    book.save(path)


with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "counts.xlsx")
    for label in ("C10TT951XL", "C10-T951_X_L", "C10TS951XK"):
        made_up(f, label)
        c = eu.read_counts(f)
        assert eu.default_year(c, 2026) == 2026, f"counts of 2026 under {label} were passed over"
        assert c[2026, "AT", "GE10"] == 2.0 and c[2025, "AT", "GE10"] == 1.0
    made_up(f, "UNKNOWN")
    try:
        eu.read_counts(f)
    except SystemExit:
        pass
    else:
        raise AssertionError("an unknown label of 2026 did not stop the code")
print("all tests passed")
