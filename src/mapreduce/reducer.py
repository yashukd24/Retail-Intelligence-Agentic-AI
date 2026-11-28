#!/usr/bin/env python3
"""Hadoop Streaming REDUCER. Input arrives sorted by key; sums quantity and revenue per key."""
import sys

cur, q_sum, r_sum = None, 0.0, 0.0
for line in sys.stdin:
    key, val = line.rstrip("\n").split("\t", 1)
    q, r = val.split(",")
    if key != cur:
        if cur is not None:
            print(f"{cur}\t{q_sum:.0f},{r_sum:.2f}")
        cur, q_sum, r_sum = key, 0.0, 0.0
    q_sum += float(q); r_sum += float(r)
if cur is not None:
    print(f"{cur}\t{q_sum:.0f},{r_sum:.2f}")
