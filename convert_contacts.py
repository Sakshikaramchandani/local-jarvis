import csv
import json
import re

numbers = {}
with open("data/contacts_export.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name = " ".join(p.strip() for p in [
            row.get("First Name", ""),
            row.get("Middle Name", ""),
            row.get("Last Name", ""),
        ] if p.strip())
        phone = (row.get("Phone 1 - Value") or "").strip()
        if not name or not phone:
            continue
        digits = re.sub(r"\D", "", phone)
        if len(digits) == 10:
            digits = "91" + digits
        numbers[name.lower()] = digits

with open("data/contacts.json", "w", encoding="utf-8") as f:
    json.dump(numbers, f, indent=2, ensure_ascii=False)

print(f"Saved {len(numbers)} contacts")
