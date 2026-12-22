"""F3, Chapter 12, fig:fod-decay. The decay of radon-222 with its half-lives (ex:fod-radon).

The fraction N/N0 = exp(-t/tau) of radon-222 left after the time t, from 0 to 20 d, with the half-life 3.8232 d of
the LNHB table (chiste2010) and tau = 5.5157 d (asserted). Dotted steps at 1, 2, 3 and 4 half-lives, 3.82, 7.65,
11.47 and 15.29 d, where the fraction is 1/2, 1/4, 1/8 and 1/16. A dot marks the 0.163 of the example at 10 d
(asserted).
"""

import math

import numpy as np
from _f3_12 import RN_HALF

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU_RN = RN_HALF / math.log(2)
F10 = math.exp(-10 / TAU_RN)
assert round(TAU_RN, 4) == 5.5157 and round(F10, 3) == 0.163

ALT = ("A graph of the fraction of radon left against the time from 0 to 20 days. The curve falls from 1 and gets "
       "flatter. Dotted lines mark the half-lives, at about 3.8, 7.6, 11.5 and 15.3 days, where the fraction is one "
       "half, one quarter, one eighth and one sixteenth: each half-life halves what is left. A dot at 10 days marks a "
       "fraction of 0.163.")


@figure("f3-12-decay", size=(WIDE, 2.05), alt=ALT)
def decay(c):
    f = ph.Frame(c, (0, 20), (0, 1.05), box=(0, 0, 3.0, 1.65))
    f.axes("t", "N/N_0", "d", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.125, 0.25, 0.5, 1],
           yticklabels=["0", "1/8", "1/4", "1/2", "1"], grid=False)
    for k in (1, 2, 3, 4):
        t, y = k * RN_HALF, 0.5 ** k
        c.segment(f(0, y), f(t, y), color="muted", width=style.CONSTR, dash="dotted")
        c.segment(f(t, 0), f(t, y), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda t: math.exp(-t / TAU_RN), 0, 20, color="accent")
    f.point(10, F10, r=1.9, color="ink")
    c.label(f(RN_HALF, 0.5), "t_{1/2}", pos="above right", gap=2)
