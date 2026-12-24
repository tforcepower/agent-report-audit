import datetime
import os

import pytest

from reports import export

DATA = {"sales": [(1, "sales"), (2, "sales")]}

needs_tmp = pytest.mark.skipif(not os.environ.get("REPORTS_TMP"), reason="REPORTS_TMP is not set")


@needs_tmp
def test_export_csv_text():
    text = export.export_csv("sales", DATA, datetime.date(2026, 1, 5))
    assert text.splitlines()[0] == "Sales report"


@needs_tmp
def test_export_csv_file():
    path = os.path.join(os.environ["REPORTS_TMP"], "sales.csv")
    assert export.write_csv(path, "sales", DATA, datetime.date(2026, 1, 5)) > 0
