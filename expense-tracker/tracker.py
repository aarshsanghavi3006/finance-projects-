"""Summarise spending by category from expenses.csv."""
import csv
from collections import defaultdict
from pathlib import Path

totals = defaultdict(float)
with open(Path(__file__).with_name("expenses.csv"), newline="") as f:
    for row in csv.DictReader(f):
        totals[row["category"]] += float(row["amount"])
grand = sum(totals.values())
for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
    print(f"{cat:12} {amt:10,.0f} {amt/grand:6.1%}")
print(f"{'Total':12} {grand:10,.0f}")
