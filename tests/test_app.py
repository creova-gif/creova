"""App integration tests — test plan rows 17-20."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@pytest.fixture()
def client(tmp_path, monkeypatch):
    import app as appmod
    from ledger import Ledger

    monkeypatch.setattr(appmod, "LEDGER", Ledger(str(tmp_path / "t.sqlite3")))
    appmod.app.config["TESTING"] = True
    with appmod.app.test_client() as c:
        yield c, appmod.LEDGER


def test_lookup_unknown_id(client):
    c, _ = client
    r = c.post("/lookup", data={"account": "CE-UNKNOWN"})
    assert b"Account ID was not found" in r.data
    assert b"New account" in r.data  # no inline create risk


def test_record_sale_flow(client):
    c, led = client
    acc = led.add("Juma M.", 500_000, 30)
    r = c.post("/sale", data={
        "account": acc, "reference": "R-1", "fuel": "Diesel",
        "litres": "40", "price": "2850", "plate": "T123"})
    assert r.status_code == 200
    assert b"386,000" in r.data  # available after 114,000 sale
    # duplicate reference -> named rejection, balances unchanged
    r2 = c.post("/sale", data={
        "account": acc, "reference": "R-1", "fuel": "Diesel",
        "litres": "10", "price": "1000", "plate": "T1"})
    assert b"already recorded" in r2.data
    _, _, balance, *_ = led.summary(acc, __import__("datetime").date(2026, 12, 7))
    assert balance == 114_000


def test_qr_pdf(client):
    c, led = client
    acc = led.add("Juma M.", 500_000, 30)
    r = c.get(f"/card/{acc}")
    assert r.status_code == 200
    assert r.data[:4] == b"%PDF"
    assert len(r.data) > 1000


def test_error_state(client):
    """DB unreachable -> lookup surfaces an error, never a writable sale."""
    c, led = client
    acc = led.add("Juma M.", 500_000, 30)
    orig = led.summary

    def broken(*a, **k):
        raise OSError("cannot open database file")

    led.summary = broken
    try:
        r = c.post("/lookup", data={"account": acc})
        assert r.status_code in (200, 500)  # never a successful lookup
        assert acc.encode() not in r.data or b"Record fuel sale" not in r.data
    finally:
        led.summary = orig
    # ledger still intact afterwards
    r = c.post("/lookup", data={"account": acc})
    assert b"Available" in r.data


def test_record_payment_and_void_via_http(client):
    c, led = client
    acc = led.add("Juma M.", 500_000, 30)
    led.record_sale(acc, __import__("datetime").date(2026, 12, 7),
                    "R-1", "Diesel", "10", "1000", "T1")
    r = c.post("/payment", data={
        "account": acc, "reference": "P-1", "method": "Cash", "amount": "10000"})
    assert r.status_code == 200
    r = c.post("/void", data={
        "account": acc, "reference": "R-1", "reason": "correction"})
    assert r.status_code == 200
    _, _, balance, *_ = led.summary(acc, __import__("datetime").date(2026, 12, 7))
    assert balance == -10_000  # paid 10k against a voided 10k sale
