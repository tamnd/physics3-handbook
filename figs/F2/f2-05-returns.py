"""F2, Chapter 5, fig:bdg-returns. Diminishing returns for the simulated phone pendulum (_f2_05) after the pencil.

The combined standard uncertainty u_c(g) when the contribution of one input is divided by a factor F from 1 to 10,
on a logarithmic axis of F, the other contributions held: u_c(F) = sqrt(u_c^2 - u_i^2 (1 - 1/F^2)). Three curves,
for d, r_g^2 and ell, in three series colours, each tending to the floor of the other inputs. A dashed line marks
the target of Chapter 1, 1 part in 1000 of g. The asserts check the numbers of the caption.
"""

import math

from _f2_05 import CH_A, G_A, UC_A, without

from _f2_03 import logticks

from phb.figlib import figure, style
from phb.figlib import physics as ph

TARGET = 1e-3 * G_A
assert round(UC_A, 4) == 0.0187 and round(TARGET, 4) == 0.0098
assert [round(without(CH_A, UC_A, k, 1e9), 4) for k in ("d", "k2", "ell")] == [0.0107, 0.0169, 0.0176]
assert min(without(CH_A, UC_A, k, 10) for k in ("d", "k2", "ell")) > TARGET

ALT = ("A graph of u_c(g) in m/s^2, from 0.008 to 0.020, against a factor from 1 to 10 on a logarithmic axis. "
       "Three curves start together at 0.0187 at the factor 1 and level off as the factor grows: the curve "
       "labelled d falls to about 0.0108, the curve labelled r_g^2 to about 0.0169, and the curve labelled l to "
       "about 0.0176. A dashed horizontal line at 0.0098 is labelled target; no curve reaches it.")

CURVES = (("d", "d", "series1"), ("k2", r"r_\mathrm{g}^2", "series2"), ("ell", r"\ell", "series3"))


@figure("f2-05-returns", size=(4.6, 2.5), alt=ALT)
def returns(c):
    f = ph.Frame(c, (0, 1), (0.008, 0.020), box=(0, 0, 3.2, 2.0))
    f.axes("", r"u_\mathrm{c}", "", "m/s^2", xticks=[], yticks=(0.008, 0.012, 0.016, 0.020), grid=False,
           over=0.15)
    logticks(c, f, (1, 2, 5, 10), "x")
    c.label(f(1, 0.008) + (0.15, 0), r"\text{factor}", pos="right", gap=3)
    for k, lab, col in CURVES:
        pts = f.curve(lambda x, k=k: without(CH_A, UC_A, k, 10 ** x), 0, 1, color=col, width=style.CURVE)
        c.label(pts[-1], lab, pos="right", color=col, gap=4)
    c.segment(f(0, TARGET), f(1, TARGET), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(1, TARGET), r"\text{target}", pos="right", color="ink", gap=4)
    c.point(f(0, UC_A), color="ink")
