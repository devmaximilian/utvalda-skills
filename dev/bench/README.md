# Benchmark for the calque checker

    python3 dev/bench/bench.py fetch     # once: downloads 69 articles to ~/.cache/calque-bench
    python3 dev/bench/bench.py           # compare with the baseline, exit 1 on a regression
    python3 dev/bench/bench.py --rules   # which rules hit native text
    python3 dev/bench/bench.py --save    # accept the result: new baseline, new line in history.tsv

Run it after every change to `calques.tsv`, `density.tsv` or `check.py`. Commit `baseline.json` and `history.tsv` with the change.

- `cases.tsv`: phrases with a verdict. Most come from the native speaker's review rounds. The rows marked "past false alarm" are correct Swedish added by Claude, mostly from patterns that turned out too broad. Add new verdicts here.
- `corpus.tsv`: articles, labelled by origin (translated or native) and split. The texts are not in the repo, only the URLs.

## Reading the numbers
- **Cases** guard against regressions. The rules were written from these phrases, so a high share caught says nothing about new text.
- **held-out** is the fair measure: those articles were not used to write rules. Don't read them for new patterns. If one has been used, change its split to `seen` and add a new one.
- **Origin is not a verdict.** A translated text can be good and a native one can have mistakes, so separation 1.00 is not the goal.
- **hits/1000** counts errors and warnings. `style` hits have their own column and don't affect separation or regressions in articles.
- 21 held-out texts is a small set. One text moves separation by several hundredths.

## What counts as a regression
- a wrong phrase that was caught is now missed
- a fine phrase gets a warning or error it didn't have
- more errors in a native text
- hits per 1,000 words more than 10% up in native text or more than 10% down in translated text
- separation down by more than 0.02

Speed is reported but never fails the run, since it depends on the machine. Web pages change, so a text that differs from the baseline is skipped and listed.
