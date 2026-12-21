#!/usr/bin/env python3
"""Flag likely calques in Swedish text using calques.tsv.

Usage: check.py FILE...   (or text on stdin)
Prints: file:line:col  severity  match  ->  fix
Then phrases that are fine once but repeated too often (density.tsv):
at least min_count uses and more per 1,000 words than max_per_1000.
Exit 1 if any error-level hit; density never changes the exit code.
"""
import csv, re, sys
from pathlib import Path

def load():
    rows = csv.DictReader(open(Path(__file__).with_name("calques.tsv"), encoding="utf-8"), delimiter="\t")
    return [(r["severity"], re.compile(r["pattern"], re.I), r["fix"]) for r in rows]

def load_density():
    rows = csv.DictReader(open(Path(__file__).with_name("density.tsv"), encoding="utf-8"), delimiter="\t")
    return [(r["name"], re.compile(r["pattern"], re.I), int(r["min_count"]), float(r["max_per_1000"]), r["fix"]) for r in rows]

def density(name, text, rules):
    words = len(text.split())
    for label, rx, least, limit, fix in rules:
        n = len(rx.findall(text))
        if n >= least and 1000 * n / words > limit:
            print(f"{name}  density  \"{label}\" {n} times, {1000 * n / words:.1f} per 1,000 words (limit {limit:g})  ->  {fix}")

def main():
    rules, dense, bad = load(), load_density(), False
    srcs = [(p, open(p, encoding="utf-8")) for p in sys.argv[1:]] or [("-", sys.stdin)]
    for name, fh in srcs:
        lines = fh.read().splitlines()
        for n, line in enumerate(lines, 1):
            for sev, rx, fix in rules:
                for m in rx.finditer(line):
                    bad |= sev == "error"
                    print(f"{name}:{n}:{m.start()+1}  {sev}  {m.group(0)}  ->  {fix}")
        density(name, "\n".join(lines), dense)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
