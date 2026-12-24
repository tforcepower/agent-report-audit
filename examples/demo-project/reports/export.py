"""CSV export for the reports page (demonstration repository)."""
import csv
import io

from reports import views

HEADER = ("position", "kind")


# The one public function of this module.

def export_csv(kind, data, today=None):
    """Return the report as CSV text.

    The first line is the title, the second the date the report was made,
    then a header row and one row per record.
    """
    ctx = views.context(kind, data, today)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow([ctx["title"]])
    writer.writerow([ctx["date"]])
    writer.writerow(HEADER)
    for row in ctx["rows"]:
        writer.writerow(_clean(row))
    return out.getvalue()


def _clean(row):
    """One record as a list of plain strings."""
    cells = []
    for cell in row:
        cells.append(_cell(cell))
    return cells


def _cell(value):
    """A value as text that is safe to put in a CSV cell.

    A leading =, +, - or @ would be read as a formula by a spreadsheet,
    so such a value gets a single quote in front.
    """
    text = str(value)
    if text[:1] in ("=", "+", "-", "@"):
        return "'" + text
    return text


def write_csv(path, kind, data, today=None):
    """Write the CSV text to a file and return the number of bytes."""
    text = export_csv(kind, data, today)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return len(text.encode("utf-8"))


def row_total(kind, data):
    """Number of data rows the export will hold."""
    return views.row_count(kind, data)

