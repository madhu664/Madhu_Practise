import csv
from pathlib import Path

import pytest

DATA_FILE = Path(__file__).resolve().parent.parent / "utils" / "logindata.csv"


def load_login_data():
    rows = []
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(
                pytest.param(
                    row["username"],
                    row["password"],
                    row["expected"],
                    id=row["id"],
                )
            )
    return rows


LOGIN_DATA = load_login_data()
