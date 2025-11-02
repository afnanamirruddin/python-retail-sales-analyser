from conftest import ROOT, run_notebook

BOOK = "bookstore_sales_tracker.ipynb"
CAFE = "cafe_sales_analyser.ipynb"
DAILY = "daily_sales_report.ipynb"


def test_bookstore_sample():
    out = run_notebook(BOOK, ["2", "2", "5", "1", "3", "2", "4"])
    assert "Day 1 sales: RM23.50" in out
    assert "Day 2 sales: RM33.00" in out
    assert "Overall revenue: RM56.50" in out
    assert "Total units sold: 17" in out
    assert "Best-selling product: Pen" in out


def test_bookstore_tie_keeps_first():
    out = run_notebook(BOOK, ["1", "3", "3", "0"])
    assert "Best-selling product: Notebook" in out


def test_bookstore_last_product_can_win():
    out = run_notebook(BOOK, ["1", "0", "0", "4"])
    assert "Best-selling product: Folder" in out
    assert "Overall revenue: RM14.00" in out


def test_bookstore_days_validated():
    out = run_notebook(BOOK, ["0", "1", "1", "1", "1"])
    assert "Enter at least 1 day." in out
    assert "Overall revenue: RM10.50" in out


def test_cafe_sample():
    out = run_notebook(CAFE, ["3", "2", "4", "1", "5"])
    assert "Milo           4    RM 16.00" in out
    assert "Total drinks sold: 15" in out
    assert "Total revenue: RM 49.00" in out


def test_cafe_nothing_sold():
    out = run_notebook(CAFE, ["0"] * 5)
    assert "Total drinks sold: 0" in out
    assert "Total revenue: RM 0.00" in out


def daily(tmp_path, text):
    (tmp_path / "sales.txt").write_text(text)
    return run_notebook(DAILY, [], workdir=tmp_path)


def test_daily_report_shipped_file(tmp_path):
    out = daily(tmp_path, (ROOT / "sales.txt").read_text())
    assert "Sales List: [150, 200, 180, 250, 220]" in out
    assert "Total Sales   : RM1,000.00" in out
    assert "Average Sales : RM200.00" in out
    assert "Highest Sales : RM250.00" in out
    assert "Lowest Sales  : RM150.00" in out


def test_daily_report_thousands(tmp_path):
    out = daily(tmp_path, "1500\n\n2500\n")
    assert "Total Sales   : RM4,000.00" in out


def test_daily_report_empty_file(tmp_path):
    assert "sales.txt has no sales amounts." in daily(tmp_path, "")
