# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/jawaddevisser-coder/makefun-micro-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/jawaddevisser-coder/makefun-micro-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that is a complete, working tool: pipe any text into it
and it prints a top-10 word-frequency bar chart.

```python
import collections,sys;print('\n'.join(f'{w:>12} {"█"*c}' for w,c in collections.Counter(sys.stdin.read().lower().split()).most_common(10)))
```

Try it:

```sh
echo "the quick brown fox jumps over the lazy dog the fox the dog" | python3 -c "import collections,sys;print('\n'.join(f'{w:>12} {\"█\"*c}' for w,c in collections.Counter(sys.stdin.read().lower().split()).most_common(10)))"
```

`main.py` (stdlib only) writes that single line to `entry.txt`.
See [STRATEGY.md](STRATEGY.md) for why this line wins.

Bounty: <https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875>
