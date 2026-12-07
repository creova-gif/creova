"""Ledger core for the COWAY fuel credit system (Approach A).

Ported from the single-workstation prototype, with two changes
from /autoplan:
- sale fields (fuel, litres, price, plate) are stored as columns,
  never parsed display strings;
- 'Void' entries cancel a sale (new entry with a reason, never
  an edit); prior rows are immutable.

Money is integer TZS. Litres are Decimal, stored as text.
"""
import sqlite3
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from uuid import uuid4

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    id TEXT PRIMARY KEY, name TEXT NOT NULL,
    ceiling INTEGER NOT NULL CHECK(ceiling > 0),
    terms INTEGER NOT NULL CHECK(terms BETWEEN 1 AND 365),
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY, account TEXT NOT NULL REFERENCES accounts(id),
    day TEXT NOT NULL, reference TEXT NOT NULL COLLATE NOCASE,
    kind TEXT NOT NULL CHECK(kind IN ('Sale','Payment','Void')),
    amount INTEGER NOT NULL CHECK(amount > 0),
    fuel TEXT, litres TEXT, price INTEGER, plate TEXT,
    method TEXT, reason TEXT,
    UNIQUE(kind, reference)
);
"""


def money(value):
    return f"{value:,} TZS"


def parse_positive(value):
    amount = Decimal(str(value).strip())
    if not amount.is_finite() or not 0 < amount <= 1_000_000_000:
        raise ValueError("Enter a positive amount up to 1,000,000,000.")
    return amount


def parse_integer(value):
    amount = parse_positive(value)
    if amount != int(amount):
        raise ValueError("Enter a whole number.")
    return int(amount)


class Ledger:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)

    def add(self, name, ceiling, terms):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Complete every field.")
        ceiling = parse_integer(ceiling)
        terms = parse_integer(terms)
        if not 1 <= terms <= 365:
            raise ValueError("Payment term must be between 1 and 365 days.")
        account = "CE-" + uuid4().hex[:12].upper()
        with self.db:
            self.db.execute(
                "INSERT INTO accounts VALUES (?,?,?,?,1)",
                (account, name.strip(), ceiling, terms),
            )
        return account

    def summary(self, account, today):
        account = (account or "").strip().upper()
        profile = self.db.execute(
            "SELECT * FROM accounts WHERE id=?", (account,)
        ).fetchone()
        if profile is None:
            raise ValueError("Account ID was not found.")
        entries = self.db.execute(
            """SELECT day, reference, kind, amount, fuel, litres, price,
                      plate, method, reason
               FROM entries WHERE account=? ORDER BY id""",
            (account,),
        ).fetchall()
        sales = sum(r["amount"] for r in entries if r["kind"] == "Sale")
        voids = sum(r["amount"] for r in entries if r["kind"] == "Void")
        paid = sum(r["amount"] for r in entries if r["kind"] == "Payment")
        net_sales = sales - voids
        balance = net_sales - paid
        cutoff = (today - timedelta(days=profile["terms"])).isoformat()
        voided = {r["reference"].upper(): r["amount"] for r in entries
                  if r["kind"] == "Void"}
        due = sum(
            r["amount"] - voided.get(r["reference"].upper(), 0)
            for r in entries
            if r["kind"] == "Sale" and r["day"] < cutoff
        )
        overdue = max(0, due - paid)
        available = max(0, profile["ceiling"] - max(0, balance)) \
            if profile["active"] and not overdue else 0
        return profile, entries, balance, overdue, available

    def record_sale(self, account, today, reference, fuel, litres, price,
                    plate):
        """Record a fuel sale. Returns the amount. Blocked unless the
        account is active, has no overdue, and amount <= available."""
        fuel = (fuel or "").strip().title()
        if fuel not in ("Petrol", "Diesel"):
            raise ValueError("Select Petrol or Diesel.")
        plate = (plate or "").strip().upper()
        if not plate:
            raise ValueError("Complete every field.")
        if not (reference or "").strip():
            raise ValueError("Complete every field.")
        litres = parse_positive(litres)
        price = parse_integer(price)
        amount = int((litres * price).quantize(Decimal("1"),
                                                rounding=ROUND_HALF_UP))
        if not 0 < amount <= 1_000_000_000:
            raise ValueError("Sale total is outside the supported range.")
        account = (account or "").strip().upper()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            profile, _, _, overdue, available = self.summary(account, today)
            if not profile["active"] or overdue:
                raise ValueError("Credit is blocked for this account.")
            if amount > available:
                raise ValueError("Purchase exceeds available credit.")
            try:
                self.db.execute(
                    """INSERT INTO entries(account,day,reference,kind,amount,
                       fuel,litres,price,plate)
                       VALUES (?,?,?,'Sale',?,?,?,?,?)""",
                    (account, today.isoformat(), reference.strip(), amount,
                     fuel, format(litres.normalize(), "f"), price, plate),
                )
            except sqlite3.IntegrityError:
                raise ValueError(
                    "Reference already recorded — check the number.") from None
        return amount

    def record_payment(self, account, today, reference, method, amount):
        if not (reference or "").strip() or not (method or "").strip():
            raise ValueError("Complete every field.")
        amount = parse_integer(amount)
        account = (account or "").strip().upper()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            _, _, balance, _, _ = self.summary(account, today)
            if amount > balance:
                raise ValueError("Payment exceeds the outstanding balance.")
            try:
                self.db.execute(
                    """INSERT INTO entries(account,day,reference,kind,amount,
                       method) VALUES (?,?,?,'Payment',?,?)""",
                    (account, today.isoformat(), reference.strip(), amount,
                     method.strip()),
                )
            except sqlite3.IntegrityError:
                raise ValueError(
                    "Reference already recorded — check the number.") from None
        return amount

    def void_sale(self, account, today, reference, reason):
        if not (reason or "").strip():
            raise ValueError("A reason is required to void a sale.")
        reference = (reference or "").strip()
        if not reference:
            raise ValueError("Complete every field.")
        account = (account or "").strip().upper()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            self.summary(account, today)  # account must exist
            original = self.db.execute(
                """SELECT amount FROM entries
                   WHERE account=? AND reference=? COLLATE NOCASE
                   AND kind='Sale'""",
                (account, reference),
            ).fetchone()
            if original is None:
                raise ValueError("Sale was not found for this account.")
            try:
                self.db.execute(
                    """INSERT INTO entries(account,day,reference,kind,amount,
                       reason) VALUES (?,?,?,'Void',?,?)""",
                    (account, today.isoformat(), reference,
                     original["amount"], reason.strip()),
                )
            except sqlite3.IntegrityError:
                raise ValueError(
                    "Sale already voided — check the reference.") from None
        return original["amount"]

    def set_active(self, account, active):
        account = (account or "").strip().upper()
        with self.db:
            cur = self.db.execute(
                "UPDATE accounts SET active=? WHERE id=?",
                (1 if active else 0, account),
            )
        return cur.rowcount > 0
