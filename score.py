#!/usr/bin/env python3
"""Usage: python3 score.py results/2026-12-05.csv
CSV columns: split, case, Q1..Q6 (PASS/FAIL/n/a), result (PASS/FAIL).
The result column is recomputed here: a case passes only if no applicable question is FAIL
and at least one question is PASS (an all-n/a row counts as FAIL: if unsure, FAIL)."""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
Q = ["Q1","Q2","Q3","Q4","Q5","Q6"]
def res(r):
    v = [r[q].strip().upper() for q in Q]
    return "PASS" if ("FAIL" not in v and "PASS" in v) else "FAIL"
def rate(rs):
    p = sum(1 for r in rs if res(r) == "PASS")
    return f"{p}/{len(rs)} = {100*p/len(rs):.0f}%" if rs else "none"
for split in ("cases", "holdout"):
    print(f"{split}: {rate([r for r in rows if r['split']==split])}")
print(f"all: {rate(rows)}")
for q in Q:
    ap = [r for r in rows if r[q].strip().upper() in ("PASS","FAIL")]
    p = sum(1 for r in ap if r[q].strip().upper()=="PASS")
    print(f"{q}: {p}/{len(ap)} pass" if ap else f"{q}: not used")
bad = [r['case'] for r in rows if res(r) != r['result'].strip().upper()]
if bad: print("WARNING: result column disagrees for:", ", ".join(bad))
