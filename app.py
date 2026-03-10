from flask import Flask, render_template_string, request, session, redirect

app = Flask(__name__)
app.secret_key = "hemmelig123"

# --- DATA ---
produkter = [
    {"id": 1, "navn": "Hodetelefoner", "pris": 899, "ikon": "🎧"},
    {"id": 2, "navn": "Smartklokke",   "pris": 2499, "ikon": "⌚"},
    {"id": 3, "navn": "Høyttaler",     "pris": 599, "ikon": "🔊"},
]

# --- HTML ---
SIDE = """
<!DOCTYPE html>
<html lang="no">
<head>
  <meta charset="UTF-8">
  <title>TechShop</title>
  <style>
    body { font-family: sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; }
    h1 { color: #333; }
    .produkt { border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin: 12px 0; display: flex; align-items: center; gap: 16px; }
    .ikon { font-size: 2.5rem; }
    .info { flex: 1; }
    .pris { font-weight: bold; color: #2563eb; }
    button { background: #2563eb; color: white; border: none; padding: 8px 16px; border-radius: 6px; cursor: pointer; }
    button:hover { background: #1d4ed8; }
    .kurv { background: #f0f9ff; border: 1px solid #bae6fd; border-radius: 8px; padding: 16px; margin-top: 24px; }
    .melding { background: #dcfce7; border: 1px solid #86efac; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; }
  </style>
</head>
<body>
  <h1>🛒 FotballShop</h1>

  {% if melding %}
  <div class="melding">{{ melding }}</div>
  {% endif %}

  <h2>Produkter</h2>
  {% for p in produkter %}
  <div class="produkt">
    <div class="ikon">{{ p.ikon }}</div>
    <div class="info">
      <strong>{{ p.navn }}</strong><br>
      <span class="pris">{{ p.pris }} kr</span>
    </div>
    <form method="POST" action="/legg-til">
      <input type="hidden" name="id" value="{{ p.id }}">
      <button type="submit">+ Legg i kurv</button>
    </form>
  </div>
  {% endfor %}

  <div class="kurv">
    <h2>🛒 Handlekurv</h2>
    {% if kurv %}
      {% for vare in kurv %}
      <div>{{ vare.ikon }} {{ vare.navn }} — {{ vare.pris }} kr</div>
      {% endfor %}
      <hr>
      <strong>Totalt: {{ total }} kr</strong>
    {% else %}
      <p>Handlekurven er tom.</p>
    {% endif %}
  </div>
</body>
</html>
"""

# --- RUTER ---
@app.route("/")
def forside():
    kurv_ids = session.get("kurv", [])
    kurv = [p for p in produkter for i in kurv_ids if p["id"] == i]
    total = sum(p["pris"] for p in kurv)
    melding = session.pop("melding", None)
    return render_template_string(SIDE, produkter=produkter, kurv=kurv, total=total, melding=melding)

@app.route("/legg-til", methods=["POST"])
def legg_til():
    pid = int(request.form["id"])
    kurv = session.get("kurv", [])
    kurv.append(pid)
    session["kurv"] = kurv
    session["melding"] = "Varen ble lagt i handlekurven!"
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
