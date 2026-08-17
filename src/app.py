"""Flask UI for a mock EC2 inventory. No live AWS keys."""

import json
from pathlib import Path

from flask import Flask, jsonify, render_template_string

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "inventory.json"

app = Flask(__name__)
INVENTORY = json.loads(DATA.read_text(encoding="utf-8"))

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>AWS Inventory Reporter</title>
  <style>
    body { font-family: Segoe UI, sans-serif; background: #0f172a; color: #e2e8f0; margin: 0; padding: 24px; }
    h1 { color: #93c5fd; }
    p { color: #94a3b8; }
    table { width: 100%; border-collapse: collapse; margin-top: 16px; background: #111827; }
    th, td { padding: 10px 12px; text-align: left; border-bottom: 1px solid #1f2937; }
    th { background: #1e293b; color: #93c5fd; }
    .miss { color: #f87171; }
  </style>
</head>
<body>
  <h1>AWS Inventory Reporter</h1>
  <p>Mock EC2 inventory. Missing backups are highlighted. No live AWS credentials.</p>
  <table>
    <thead><tr><th>Id</th><th>Name</th><th>Type</th><th>AZ</th><th>State</th><th>Backup</th></tr></thead>
    <tbody>
      {% for r in rows %}
      <tr>
        <td>{{ r.id }}</td>
        <td>{{ r.name }}</td>
        <td>{{ r.type }}</td>
        <td>{{ r.az }}</td>
        <td>{{ r.state }}</td>
        <td class="{{ 'miss' if not r.backup else '' }}">{{ 'yes' if r.backup else 'missing' }}</td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
"""


@app.get("/health")
def health():
    return jsonify({"status": "ok", "instances": len(INVENTORY)})


@app.get("/api/inventory")
def api_inventory():
    return jsonify(INVENTORY)


@app.get("/")
def dashboard():
    return render_template_string(HTML, rows=INVENTORY)


if __name__ == "__main__":
    app.run(debug=True, port=5406)
