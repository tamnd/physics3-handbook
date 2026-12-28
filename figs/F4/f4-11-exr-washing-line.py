"""F4, Chapter 11, fig:grn-exr-washing-line. The washing line of exr:grn-washing-line.

6.0 m long, FT = 250 N, a towel of 1.2 kg at 1.5 m, a sheet of 2.0 kg spread evenly from 3.0 m to 5.0 m. The dip by
the tent and the integral of the tents, as in the solution: 9.22 cm under the towel, 10.86 cm at 4.0 m, lowest
11.6 cm at 3.37 m (asserted). Drawn ten times deeper: the line in the accent, the towel as a box under its peg,
the sheet as a tinted band hanging under the curved part of the line.
"""

import numpy as np

from _f4_11 import G0, post

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

LW, TW, K = 6.0, 250.0, 10
XS = np.linspace(0, LW, 6001)


def g(x, xp):
    return np.minimum(x, xp) * (LW - np.maximum(x, xp)) / LW


def dip(x):
    x = np.asarray(x, float)
    xp = np.linspace(3.0, 5.0, 2001)
    sheet = np.trapezoid(g(x.reshape(-1, 1), xp[None, :]), xp, axis=1) * (2.0 * G0 / 2.0)
    return ((1.2 * G0 * g(x.reshape(-1), 1.5) + sheet) / TW).reshape(x.shape)


U = dip(XS)
i = int(np.argmax(U))
assert [round(100 * float(dip(1.5)), 2), round(100 * float(dip(4.0)), 2)] == [9.22, 10.86]
assert round(100 * float(U[i]), 1) == 11.6 and round(float(XS[i]), 2) == 3.37

ALT = ("A washing line 6 metres long between two posts, with its dip drawn ten times deeper. A towel hangs from one "
       "peg at 1.5 metres, where the line has a corner, and a sheet is pegged along the line from 3 to 5 metres, "
       "where the line curves; between and beyond them the line is straight.")


@figure("f4-11-exr-washing-line", size=(WIDE, 1.6), alt=ALT)
def washing_line(c):
    f = ph.Frame(c, (0, LW), (-1.75, 0.3), box=(0, 0, 4.0, 4.0 * 2.05 / LW))
    c.path([f(0, 0), f(LW, 0)], color="muted", width=style.CONSTR, dash="dashed")
    post(c, f(0, 0), "left")
    post(c, f(LW, 0), "right")
    m = (XS >= 3.0) & (XS <= 5.0)
    top = f.pts(XS[m], -K * U[m])
    c.path(np.r_[top, f.pts(XS[m][::-1], -K * U[m][::-1] - 0.45)], color="ink", width=style.CTRL, closed=True,
           fill=tint("accent", 0.75))
    f.curve((XS, -K * U), color="accent")
    y = -K * float(dip(1.5))
    c.path([f(1.5, y), f(1.5, y - 0.06)], color="ink", width=style.CONSTR)
    c.path([f(1.35, y - 0.06), f(1.65, y - 0.06), f(1.65, y - 0.42), f(1.35, y - 0.42)], color="ink",
           width=style.CTRL, closed=True, fill=tint("ink", 0.7))
    c.label(f(1.65, y - 0.25), "1.2\\,\\mathrm{kg}", pos="right", size="small", gap=3)
    c.label(f(4.0, -K * float(dip(4.0)) - 0.23), "2.0\\,\\mathrm{kg}", pos="center", size="small", gap=0)
    for x in (1.5, 3.0, 5.0):
        c.label(f(x, 0), f"{x:.1f}\\,\\mathrm{{m}}", pos="above", size="small", gap=3)
