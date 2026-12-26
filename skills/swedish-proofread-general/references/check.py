#!/usr/bin/env python3
"""Flag likely calques in Swedish text using calques.tsv.

Usage: check.py FILE...   (or text on stdin)
Prints: file:line:col  severity  match  ->  fix
Then phrases that are fine once but repeated too often (density.tsv):
at least min_count uses and more per 1,000 words than max_per_1000.
Severity is error (always wrong), warn (check in context) or style (minor, common in native text too).
Exit 1 if any error-level hit; nothing else changes the exit code.
"""
import csv, re, sys
from collections import namedtuple
from pathlib import Path

Rule = namedtuple("Rule", "severity pattern regex fix")
Hit = namedtuple("Hit", "line col text rule")
Limit = namedtuple("Limit", "name regex least per_1000 fix")

def rows(name):
    with open(Path(__file__).with_name(name), encoding="utf-8") as fh:
        yield from csv.DictReader(fh, delimiter="\t")

def load():
    return [Rule(r["severity"], r["pattern"], re.compile(r["pattern"], re.I), r["fix"]) for r in rows("calques.tsv")]

def load_density():
    return [Limit(r["name"], re.compile(r["pattern"], re.I), int(r["min_count"]), float(r["max_per_1000"]), r["fix"])
            for r in rows("density.tsv")]

def scan(text, rules):
    """Yield a Hit for every pattern match, line by line."""
    for n, line in enumerate(text.splitlines(), 1):
        for rule in rules:
            for m in rule.regex.finditer(line):
                yield Hit(n, m.start() + 1, m.group(0), rule)

def scan_density(text, limits):
    """Yield (Limit, count, uses per 1,000 words) for every phrase over its limit."""
    words = len(text.split())
    for lim in limits:
        n = len(lim.regex.findall(text))
        if n >= lim.least and 1000 * n / words > lim.per_1000:
            yield lim, n, 1000 * n / words

def main():
    rules, limits, bad = load(), load_density(), False
    for name in sys.argv[1:] or ["-"]:
        text = sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")
        for h in scan(text, rules):
            bad |= h.rule.severity == "error"
            print(f"{name}:{h.line}:{h.col}  {h.rule.severity}  {h.text}  ->  {h.rule.fix}")
        for lim, n, rate in scan_density(text, limits):
            print(f'{name}  density  "{lim.name}" {n} times, {rate:.1f} per 1,000 words (limit {lim.per_1000:g})  ->  {lim.fix}')
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
