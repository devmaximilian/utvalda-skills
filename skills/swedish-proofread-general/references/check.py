#!/usr/bin/env python3
"""Flag likely calques in Swedish text using calques.tsv.

Usage: check.py FILE...   (or text on stdin)
Prints: file:line:col  severity  match  ->  fix
Exit 1 if any error-level hit.
"""
import csv, re, sys
from pathlib import Path

def load():
    rows = csv.DictReader(open(Path(__file__).with_name("calques.tsv"), encoding="utf-8"), delimiter="\t")
    return [(r["severity"], re.compile(r["pattern"], re.I), r["fix"]) for r in rows]

def main():
    rules, bad = load(), False
    srcs = [(p, open(p, encoding="utf-8")) for p in sys.argv[1:]] or [("-", sys.stdin)]
    for name, fh in srcs:
        for n, line in enumerate(fh, 1):
            for sev, rx, fix in rules:
                for m in rx.finditer(line):
                    bad |= sev == "error"
                    print(f"{name}:{n}:{m.start()+1}  {sev}  {m.group(0)}  ->  {fix}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
