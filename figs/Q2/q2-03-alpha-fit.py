"""Q2, Chapter 3, fig:tnl-alpha-fit. The 82 half-lives of fig:tnl-opening against Z_d/sqrt(Q), and the values of
eq:tnl-alpha-life with r_0 = 1.46 fm against the measured ones. Marked: polonium 210 and hassium 264.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import NUCLEI, hill  # noqa: E402

MARK = {(84, 210): r"\mathrm{Po}", (108, 264): r"\mathrm{Hs}"}
X = {(z, a): (z - 2) / math.sqrt(q) for (z, a), (q, _) in NUCLEI.items()}
assert f"{min(X.values()):.1f} {max(X.values()):.1f}" == "27.4 43.6"
ALT = ("Two panels of dots with half-lives on logarithmic scales from ten to the minus 8 to ten to the 20 seconds. "
       "Panel a: against Z d over the root of Q, from 26 to 46, the measured values rise in a narrow band that is "
       "nearly straight. Panel b: the computed values against the measured ones follow the line of equal values over "
       "the whole range. The dot Po lies a little below the line. The dot Hs lies far below it, at 1 second measured "
       "and 0.0002 seconds computed.")


@figure("q2-03-alpha-fit", size=(FULL, 2.9), panels=2, alt=ALT)
def alpha_fit(a, b):
    ticks = [-6, 0, 6, 12, 18]
    names = [f"10^{{{t}}}" if t else "1" for t in ticks]
    g = ph.Frame(a, (26, 46), (-9, 21), box=(0, 0, 4.4, 4.6))
    g.axes(r"Z_\mathrm{d}/\sqrt{Q}", r"t_{1/2}", "", "s", xticks=[26, 30, 34, 38, 42, 46], yticks=ticks,
           yticklabels=names, over=(0.12, 0.1))
    h = ph.Frame(b, (-9, 21), (-9, 21), box=(0, 0, 4.4, 4.6))
    h.axes("", "", "", "", xticks=ticks, xticklabels=names, yticks=ticks, yticklabels=names, over=(0.12, 0.1))
    b.segment(h(-9, -9), h(20.5, 20.5), color="ink", width=style.AXIS)
    b.text(h(21, -9), "measured, in seconds", pos="above left", size="footnotesize", gap=4)
    b.text(h(-9, 21), "computed, in seconds", pos="right", size="footnotesize", gap=6)
    for key in sorted(NUCLEI, key=lambda k: k in MARK):
        t, m = math.log10(NUCLEI[key][1]), math.log10(hill(*key)[3])
        look = {"color": "accent", "r": 2.6} if key in MARK else {"color": "muted", "r": 1.6}
        a.point(g(X[key], t), **look)
        b.point(h(t, m), **look)
        if key in MARK:
            a.label(g(X[key], t), MARK[key], pos="above left", gap=5)
            b.label(h(t, m), MARK[key], pos="below right", gap=5)
    a.caption, b.caption = "the measured values", "the model"
