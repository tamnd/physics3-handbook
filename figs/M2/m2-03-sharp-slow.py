"""M2, Chapter 3, fig:rsn-sharp-slow. A sharp resonance is a slow one.

(a) The power curves of two oscillators of the same omega0, Q = 5 and Q = 20: widths gamma = 0.2 and 0.05 omega0.
(b) The envelopes of their motion from rest with the drive at omega0, over the steady amplitude: 1 - e^{-gamma t/2},
with 63 % reached at 2Q/omega0 = 1.59 T0 and 6.37 T0. The product of the width gamma and the time 2/gamma is always 2.
"""

import math

import numpy as np
from _m2_03 import power

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

QS2 = (5.0, 20.0)
T63 = [2 * q / (2 * math.pi) for q in QS2]
assert [round(t, 2) for t in T63] == [1.59, 6.37]

ALT = ("Two graphs. The first shows the power curves of two oscillators with the same natural frequency, a broad one"
       " for Q equal to 5 and a narrow one, four times narrower, for Q equal to 20. The second shows how the "
       "amplitude of each grows toward its steady value after the drive is switched on at resonance. The broad one "
       "reaches 63 per cent after 1.6 periods, the narrow one only after 6.4 periods.")


@figure("m2-03-sharp-slow", size=(FULL, 2.3), panels=2, alt=ALT)
def sharp_slow(a, b):
    fa = ph.Frame(a, (0.7, 1.3), (0, 1.1), box=(0, 0, 3.6, 2.4))
    fa.axes(r"\omega/\omega_0", r"\langle P\rangle/P_\mathrm{max}", xticks=[0.7, 0.85, 1, 1.15, 1.3],
            yticks=[0, 0.5, 1], over=0.15)
    u = np.linspace(0.7, 1.3, 900)
    for q, col, dash in ((5.0, "series1", "solid"), (20.0, "series2", "dashed")):
        fa.curve((u, power(u, q)), color=col, dash=dash)
    for i, (q, col, dash) in enumerate(((5, "series1", "solid"), (20, "series2", "dashed"))):
        yl = 1.0 - 0.14 * i                          # a legend in the empty top left corner
        a.segment(fa(0.72, yl), fa(0.77, yl), color=col, width=style.CURVE, dash=dash)
        a.label(fa(0.77, yl), rf"Q = {q}", pos="right", color=col, gap=3)
    a.caption = "the width"
    fb = ph.Frame(b, (0, 15), (0, 1.1), box=(0, 0, 3.6, 2.4))
    fb.axes(r"t/T_0", r"\text{envelope}/A", xticks=[0, 5, 10, 15], yticks=[0, 0.63, 1],
            yticklabels=["0", "0.63", "1"], over=0.15)
    for q, col, dash, t63 in ((5.0, "series1", "solid", T63[0]), (20.0, "series2", "dashed", T63[1])):
        g = 2 * math.pi / q
        fb.curve(lambda t, g=g: 1 - math.exp(-g * t / 2), color=col, dash=dash)
        fb.point(t63, 1 - math.exp(-1), color=col, r=2.0)
        b.segment(fb(t63, 0), fb(t63, 1 - math.exp(-1)), color=col, width=style.CONSTR, dash="dotted")
    b.label(fb(0.25, 0.93), r"Q = 5", pos="right", color="series1")
    b.label(fb(10, 1 - math.exp(-2 * math.pi / 20 * 5)), r"Q = 20", pos="below right", color="series2")
    b.caption = "the time to respond"
