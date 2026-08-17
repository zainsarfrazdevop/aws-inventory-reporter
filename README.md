# AWS Inventory Reporter

![Inventory](screenshots/inventory.png)

Flask demo that lists mock EC2 instances, AZ, state, and missing backups. Uses a JSON file so you can run it without AWS keys.

**Stack:** Python, Flask

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/app.py
```

Open http://localhost:5406
