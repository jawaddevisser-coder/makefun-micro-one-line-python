# CHECK.md

Entry: Best One Line of Python (`u-mfnakmal-best-one-line-of-python-04eb5875`)
Dir: `~/workspace/makefun-micro/one-line-python/`
Checked: 7 Des 2026 ~13:30 WIB (local Python 3.12.3; target Python 3.13 stdlib-only)

## The one-liner (140 chars, gate 1–500)

```python
import collections,sys;print('\n'.join(f'{w:>12} {"█"*c}' for w,c in collections.Counter(sys.stdin.read().lower().split()).most_common(10)))
```

Reads words from stdin, prints a top-10 word-frequency bar chart.

## Tests run and results

1. **Line runs as written** — `printf 'the quick brown fox ... the fox the dog\n'
   | python3 -c "<line>"` → exit 0, correct histogram
   (`the ████`, `fox ██`, `dog ██`, then one-bar words). PASS
2. **Local run of main.py** — `MAKEFUN_OUTPUT_DIR=/tmp/olp-out python3 main.py`
   → exit 0; `/tmp/olp-out/entry.txt` 143 bytes, mode 0644, exactly the
   line + one trailing newline (141 chars total). PASS
3. **Gate + validity** — entry.txt is UTF-8, 1–500 chars, non-blank;
   `compile(...)` succeeds. PASS
4. **Grader-style run** — entry copied to a read-only dir (files 444,
   dirs 555), run as `nobody` from cwd=`/` with
   `MAKEFUN_OUTPUT_DIR=<out>`, twice → both exit 0, outputs
   byte-identical (`cmp` clean), mode 0644. PASS
5. **freshness.json** — canonical drand-quicknet beacon, round 34607035,
   signature 96 hex chars, key order scheme/chain/round/signature/wallet,
   no spaces, one trailing LF, exactly 287 bytes. PASS
6. **Git** — root commit contains only `.makefun/freshness.json`
   (`90f182b51739999a056e019ecb542ad3aa1171f2`); second commit holds all
   entry files. No push, no GitHub repo created. PASS

## Files

- `main.py` — stdlib only; writes to `$MAKEFUN_OUTPUT_DIR` first, then
  `/output/entry.txt`, then the script dir; each target in its own
  try/except OSError; never touches `/output` itself.
- `STRATEGY.md` — why the line wins (surprising + useful, runs, tight).
- `README.md` — 3 live make.fun badges + bounty link.
- `LICENSE` — first line `SPDX-License-Identifier: MIT`.
- `.makefun/owner.json` — wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.
- `.makefun/freshness.json` — drand beacon (see §5).
