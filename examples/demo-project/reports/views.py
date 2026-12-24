"""Report views of the demonstration repository (made for a video; not a real product)."""
import datetime


TITLES = {
    "sales": "Sales report",
    "stock": "Stock report",
    "returns": "Returns report",
    "orders": "Orders report",
    "customers": "Customers report",
    "suppliers": "Suppliers report",
    "payments": "Payments report",
    "refunds": "Refunds report",
}


def sales_rows(data):
    """Rows of the sales report, sorted by the first column."""
    return sorted(data.get("sales", []))


def stock_rows(data):
    """Rows of the stock report, sorted by the first column."""
    return sorted(data.get("stock", []))


def returns_rows(data):
    """Rows of the returns report, sorted by the first column."""
    return sorted(data.get("returns", []))


def orders_rows(data):
    """Rows of the orders report, sorted by the first column."""
    return sorted(data.get("orders", []))


def customers_rows(data):
    """Rows of the customers report, sorted by the first column."""
    return sorted(data.get("customers", []))


def suppliers_rows(data):
    """Rows of the suppliers report, sorted by the first column."""
    return sorted(data.get("suppliers", []))


def payments_rows(data):
    """Rows of the payments report, sorted by the first column."""
    return sorted(data.get("payments", []))


def refunds_rows(data):
    """Rows of the refunds report, sorted by the first column."""
    return sorted(data.get("refunds", []))


def title(kind):
    """Title shown above a report."""
    return TITLES[kind]


def row_count(kind, data):
    """Number of rows a report will show."""
    return len(data.get(kind, []))


def is_empty(kind, data):
    """True when a report has nothing to show."""
    return row_count(kind, data) == 0


def page_count(kind, data, per_page=25):
    """Pages needed for a report."""
    n = row_count(kind, data)
    return max(1, -(-n // per_page))






def context(kind, data, today=None):
    """Values passed to EVERY report template."""
    today = today or datetime.date.today()
    ctx = {"title": title(kind), "rows": data.get(kind, [])}
    ctx["pages"] = page_count(kind, data)
    ctx["empty"] = is_empty(kind, data)
    fmt = "%Y-%m-%d"
    ctx["date"] = today.isoformat()
    ctx["date_format"] = "ISO"
    return ctx
