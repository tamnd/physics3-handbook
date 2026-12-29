"""Q2, Chapter 12, fig:vwk-levels. The errors of the WKB levels in three valleys.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import march, near  # noqa: E402

N = range(1, 9)


def exact(k, n):
    """The level n of p^2 + |x|^k, by a search for the energy at which the wave fits at x = 0."""
    lo, hi = (1.0, 1.1) if n == 1 else (rule(k, n) * 0.97, rule(k, n) * 1.03)
    end = (rule(k, n) + 1) ** (1 / k) + (4 if k == 1 else 1.6)

    def off(e):
        pts = march(lambda x: e - abs(x) ** k, end, -end / 699, 1e-12, -1e-12 * (end ** k - e) ** 0.5, 700)  # the last three: h, 0, -h
        return pts[-3][1] - pts[-1][1] if n % 2 else pts[-2][1]
    a = off(lo)
    for _ in range(26):
        mid = (lo + hi) / 2
        if a * off(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo


def rule(k, n):
    area = math.sqrt(math.pi) * math.gamma(1 + 1 / k) / math.gamma(1.5 + 1 / k)  # the integral of sqrt(1 - |x|^k)
    return ((n - 0.5) * math.pi / area) ** (2 * k / (k + 2))


ERR = {k: [100 * (rule(k, n) / exact(k, n) - 1) for n in N] for k in (1, 4)}
assert near(rule(2, 3), 5, 1e-9) and near(ERR[1][0], 9.5, 0.3) and near(ERR[4][0], -18.2, 0.3), ERR
assert near(ERR[4][1], -1.26, 0.02) and near(ERR[4][4], -0.17, 0.02) and all(abs(e) < 1 for e in ERR[1][1:]), ERR
ALT = ("The error of the levels in percent against the number of humps from 1 to 8. Grey dots for the spring lie on zero. Black dots for the "
       "wedge start at plus 9 and are close to zero from 2 on. Red dots for the fourth power start at minus 18, are at minus 1.3 for 2, and "
       "come closer and closer to zero.")


@figure("q2-12-levels", size=(FULL, 2.6), alt=ALT)
def levels(c):
    f = ph.Frame(c, (0.5, 8.5), (-20, 12), box=(0, 0, 9.0, 4.0))
    f.axes("n", "", "", "", xticks=N, yticks=(-20, -10, 0, 10), yticklabels=[r"-20\,\%", r"-10\,\%", "0", r"10\,\%"], over=(0.25, 0.2))
    for k, color in ((1, "ink"), (4, "accent")):
        c.path([f(n, e) for n, e in zip(N, ERR[k], strict=True)], color=color, width=style.CTRL)
        for n, e in zip(N, ERR[k], strict=True):
            c.point(f(n, e), color=color)
    for n in N:
        c.point(f(n, 0), color="muted", hollow=True)
    c.text(f(1, ERR[1][0]), "wedge", pos="right", gap=6)
    c.label(f(1, ERR[4][0]), r"U \propto x^4", pos="right", color="accent", gap=6)
    c.text(f(1, 0), "spring", pos="below right", color="muted", gap=5)
