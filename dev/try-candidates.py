#!/usr/bin/env python3
"""Count hits per candidate pattern. Usage: try-candidates.py FILE..."""
import csv, re, sys
from pathlib import Path
text = [l.strip() for f in sys.argv[1:] for l in open(f, encoding="utf-8")]
for r in csv.DictReader(open(Path(__file__).with_name("calque-candidates.tsv"), encoding="utf-8"), delimiter="\t"):
    rx = re.compile(r["pattern"], re.I)
    hits = [m.group(0) for l in text for m in rx.finditer(l)]
    print(f'{len(hits):3}  {r["severity"]:5}  {r["pattern"]}  {sorted(set(h.lower() for h in hits))[:3]}')
