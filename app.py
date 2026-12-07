"""COWAY fuel credit — single-station web app (Approach A).

One server process on the station PC/LAN, one SQLite ledger file.
No internet required at the pump. Run: python app.py
"""
from datetime import date
from io import BytesIO
from pathlib import Path

from flask import Flask, render_template_string, request, send_file
from waitress import serve

from ledger import Ledger, money

BASE = Path(__file__).resolve().parent
LEDGER = Ledger(BASE / "coway_credit.sqlite3")

app = Flask(__name__)

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>COWAY Fuel Credit</title>
<style>
body{font-family:system-ui,sans-serif;max-width:1000px;margin:24px auto}
.badge{font-weight:700;padding:3px 10px;border:1px solid #333}
.big{font-size:28px;font-weight:800}
table{width:100%;border-collapse:collapse}
th,td{border:1px solid #ccc;padding:6px}
.err{border:2px solid #a00;background:#fff5f5;padding:10px}
.ok{border:2px solid #0a6b0a;background:#f2fbf2;padding:10px}
button{min-height:44px;padding:10px 18px}
input,select{min-height:44px;padding:8px}
</style></head><body>
<h1>COWAY Energies | Fuel Credit</h1>
<form method="post" action="/lookup">
<input name="account" value="{{ acc or '' }}" placeholder="Scan or type account ID" size="26">
<button type="submit">Look up</button>
</form>
<p><a href="/">New account</a> &middot; <a href="/new">Create account</a></p>
{% if error %}<div class="err">{{ error }}</div>{% endif %}
{% if notice %}<div class="ok">{{ notice }}</div>{% endif %}
{% if profile %}
<h2>{{ profile['name'] }} &middot; {{ profile['id'] }}</h2>
<p><span class="badge">{{ status }}</span> &middot; {{ profile['terms'] }}-day terms</p>
<p class="big">Available: {{ avail }}</p>
<p>Limit {{ limit }} &middot; Balance {{ bal }} &middot; Overdue {{ over }}</p>
{% if blocked %}<div class="err"><b>BLOCKED.</b> {{ why }}</div>{% endif %}
<h3>Record sale</h3>
<form method="post" action="/sale">
<input type="hidden" name="account" value="{{ profile['id'] }}">
<input name="reference" placeholder="Receipt number" required>
<select name="fuel"><option>Petrol</option><option>Diesel</option></select>
<input name="litres" placeholder="Litres" required>
<input name="price" placeholder="Price per litre (TZS)" required>
<input name="plate" placeholder="Vehicle registration" required>
<button type="submit" {{ 'disabled' if avail_int == 0 else '' }}>Record fuel sale</button>
</form>
<h3>Record payment</h3>
<form method="post" action="/payment">
<input type="hidden" name="account" value="{{ profile['id'] }}">
<input name="reference" placeholder="Payment reference" required>
<input name="method" placeholder="Method" required>
<input name="amount" placeholder="Amount (TZS)" required>
<button type="submit">Record payment</button>
</form>
<h3>Void a sale</h3>
<form method="post" action="/void">
<input type="hidden" name="account" value="{{ profile['id'] }}">
<input name="reference" placeholder="Receipt number to void" required>
<input name="reason" placeholder="Reason (required)" required>
<button type="submit">Void sale</button>
</form>
<p>
<form method="post" action="/toggle" style="display:inline">
<input type="hidden" name="account" value="{{ profile['id'] }}">
<button type="submit">Suspend / reactivate</button></form>
<a href="/card/{{ profile['id'] }}">Print QR card (PDF)</a>
</p>
<h3>Entries</h3>
<table><tr><th>Date</th><th>Reference</th><th>Type</th><th>Details</th>
<th>Amount</th></tr>
{% for e in rows %}
<tr><td>{{ e['day'] }}</td><td>{{ e['reference'] }}</td><td>{{ e['kind'] }}</td>
<td>{{ detail(e) }}</td><td>{{ amt(e) }}</td></tr>
{% endfor %}</table>
{% endif %}
</body></html>"""

NEW = """<!doctype html><html><head><title>New account</title></head><body>
<h1>New account</h1>
{% if error %}<p style="color:#a00">{{ error }}</p>{% endif %}
<form method="post" action="/new">
<input name="name" placeholder="Customer name" required>
<input name="ceiling" placeholder="Credit limit (TZS)" required>
<input name="terms" placeholder="Payment term in days (1-365)" required>
<button type="submit">Create</button></form>
<p><a href="/">Back</a></p></body></html>"""


def detail(e):
    if e["kind"] == "Sale":
        return (f"{e['fuel'] or ''} · {e['litres'] or ''} L @ "
                f"{money(e['price']) if e['price'] else ''} · {e['plate'] or ''}")
    if e["kind"] == "Void":
        return f"Void: {e['reason'] or ''}"
    return e["method"] or ""


def amt(e):
    return ("−" if e["kind"] == "Void" else "") + money(e["amount"])


def render(acc=None, error=None, notice=None, **ctx):
    ctx.setdefault("error", error)
    ctx.setdefault("notice", notice)
    ctx.setdefault("acc", acc)
    ctx.setdefault("detail", detail)
    ctx.setdefault("amt", amt)
    return render_template_string(PAGE, **ctx)


def show(account, error=None):
    profile, entries, balance, overdue, available = LEDGER.summary(
        account, date.today())
    status = ("Suspended" if not profile["active"]
              else "Overdue" if overdue else "Active")
    blocked = False
    why = ""
    if not profile["active"]:
        blocked, why = True, "Suspended — see owner."
    elif overdue:
        blocked, why = True, "Overdue — pay first."
    elif available == 0:
        blocked, why = True, "No available credit."
    return render(
        error=error, acc=account, profile=profile,
        rows=list(reversed(entries)),
        status=status, blocked=blocked, why=why,
        bal=money(balance), over=money(overdue), avail=money(available),
        limit=money(profile["ceiling"]), avail_int=available)


@app.get("/")
def index():
    return render()


@app.post("/lookup")
def lookup():
    account = request.form.get("account", "").strip()
    if not account:
        return render(error="Enter an account ID.")
    try:
        return show(account)
    except ValueError as exc:
        return render(acc=account, error=str(exc))
    except OSError:
        return render(
            error="Something went wrong reaching the records. "
                  "Restart the app — sales are blocked until this clears.")


@app.get("/new")
def new_form():
    return render_template_string(NEW, error=None)


@app.post("/new")
def new():
    from ledger import parse_integer
    try:
        account = LEDGER.add(
            request.form.get("name", ""),
            parse_integer(request.form.get("ceiling", "")),
            parse_integer(request.form.get("terms", "")))
    except ValueError as exc:
        return render_template_string(NEW, error=str(exc))
    return show(account)


@app.post("/sale")
def sale():
    f = request.form
    try:
        LEDGER.record_sale(
            f.get("account"), date.today(), f.get("reference", ""),
            f.get("fuel", ""), f.get("litres", ""), f.get("price", ""),
            f.get("plate", ""))
    except ValueError as exc:
        return show(f.get("account", ""), error=str(exc)) \
            if f.get("account") else render(error=str(exc))
    return show(f.get("account"))


@app.post("/payment")
def payment():
    f = request.form
    try:
        LEDGER.record_payment(
            f.get("account"), date.today(), f.get("reference", ""),
            f.get("method", ""), f.get("amount", ""))
    except ValueError as exc:
        return show(f.get("account", ""), error=str(exc)) \
            if f.get("account") else render(error=str(exc))
    return show(f.get("account"))


@app.post("/void")
def void():
    f = request.form
    try:
        LEDGER.void_sale(f.get("account"), date.today(),
                         f.get("reference", ""), f.get("reason", ""))
    except ValueError as exc:
        return show(f.get("account", ""), error=str(exc)) \
            if f.get("account") else render(error=str(exc))
    return show(f.get("account"))


@app.post("/toggle")
def toggle():
    account = request.form.get("account", "").strip().upper()
    profile, *_ = LEDGER.summary(account, date.today())
    LEDGER.set_active(account, not profile["active"])
    return show(account)


@app.get("/card/<account>")
def card(account):
    LEDGER.summary(account, date.today())  # must exist
    pdf = BytesIO()
    _card(account, pdf)
    pdf.seek(0)
    return send_file(pdf, download_name=f"{account}.pdf",
                     mimetype="application/pdf")


def _card(account, fileobj):
    from reportlab.graphics import renderPDF
    from reportlab.graphics.barcode.qr import QrCodeWidget
    from reportlab.graphics.shapes import Drawing
    from reportlab.pdfgen import canvas

    pdf = canvas.Canvas(fileobj, pagesize=(270, 190))
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(135, 163, "COWAY ENERGIES LIMITED")
    qr = QrCodeWidget(account, x=80, y=32, barWidth=110, barHeight=110)
    drawing = Drawing(270, 190)
    drawing.add(qr)
    renderPDF.draw(drawing, pdf, 0, 0)
    pdf.setFont("Helvetica", 11)
    pdf.drawCentredString(135, 23, account)
    pdf.save()


if __name__ == "__main__":
    serve(app, host="127.0.0.1", port=8000)
