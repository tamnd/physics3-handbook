"""T1, Chapter 8, fig:ent-ts-carnot. The Carnot cycle of fig:eng-carnot-pv on the T-S diagram.

0.09622 mol of air between 500 K and 300 K, with V_B/V_A = 2, so the width is n R ln 2 = 0.5545 J/K. The entropy counts
from A. The heat in is 500 K times the width, 277.26 J; the heat out is 166.36 J; the work is the rectangle between,
110.90 J. The T axis starts at 0 K, so the areas are the heats. Asserted: all four numbers.
"""

import math

from _t1_08 import PALE, SOFT, R, mid_arrow

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH, TC = 500.0, 300.0
DS = 400.0 / (R * TH) * R * math.log(2)
assert round(DS, 4) == 0.5545 and round(TH * DS, 2) == 277.26 and round(TC * DS, 2) == 166.36
assert round((TH - TC) * DS, 1) == 110.9

ALT = ("A diagram of the temperature, from 0 to 600 kelvins, against the entropy, from 0 to 0.7 joules per kelvin. The "
       "cycle is a rectangle: from A at 0 along 500 kelvins to B at 0.555, down to C at 300 kelvins, back to D at 0, "
       "and up to A. The rectangle is coloured and marked W out, 111 joules. The pale area below it, down to 0 "
       "kelvins, is marked Q c, 166 joules.")


@figure("t1-08-ts-carnot", size=(WIDE, 2.7), alt=ALT)
def ts_carnot(c):
    f = ph.Frame(c, (0, 0.7), (0, 600), box=(0, 0, 3.0, 2.2))
    c.polygon([f(0, 0), f(DS, 0), f(DS, TC), f(0, TC)], fill=PALE, color=None)
    c.polygon([f(0, TC), f(DS, TC), f(DS, TH), f(0, TH)], fill=SOFT, color=None)
    f.axes("S", "T", "J/K", "K", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 100, 200, 300, 400, 500, 600], grid=False,
           over=0.12)
    c.path([f(0, TH), f(DS, TH), f(DS, TC), f(0, TC)], color="accent", width=style.CURVE, closed=True)
    m = DS / 2
    mid_arrow(c, f, (m - 0.01, TH), (m + 0.01, TH))
    mid_arrow(c, f, (DS, 405), (DS, 395))
    mid_arrow(c, f, (m + 0.01, TC), (m - 0.01, TC))
    for s, t, k, pos in ((0, TH, "A", "above right"), (DS, TH, "B", "above right"), (DS, TC, "C", "below right"),
                         (0, TC, "D", "below right")):
        f.point(s, t, r=1.9, color="ink")
        c.label(f(s, t), k, pos=pos)
    c.label(f(m, 400), r"W_\mathrm{out} = 111\,\mathrm{J}", pos="center")
    c.label(f(m, 140), r"Q_\mathrm{c} = 166\,\mathrm{J}", pos="center")
