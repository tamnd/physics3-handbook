"""F6, Chapter 6, fig:mce-lab-periods. The periods of the phone pendulum and the error of their mean from blocks.

(a) The 110 simulated periods against the number of the swing, from sims/F6/bootstrap/out/lab-periods.csv, with the
period of the model, T0 (1 + A^2/16) with T0 = 1.794281 s and the amplitude A of each swing, which falls from 0.150
to 0.093 rad; the model shrinks by 1.6 ms. (b) The error of the mean period from blocks of b periods, b from 1 to
36 on a log scale, from lab-blocks.csv, in ms. The dashed line is the naive error 0.176 ms and the dotted line the
error from the first and the last crossing, 0.0168 ms. Neighbouring periods share a crossing, so the error falls
from b = 1 to b = 3 and then climbs again with the slow drift of the amplitude.
"""
import math

import numpy as np

from _f6_06 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAB = SUMMARY["lab"]
P = table("lab-periods.csv")
I, T, A = np.arange(1, 111), P["period"][1:], P["amplitude"][1:]
MODEL = LAB["t0_exact"] * (1 + A ** 2 / 16)
BL = table("lab-blocks.csv")
assert len(T) == LAB["periods"] == 110 and round(float(np.mean(T)), 6) == LAB["mean"]
assert (round(float(A[0]), 3), round(float(A[-1]), 3)) == (LAB["amp_first"], LAB["amp_last"])
assert round((MODEL[0] - MODEL[-1]) * 1000, 1) == 1.6
assert 1.790 < T.min() and T.max() < 1.802
assert (LAB["naive"], LAB["ends"]) == (0.000176, 1.68e-05)
assert list(BL["b"][:3]) == [1, 2, 3] and BL["b"][-1] == 36 and abs(BL["blocks"][0] * 1000 - 0.1765) < 1e-4
assert BL["blocks"].argmin() == 2 and BL["blocks"].max() < 0.0003

ALT = ("Two graphs. (a) The period in seconds, from 1.790 to 1.802, against the swing number from 1 to 110: "
       "dots scattered by about 2 milliseconds around 1.796, with a line through them that falls slowly from "
       "1.7968 to 1.7953. (b) The error of the mean period in milliseconds, from 0 to 0.3, against the block "
       "length b on a log scale from 1 to 36. The dots start at 0.18, dip to 0.11 at b equal to 3, and climb to "
       "about 0.26 at b equal to 36. A dashed line runs at 0.176 and a dotted line near the bottom at 0.017, each marked with its value.")


@figure("f6-06-lab-periods", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lab_periods(a, b):
    f = ph.Frame(a, (0, 111), (1.790, 1.802), box=(0, 0, 2.3, 1.7))
    f.axes("i", "T_i", "", "s", xticks=[0, 50, 100], yticks=[1.790, 1.796, 1.802],
           yticklabels=["1.790", "1.796", "1.802"], grid=False, over=0.1)
    for i, t in zip(I, T):
        f.point(float(i), float(t), r=1.0, color="ink")
    a.path(f.pts(I, MODEL), color="accent", width=style.VECTOR)
    a.caption = "the periods"
    top = math.log10(40)
    g = ph.Frame(b, (0, top), (0, 0.3), box=(0, 0, 2.3, 1.7))
    g.axes("b", "\\text{error}", "", "ms", xticks=[math.log10(v) for v in (1, 2, 5, 10, 20)],
           xticklabels=["1", "2", "5", "10", "20"], yticks=[0, 0.1, 0.2, 0.3], grid=False, over=0.1)
    b.segment(g(0, LAB["naive"] * 1000), g(top, LAB["naive"] * 1000), color="muted", width=style.CTRL,
              dash="dashed")
    b.segment(g(0, LAB["ends"] * 1000), g(top, LAB["ends"] * 1000), color="accent", width=style.CTRL,
              dash="dotted")
    b.text(g(top, LAB["naive"] * 1000), "0.176", pos="below left", size="footnotesize")
    b.text(g(top, LAB["ends"] * 1000), "0.0168", pos="above left", size="footnotesize")
    for bb, e in zip(BL["b"], BL["blocks"]):
        g.point(math.log10(bb), float(e) * 1000, r=1.4, color="ink")
    b.caption = "the error from blocks"
