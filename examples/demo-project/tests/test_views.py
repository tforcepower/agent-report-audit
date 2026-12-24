import datetime
from reports import views

DATA = {k: [(i, k) for i in range(30)] for k in views.TITLES}

def test_sales_title():
    assert views.title("sales") == "Sales report"

def test_sales_rows():
    assert views.sales_rows(DATA)[0] == (0, "sales")

def test_sales_count():
    assert views.row_count("sales", DATA) == 30

def test_sales_pages():
    assert views.page_count("sales", DATA) == 2

def test_sales_context():
    assert views.context("sales", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_stock_title():
    assert views.title("stock") == "Stock report"

def test_stock_rows():
    assert views.stock_rows(DATA)[0] == (0, "stock")

def test_stock_count():
    assert views.row_count("stock", DATA) == 30

def test_stock_pages():
    assert views.page_count("stock", DATA) == 2

def test_stock_context():
    assert views.context("stock", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_returns_title():
    assert views.title("returns") == "Returns report"

def test_returns_rows():
    assert views.returns_rows(DATA)[0] == (0, "returns")

def test_returns_count():
    assert views.row_count("returns", DATA) == 30

def test_returns_pages():
    assert views.page_count("returns", DATA) == 2

def test_returns_context():
    assert views.context("returns", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_orders_title():
    assert views.title("orders") == "Orders report"

def test_orders_rows():
    assert views.orders_rows(DATA)[0] == (0, "orders")

def test_orders_count():
    assert views.row_count("orders", DATA) == 30

def test_orders_pages():
    assert views.page_count("orders", DATA) == 2

def test_orders_context():
    assert views.context("orders", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_customers_title():
    assert views.title("customers") == "Customers report"

def test_customers_rows():
    assert views.customers_rows(DATA)[0] == (0, "customers")

def test_customers_count():
    assert views.row_count("customers", DATA) == 30

def test_customers_pages():
    assert views.page_count("customers", DATA) == 2

def test_customers_context():
    assert views.context("customers", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_suppliers_title():
    assert views.title("suppliers") == "Suppliers report"

def test_suppliers_rows():
    assert views.suppliers_rows(DATA)[0] == (0, "suppliers")

def test_suppliers_count():
    assert views.row_count("suppliers", DATA) == 30

def test_suppliers_pages():
    assert views.page_count("suppliers", DATA) == 2

def test_suppliers_context():
    assert views.context("suppliers", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_payments_title():
    assert views.title("payments") == "Payments report"

def test_payments_rows():
    assert views.payments_rows(DATA)[0] == (0, "payments")

def test_payments_count():
    assert views.row_count("payments", DATA) == 30

def test_payments_pages():
    assert views.page_count("payments", DATA) == 2

def test_payments_context():
    assert views.context("payments", DATA, datetime.date(2026, 1, 5))["pages"] == 2

def test_refunds_title():
    assert views.title("refunds") == "Refunds report"

def test_refunds_rows():
    assert views.refunds_rows(DATA)[0] == (0, "refunds")

def test_refunds_count():
    assert views.row_count("refunds", DATA) == 30

def test_refunds_pages():
    assert views.page_count("refunds", DATA) == 2

def test_refunds_context():
    assert views.context("refunds", DATA, datetime.date(2026, 1, 5))["pages"] == 2
