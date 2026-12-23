"""Q1, Chapter 6, fig:rth-marble-angles. The simulated sample record of lab:rth-hidden-shape: the 46 hits sorted by
the edge of the board by which they leave, with bars of plus or minus sqrt(n), against the counts that a disc, a square
face on and a square corner on predict for 46 hits (tbl:rth-marble-shares)."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import RECORD, diamond_shares, disc_shares, square_shares  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A bar chart with three groups labelled far edge, sides and near edge, and a vertical axis of counts from 0 "
       "to 50. In each group three hollow bars stand for disc, square face on and square corner on. For the far "
       "edge all three bars are below 3. For the sides they are about 25, 4 and 44. For the near edge they are "
       "about 19, 42 and 2. Black dots mark 0, 26 and 20; the last two have error bars.")

NH = RECORD["hits"]
SHAPES = [("disc", disc_shares(), "series1", "solid"), ("square, face on", square_shares(), "series2", "dashed"),
          ("square, corner on", diamond_shares(), "series3", "dotted")]
REC = [RECORD["far"], RECORD["sides"], RECORD["near"]]
PRED = [[NH * s for s in sh] for _, sh, _, _ in SHAPES]
assert [f"{x:.1f}" for x in PRED[0]] == ["2.3", "24.7", "19.0"]
assert [f"{x:.0f}" for x in PRED[1]] == ["0", "4", "42"] and [f"{x:.0f}" for x in PRED[2]] == ["0", "44", "2"]
GROUPS = ["far edge", "sides", "near edge"]


@figure("q1-06-marble-angles", size=(FULL, 2.4), alt=ALT)
def marble_angles(c):
    g = ph.Frame(c, (0, 3), (0, 50), box=(0, 0, 5.4, 2.6))
    g.axes("", r"\mathrm{hits}", xticks=[0.5, 1.5, 2.5], yticks=[0, 10, 20, 30, 40, 50],
           xticklabels=["", "", ""], grid=False)
    for i, name in enumerate(GROUPS):
        c.text(g(i + 0.5, 0) + (0, -0.25), name, pos="below")
        for j, (_, _, col, dash) in enumerate(SHAPES):
            x0 = i + 0.12 + 0.2 * j
            y = PRED[j][i]
            c.path([g(x0, 0), g(x0, y), g(x0 + 0.17, y), g(x0 + 0.17, 0)], color=col, dash=dash, width=0.9)
        g.errorbars([i + 0.8], [REC[i]], yerr=[math.sqrt(REC[i])], r=2.0)
    for j, (label, _, col, dash) in enumerate(SHAPES):
        y = 47 - 5.5 * j
        c.segment(g(0.15, y), g(0.35, y), color=col, dash=dash, width=0.9)
        c.text(g(0.38, y), label, pos="right", gap=2)
    c.point(g(0.25, 30.5), r=2.0)
    c.text(g(0.38, 30.5), "record (simulated)", pos="right", gap=2)
