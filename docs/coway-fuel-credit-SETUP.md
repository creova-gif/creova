# COWAY Fuel Credit — Single-Station App

One server on the station PC/LAN, one SQLite ledger. No internet
needed at the pump. Scan a card or type the account ID, check the
glanceable credit number, record the sale before dispensing.

## Setup (clean machine, ~5 minutes)

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
# open http://127.0.0.1:8000 in the browser
```

## First sale

1. **Create account** (`/new`) — name, TZS limit, term in days (1–365).
2. **Look up** the account (scan the QR in keyboard mode + Enter), or
   type the ID and press Enter.
3. **Record fuel sale** — receipt number, Petrol/Diesel, litres,
   price per litre, plate. The sale is blocked if the account is
   overdue, suspended, or the total exceeds available credit.
4. **Record payment** — reference + method + amount. Payments apply
   oldest-first for the overdue check.
5. **Void a sale** — same receipt number + a required reason.
   Voids are new entries; past entries are never edited.
6. **Print QR card** — PDF carries only the account ID. Verify the
   driver/vehicle by hand before dispensing.

## Rules the machine enforces

- One operator at a time. No concurrent approvals.
- References are unique per kind. A duplicate is rejected and the
  form stays open for a corrected reference.
- Balances are always re-derived from the ledger (sales − voids −
  payments). Nothing is edited in place.
- An unreachable database blocks everything. Restart the app to
  clear it; never work around it on paper.

## Backup

Close the app, copy `coway_credit.sqlite3`. Restore by copying the
file back before starting the app. The system date on the station PC
drives overdue aging — check it at startup.

## Tests

```sh
.venv/bin/python -m pytest -q
```
