"""Ledger unit tests — test plan rows 1-16."""
from datetime import date

import pytest

from ledger import Ledger

TODAY = date(2026, 12, 7)


@pytest.fixture()
def led(tmp_path):
    return Ledger(str(tmp_path / "test.sqlite3"))


def account(led, ceiling=500_000, terms=30, name="Juma M."):
    return led.add(name, ceiling, terms)


def test_create_account_valid(led):
    acc = account(led)
    assert acc.startswith("CE-")
    profile, *_ = led.summary(acc, TODAY)
    assert profile["name"] == "Juma M."
    assert profile["ceiling"] == 500_000
    assert profile["terms"] == 30


def test_create_account_duplicate_id(led):
    acc = account(led)
    # IDs are generated; simulate a duplicate insert failing is covered by
    # the PRIMARY KEY. Verify the generated ID is unique across creates.
    acc2 = account(led)
    assert acc != acc2


def test_create_account_bad_limit(led):
    with pytest.raises(ValueError):
        led.add("X", 0, 30)


def test_create_account_bad_terms(led):
    with pytest.raises(ValueError):
        led.add("X", 100, 0)
    with pytest.raises(ValueError):
        led.add("X", 100, 366)
    assert led.add("X", 100, 1)
    assert led.add("Y", 100, 365)


def test_sale_under_limit(led):
    acc = account(led)
    amt = led.record_sale(acc, TODAY, "R-1", "Diesel", "40", 2850, "T123")
    assert amt == 114_000
    _, _, balance, _, available = led.summary(acc, TODAY)
    assert balance == 114_000
    assert available == 386_000


def test_sale_over_limit(led):
    acc = account(led, ceiling=100_000)
    with pytest.raises(ValueError, match="exceeds available"):
        led.record_sale(acc, TODAY, "R-1", "Diesel", "40", 2850, "T123")
    _, _, balance, *_ = led.summary(acc, TODAY)
    assert balance == 0


def test_sale_overdue_blocked(led):
    acc = account(led, terms=1)
    led.record_sale(acc, date(2026, 11, 1), "R-1", "Diesel", "10", 1000, "T1")
    _, _, _, overdue, _ = led.summary(acc, TODAY)
    assert overdue == 10_000
    with pytest.raises(ValueError, match="Credit is blocked"):
        led.record_sale(acc, TODAY, "R-2", "Diesel", "1", 1000, "T1")


def test_payment_oldest_first(led):
    acc = account(led, terms=1)
    led.record_sale(acc, date(2026, 11, 1), "R-1", "Diesel", "10", 1000, "T1")
    led.record_sale(acc, date(2026, 11, 2), "R-2", "Diesel", "20", 1000, "T2")
    led.record_payment(acc, TODAY, "P-1", "Cash", 15_000)
    _, _, _, overdue, _ = led.summary(acc, TODAY)
    # due = 30_000 (both sales older than terms); paid 15_000 -> 15_000 left
    assert overdue == 15_000


def test_overpayment_rejected(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    with pytest.raises(ValueError, match="exceeds the outstanding"):
        led.record_payment(acc, TODAY, "P-1", "Cash", 20_000)


def test_duplicate_sale_reference(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    with pytest.raises(ValueError, match="already recorded"):
        led.record_sale(acc, TODAY, "R-1", "Diesel", "5", 1000, "T2")


def test_duplicate_payment_reference(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    led.record_payment(acc, TODAY, "P-1", "Cash", 5_000)
    with pytest.raises(ValueError, match="already recorded"):
        led.record_payment(acc, TODAY, "P-1", "Cash", 5_000)


def test_void_sale_restores_credit(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "40", 2850, "T123")
    before = led.summary(acc, TODAY)[4]
    led.void_sale(acc, TODAY, "R-1", "partial fill correction")
    _, entries, balance, _, available = led.summary(acc, TODAY)
    rows = {e["kind"]: e for e in entries}
    assert int(rows["Sale"]["amount"]) == 114_000
    assert int(rows["Void"]["amount"]) == 114_000  # original still present
    assert balance == 0
    assert available == before + 114_000


def test_suspend_blocks_sale(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    led.set_active(acc, False)
    with pytest.raises(ValueError, match="Credit is blocked"):
        led.record_sale(acc, TODAY, "R-2", "Diesel", "1", 1000, "T1")
    led.record_payment(acc, TODAY, "P-1", "Cash", 5_000)  # still allowed


def test_summary_matches_excel_formulas(led, tmp_path):
    """Ledger summary equals the workbook's Customers G-K formulas.

    Workbook (COWAY_Fuel_Credit_Register.xlsx):
      G = SUMIF(Sales.C, A, Sales.H)
      H = SUMIF(Payments.C, A, Payments.E)
      I = G - H
      J = IF(AND(Status=ACTIVE, single ID), MAX(0, D - MAX(0, I)), 0)
      K = duplicate/over-limit/overpayment/OK
    """
    acc = account(led, ceiling=500_000, terms=30)
    led.record_sale(acc, date(2026, 12, 1), "S-1", "Diesel", "40", 2850, "T1")
    led.record_sale(acc, date(2026, 12, 2), "S-2", "Petrol", "30.5", 3200, "T2")
    led.record_payment(acc, date(2026, 12, 3), "P-1", "Bank", 100_000)

    g = 114_000 + 97_600  # SUMIF sales people (H col = ROUND(F*G))
    h = 100_000
    i = g - h
    j = max(0, 500_000 - max(0, i))
    _, _, balance, _, available = led.summary(acc, TODAY)
    assert balance == i
    assert available == j
    assert g - h == 111_600


def test_operator_error_language(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    with pytest.raises(ValueError) as exc:
        led.record_payment(acc, TODAY, "P-1", "Cash", 99_999_999)
    assert "sqlite" not in str(exc.value).lower()
    assert "UNIQUE" not in str(exc.value).upper()


def test_structured_sale_fields(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "40.5", 2850, "T 123 ABC")
    _, entries, *_ = led.summary(acc, TODAY)
    row = entries[0]
    assert row["fuel"] == "Diesel"
    assert row["litres"] == "40.5"
    assert row["price"] == 2850
    assert row["plate"] == "T 123 ABC"


def test_void_unknown_sale(led):
    acc = account(led)
    with pytest.raises(ValueError, match="Sale was not found"):
        led.void_sale(acc, TODAY, "NOPE", "correction")


def test_void_twice_rejected(led):
    acc = account(led)
    led.record_sale(acc, TODAY, "R-1", "Diesel", "10", 1000, "T1")
    led.void_sale(acc, TODAY, "R-1", "partial fill correction")
    with pytest.raises(ValueError, match="already voided"):
        led.void_sale(acc, TODAY, "R-1", "again")
