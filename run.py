#!/usr/bin/env python3
"""
Email System Generator
Creates up to 5 locally-generated email-style identities per run.
This project does NOT create real accounts on Gmail, Outlook, or other providers.
"""

import json
import random
import string
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

MAX_EMAILS = 5
COOLDOWN_HOURS = 5
DATA_FILE = Path("data.json")

def load_data():
    if not DATA_FILE.exists():
        return {"emails": [], "last_run": None}
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"emails": [], "last_run": None}

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

def generate_local_email():
    name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{name}@example.local"

def main():
    data = load_data()

    if data.get("last_run"):
        last = datetime.fromisoformat(data["last_run"])
        now = datetime.now(timezone.utc)
        remaining = timedelta(hours=COOLDOWN_HOURS) - (now - last)
        if remaining.total_seconds() > 0:
            hours = int(remaining.total_seconds() // 3600)
            minutes = int((remaining.total_seconds() % 3600) // 60)
            print(f"Cooldown aktif. Coba lagi sekitar {hours} jam {minutes} menit.")
            return

    count_text = input(f"Jumlah email (1-{MAX_EMAILS}): ").strip()
    try:
        count = int(count_text)
    except ValueError:
        print("Masukkan angka yang valid.")
        return

    if not 1 <= count <= MAX_EMAILS:
        print(f"Maksimal {MAX_EMAILS} email.")
        return

    emails = [generate_local_email() for _ in range(count)]
    data["emails"] = emails
    data["last_run"] = datetime.now(timezone.utc).isoformat()
    save_data(data)

    print("\nEmail lokal berhasil dibuat:")
    for email in emails:
        print(" -", email)

    print("\nCatatan: alamat @example.local adalah identitas simulasi/lokal,")
    print("bukan akun email sungguhan dan tidak dapat menerima email internet.")

if __name__ == "__main__":
    main()
