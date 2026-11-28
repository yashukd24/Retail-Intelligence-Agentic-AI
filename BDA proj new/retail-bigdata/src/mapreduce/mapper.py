#!/usr/bin/env python3
"""Hadoop Streaming MAPPER.
Reads cleaned CSV rows from stdin and emits  <KEY>\t<quantity>,<revenue>
KEY is prefixed by the dimension: P|stock code, M|month, C|country, D|date."""
import sys, csv

COL = {}
for row in csv.reader(sys.stdin):
    if not row:
        continue
    if row[0] == "InvoiceNo":                       # header -> learn column positions
        COL = {name: i for i, name in enumerate(row)}
        continue
    try:
        qty, rev = row[COL["Quantity"]], row[COL["Revenue"]]
        val = f"{qty},{rev}"
        print(f"P|{row[COL['StockCode']]}\t{val}")
        print(f"M|{row[COL['Month']]}\t{val}")
        print(f"C|{row[COL['Country']]}\t{val}")
        print(f"D|{row[COL['Date']]}\t{val}")
    except (KeyError, IndexError):
        continue
