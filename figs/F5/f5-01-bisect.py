"""F5, Chapter 1, fig:gop-bisect. The seven runs of git bisect in a history of 100 commits.

The history of the small repository of sec:gop-version-control: commit 1 passes, commit 100 fails, and commit 64
swapped the updates of Land. git bisect run tested commits 50, 75, 62, 68, 65, 64 and 63, in that order (the run on
server3 with git 2.43.0). Each row is one run: the bar is the range of commits that can still be the first bad one,
the dot the commit tested, open if the test passed and filled if it failed. The rule below repeats the halving and
checks the ranges.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FIRST_BAD = 64
TESTED = [50, 75, 62, 68, 65, 64, 63]


def ranges():
    """The range of candidates for the first bad commit before each run, and the verdict of each run."""
    lo, hi, out = 2, 100, []
    for m in TESTED:
        assert lo <= m <= hi or m == lo - 1
        bad = m >= FIRST_BAD
        out.append((lo, hi, m, bad))
        if bad:
            hi = m
        else:
            lo = m + 1
    assert lo == hi == FIRST_BAD
    return out


ROWS = ranges()
assert [r[3] for r in ROWS] == [False, True, False, True, True, True, False]

ALT = ("A horizontal axis of commits from 1 to 100, with seven rows above it. Each row has a bar and a dot. The top "
       "bar runs from 2 to 100 with an open dot at 50; the next from 51 to 100 with a filled dot at 75; then 51 to 75 "
       "with an open dot at 62; 63 to 75 with a filled dot at 68; 63 to 68 with a filled dot at 65; 63 to 65 with a "
       "filled dot at 64; and 63 to 64 with an open dot at 63. Below the rows, a dot at 64 is labelled first bad "
       "commit. Labels passes and fails stand above commits 1 and 100.")


@figure("f5-01-bisect", size=(FULL, 2.4), aspect="auto", alt=ALT)
def bisect(c):
    f = ph.Frame(c, (-2, 102), (-0.6, 8.2), box=(0, 0, 4.4, 1.9))
    f.axes("\\text{commit}", "", "", "", xticks=[1, 25, 50, 75, 100], yticks=[], grid=False, xat=-0.6)
    for k, (lo, hi, m, bad) in enumerate(ROWS):
        y = 7 - k
        c.segment(f(lo, y), f(hi, y), color="accent", width=style.VECTOR * 2.5)
        f.point(m, y, r=2.0, hollow=not bad)
    f.point(1, 7.8, r=2.0, hollow=True)
    f.point(100, 7.8, r=2.0)
    c.text(f(1, 7.8), "passes", pos="right")
    c.text(f(100, 7.8), "fails", pos="left")
    f.point(FIRST_BAD, 0, r=2.2, color="accent")
    c.label(f(FIRST_BAD, 0), f"{FIRST_BAD}", pos="left")
    c.text(f(FIRST_BAD + 1.5, 0), "first bad commit", pos="right", color="accent")
