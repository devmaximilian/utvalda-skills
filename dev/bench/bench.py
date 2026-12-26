#!/usr/bin/env python3
"""Benchmark for the Swedish calque checker.

  bench.py fetch         download the corpus in corpus.tsv to the cache (skips what is there)
  bench.py               run, compare with baseline.json, exit 1 on a regression
  bench.py --save        run, then store the result as the new baseline and add a line to history.tsv
  bench.py --rules       also list the rules that hit native text (seen split only)

Two parts:
  cases.tsv   short phrases with a verdict from the native speaker (wrong / fine)
  corpus.tsv  whole articles, translated or native Swedish. "seen" texts were used to write
              the rules; "held-out" texts were not, so only those say how well the rules generalise.
              Never read held-out texts to find new patterns.

Texts are not in the repo. The cache is $CALQUE_BENCH_DIR or ~/.cache/calque-bench.
"""
import argparse, csv, datetime, gzip, hashlib, html, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[1] / "skills/swedish-proofread-general/references"))
import check

CACHE = Path(os.environ.get("CALQUE_BENCH_DIR", Path.home() / ".cache/calque-bench"))
BASELINE, HISTORY = HERE / "baseline.json", HERE / "history.tsv"
RANK = {"none": 0, "style": 1, "warn": 2, "error": 3}   # style hits are counted but kept out of the hit rate
TOLERANCE = 0.10   # how much a rate may move the wrong way before it counts as a regression
COMMON = set("och att det som är en på för av med den till inte".split())
SLOWER = 1.5       # only reported: speed depends on the machine

def tsv(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))

def to_text(raw):
    if raw.lstrip().startswith("{"):
        page = next(iter(json.loads(raw)["query"]["pages"].values()))
        return page["extract"].strip() + "\n"
    m = re.search(r"(?is)<main.*?</main>", raw)
    s = m.group(0) if m else raw
    s = re.sub(r"(?is)<(script|style|nav|footer|pre|code|svg)\b.*?</\1>", "", s)
    s = re.sub(r"(?i)<(br|/p|/li|/tr|/td|/h\d|/div)[^>]*>", "\n", s)
    s = re.sub(r"[ \t\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)))
    lines = dict.fromkeys(l.strip() for l in s.split("\n") if len(l.split()) >= 5)
    return "\n".join(lines) + "\n"

def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    failed = 0
    for row in tsv(HERE / "corpus.tsv"):
        out = CACHE / (row["name"] + ".txt")
        if out.exists():
            continue
        try:
            req = urllib.request.Request(row["url"], headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "sv"})
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
            if raw[:2] == b"\x1f\x8b":   # some sites send gzip without being asked
                raw = gzip.decompress(raw)
            text = to_text(raw.decode("utf-8", "replace"))
            words = text.lower().split()
            if len(words) < 200:
                raise ValueError(f"only {len(words)} words")
            if sum(w in COMMON for w in words) < 0.1 * len(words):
                raise ValueError("does not look like Swedish")
            out.write_text(text, encoding="utf-8")
            print(f"ok      {row['name']}  {len(text.split())} words")
        except Exception as e:
            failed += 1
            print(f"failed  {row['name']}  {e}")
        time.sleep(2)
    return 1 if failed else 0

def level(text, rules):
    return max((h.rule.severity for h in check.scan(text, rules)), key=RANK.get, default="none")

def measure():
    rules, limits = check.load(), check.load_density()
    cases = {c["text"]: {"verdict": c["verdict"], "level": level(c["text"], rules)} for c in tsv(HERE / "cases.tsv")}
    files, hits, words, spent = {}, {}, 0, 0.0
    for row in tsv(HERE / "corpus.tsv"):
        path = CACHE / (row["name"] + ".txt")
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        start = time.perf_counter()
        found = list(check.scan(text, rules))
        dense = list(check.scan_density(text, limits))
        spent += time.perf_counter() - start
        words += len(text.split())
        for h in found if row["split"] == "seen" else []:   # held-out hits must not guide rule changes
            hits.setdefault(h.rule.pattern, {"native": 0, "translated": 0})[row["origin"]] += 1
        files[row["name"]] = {
            "origin": row["origin"], "split": row["split"], "words": len(text.split()),
            "sha": hashlib.sha256(text.encode()).hexdigest()[:16],
            "error": sum(h.rule.severity == "error" for h in found),
            "warn": sum(h.rule.severity == "warn" for h in found),
            "style": sum(h.rule.severity == "style" for h in found),
            "density": len(dense)}
    result = {"rules": {s: sum(r.severity == s for r in rules) for s in ("error", "warn", "style")},
              "ms_per_1000_words": round(1e6 * spent / words, 2) if words else None,
              "cases": cases, "files": files}
    return result, rules, hits

def case_stats(cases):
    n = lambda v, *lv: sum(c["verdict"] == v and c["level"] in lv for c in cases.values())
    return {"wrong": n("wrong", *RANK), "caught": n("wrong", "warn", "error"),
            "fine": n("fine", *RANK), "fine_warn": n("fine", "warn"), "fine_error": n("fine", "error")}

def rate(f):
    return 1000 * (f["error"] + f["warn"]) / f["words"]

def group(files, split, origin):
    g = [f for f in files.values() if f["split"] == split and f["origin"] == origin]
    words = sum(f["words"] for f in g)
    if not words:
        return None
    return {"files": len(g), "words": words, "errors": sum(f["error"] for f in g),
            "rate": 1000 * sum(f["error"] + f["warn"] for f in g) / words,
            "style": 1000 * sum(f.get("style", 0) for f in g) / words,
            "dense": sum(f["density"] > 0 for f in g)}

def separation(files, split):
    """Chance that a random translated text gets a higher hit rate than a random native one."""
    t = [rate(f) for f in files.values() if f["split"] == split and f["origin"] == "translated"]
    n = [rate(f) for f in files.values() if f["split"] == split and f["origin"] == "native"]
    if not t or not n:
        return None
    return sum((a > b) + 0.5 * (a == b) for a in t for b in n) / (len(t) * len(n))

def report(res):
    c = case_stats(res["cases"])
    print(f"Rules: {res['rules']['error']} error, {res['rules']['warn']} warn, {res['rules']['style']} style")
    print(f"Cases: {c['caught']}/{c['wrong']} wrong phrases caught; "
          f"{c['fine_error']} errors and {c['fine_warn']} warnings on {c['fine']} fine ones")
    if not res["files"]:
        print(f"Corpus: nothing in {CACHE}, run: bench.py fetch")
        return
    print(f"\n{'split':9} {'origin':11} {'files':>5} {'words':>7} {'errors':>6} {'hits/1000':>9} {'style/1000':>10} {'density':>8}")
    for split in ("seen", "held-out"):
        for origin in ("translated", "native"):
            g = group(res["files"], split, origin)
            if g:
                print(f"{split:9} {origin:11} {g['files']:5} {g['words']:7} {g['errors']:6} {g['rate']:9.2f} {g['style']:10.2f} {g['dense']:4}/{g['files']}")
        s = separation(res["files"], split)
        if s is not None:
            print(f"{split:9} separation {s:.2f}  (1 = every translated text scores above every native one, 0.5 = chance)")
    print(f"\nSpeed: {res['ms_per_1000_words']} ms per 1,000 words")

def compare(new, old):
    bad, notes = [], []
    for text, c in new["cases"].items():
        o = old["cases"].get(text)
        if not o or o["verdict"] != c["verdict"]:
            continue
        a, b = o["level"], c["level"]
        if c["verdict"] == "wrong" and RANK[b] < RANK[a]:
            (bad if RANK[b] < RANK["warn"] else notes).append(f"wrong phrase went from {a} to {b}: {text}")
        elif c["verdict"] == "wrong" and a == "none" != b:
            notes.append(f"now caught: {text}")
        elif c["verdict"] == "fine" and RANK[b] > RANK[a]:
            bad.append(f"fine phrase went from {a} to {b}: {text}")
        elif c["verdict"] == "fine" and RANK[b] < RANK[a]:
            notes.append(f"fine phrase went from {a} to {b}: {text}")
    for text, c in new["cases"].items():
        if text not in old["cases"] and c["verdict"] == "fine" and c["level"] == "error":
            bad.append(f"new fine phrase gets an error: {text}")
    # Compare rates only on texts that are the same in both runs.
    same = [n for n, f in new["files"].items() if n in old["files"] and old["files"][n]["sha"] == f["sha"]]
    if skipped := sorted(set(new["files"]) ^ set(old["files"]) | (set(new["files"]) & set(old["files"])) - set(same)):
        notes.append(f"{len(skipped)} texts missing or changed since the baseline, not compared: {', '.join(skipped)}")
    a, b = ({n: r["files"][n] for n in same} for r in (old, new))
    for n in same:
        if b[n]["origin"] == "native" and b[n]["error"] > a[n]["error"]:
            bad.append(f"errors in native text {n}: {a[n]['error']} -> {b[n]['error']}")
    for split in ("seen", "held-out"):
        for origin, worse in (("native", 1), ("translated", -1)):
            x, y = group(a, split, origin), group(b, split, origin)
            if x and y and abs(y["rate"] - x["rate"]) > 0.005:
                line = f"{split} {origin} hits per 1,000 words: {x['rate']:.2f} -> {y['rate']:.2f}"
                (bad if (y["rate"] - x["rate"]) * worse > TOLERANCE * x["rate"] else notes).append(line)
        x, y = separation(a, split), separation(b, split)
        if x is not None and abs(y - x) > 0.005:
            (bad if y < x - 0.02 else notes).append(f"{split} separation: {x:.2f} -> {y:.2f}")
    if new["ms_per_1000_words"] and old["ms_per_1000_words"] and new["ms_per_1000_words"] > SLOWER * old["ms_per_1000_words"]:
        notes.append(f"slower: {old['ms_per_1000_words']} -> {new['ms_per_1000_words']} ms per 1,000 words")
    return bad, notes

def save(res):
    BASELINE.write_text(json.dumps(res, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    git = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    c, f = case_stats(res["cases"]), res["files"]
    t, n, s = group(f, "held-out", "translated"), group(f, "held-out", "native"), separation(f, "held-out")
    fmt = lambda v: "" if v is None else f"{v:.2f}"
    row = {"date": datetime.date.today().isoformat(), "parent_commit": git.stdout.strip(),
           "error_rules": res["rules"]["error"], "warn_rules": res["rules"]["warn"],
           "wrong_caught": f"{c['caught']}/{c['wrong']}", "fine_error": c["fine_error"], "fine_warn": c["fine_warn"],
           "heldout_translated_rate": fmt(t and t["rate"]), "heldout_native_rate": fmt(n and n["rate"]),
           "heldout_separation": fmt(s), "ms_per_1000_words": fmt(res["ms_per_1000_words"])}
    first = not HISTORY.exists()
    with open(HISTORY, "a", encoding="utf-8") as fh:
        if first:
            fh.write("\t".join(row) + "\n")
        fh.write("\t".join(map(str, row.values())) + "\n")

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", nargs="?", choices=["run", "fetch"], default="run")
    p.add_argument("--save", action="store_true")
    p.add_argument("--rules", action="store_true")
    args = p.parse_args()
    if args.command == "fetch":
        return fetch()
    res, rules, hits = measure()
    report(res)
    if args.rules:
        print("\nRules that hit native text, seen split only (native / translated hits):")
        for pat, h in sorted(hits.items(), key=lambda x: -x[1]["native"]):
            if h["native"]:
                print(f"  {h['native']:3} / {h['translated']:3}  {pat}")
        print(f"\nRules with no hit in the seen split: {sum(r.pattern not in hits for r in rules)} of {len(rules)}")
    bad = []
    if BASELINE.exists():
        bad, notes = compare(res, json.loads(BASELINE.read_text(encoding="utf-8")))
        print("\nAgainst the baseline:")
        for line in bad:
            print("  REGRESSION  " + line)
        for line in notes:
            print("  note        " + line)
        if not bad and not notes:
            print("  no change")
    elif not args.save:
        print("\nNo baseline yet, store one with --save")
    if args.save:
        save(res)
        print("\nSaved as the new baseline")
        return 0
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
