"""Q2, Chapter 3, fig:tnl-ex-uranium. The half-lives of uranium 230, 232, 234, 236 and 238 against 1/sqrt(Q), from
AME2020 and NUBASE2020, for exr:tnl-uranium.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import NUCLEI  # noqa: E402

PTS = [(1 / math.sqrt(NUCLEI[92, a][0]), math.log10(NUCLEI[92, a][1] / 3.15576e7)) for a in (230, 232, 234, 236, 238)]
assert [f"{x:.4f} {y:.2f}" for x, y in PTS] == ["0.4085 -1.26", "0.4298 1.84", "0.4537 5.39", "0.4676 7.37",
                                               "0.4839 9.65"]
MX, MY = sum(x for x, _ in PTS) / 5, sum(y for _, y in PTS) / 5
B = sum((x - MX) * (y - MY) for x, y in PTS) / sum((x - MX) ** 2 for x, _ in PTS)
assert f"{B:.0f} {10 ** (MY + B * (1 / math.sqrt(4.678) - MX)):.1e}" == "145 3.8e+06"
ALT = ("Five dots on graph paper. The horizontal axis is one over the root of Q, from 0.40 to 0.49, the vertical one "
       "the half-life in years on a logarithmic scale from 0.01 to ten to the 10. The dots lie nearly on a straight "
       "line, from 0.4085 and 0.055 years up to 0.4839 and 4.5 billion years.")


@figure("q2-03-ex-uranium", size=(WIDE, 2.9), alt=ALT)
def ex_uranium(c):
    g = ph.Frame(c, (0.40, 0.49), (-2, 10), box=(0, 0, 8.0, 5.0))
    for i in range(1, 19):
        c.segment(g(0.40 + i * 0.005, -2), g(0.40 + i * 0.005, 10), color="muted!50", width=style.AXIS)
    for i in range(-1, 11):
        c.segment(g(0.40, i), g(0.49, i), color="muted!50", width=style.AXIS)
    ticks = [-2, 0, 2, 4, 6, 8, 10]
    g.axes(r"1/\sqrt{Q}", r"t_{1/2}", "", "a", xticks=[0.4, 0.42, 0.44, 0.46, 0.48], yticks=ticks,
           yticklabels=["0.01", "1", "100", "10^{4}", "10^{6}", "10^{8}", "10^{10}"], over=(0.12, 0.12))
    for x, y in PTS:
        c.point(g(x, y), color="accent", r=2.8)
