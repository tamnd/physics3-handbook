"""F4, Chapter 11, fig:grn-pole. The swing of the middle of the cord under the shaker of ex:grn-shaker.

From _f4_11: F0 = 0.10 N at the middle, U = F0 tan(kL/2)/(2 FT k) with k = 2 pi f/c (shake_mid). Against the
frequency from 0 to 45 Hz, in mm, cut off at +-30 mm and broken at the poles: f1 = 13.2 Hz and 3 f1 = 39.5 Hz
(dashed lines, asserted). Dots: the steady 5.0 mm (F0 L/(4 FT)) at 0, 6.37 mm at f1/2 = 6.6 Hz and 0 at 2 f1 = 26.4 Hz
(asserted). Also asserted: 22.3 mm at 0.9 f1 and -18.3 mm at 1.1 f1.
"""

import numpy as np

from _f4_11 import F1, FT, L, SHAKE, shake_mid

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

CUT = 30.0
FS = np.linspace(0.001, 45, 9001)
U = 1e3 * shake_mid(FS)
STEADY = 1e3 * SHAKE * L / (4 * FT)
DOTS = [(0.0, STEADY), (F1 / 2, 1e3 * float(shake_mid(F1 / 2))), (2 * F1, 0.0)]
assert round(F1, 1) == 13.2 and round(3 * F1, 1) == 39.5 and round(STEADY, 2) == 5.0
assert round(DOTS[1][1], 2) == 6.37 and abs(float(shake_mid(2 * F1))) < 1e-9
assert round(1e3 * float(shake_mid(0.9 * F1)), 1) == 22.3 and round(1e3 * float(shake_mid(1.1 * F1)), 1) == -18.3
assert abs(1e3 * float(shake_mid(1e-6)) - STEADY) < 1e-6


def pieces():
    """The runs of the curve inside the cut, split where it leaves it or jumps across a pole."""
    out, run = [], []
    for f, u in zip(FS, U):
        if abs(u) <= CUT and (not run or abs(u - run[-1][1]) < CUT):
            run.append((f, u))
        else:
            if len(run) > 1:
                out.append(run)
            run = [(f, u)] if abs(u) <= CUT else []
    if len(run) > 1:
        out.append(run)
    return out


ALT = ("The swing of the middle of a cord, in millimetres, against the frequency of a shaker that pushes it, from 0 "
       "to 45 hertz. It starts at 5.0 millimetres, is 6.37 at 6.6 hertz, and climbs without bound towards the first "
       "frequency, 13.2 hertz, a dashed line. Above it the swing comes back from far below the axis, rises through "
       "zero at 26.4 hertz, and climbs again towards the next pole at 39.5 hertz.")


@figure("f4-11-pole", size=(WIDE, 2.1), alt=ALT)
def pole(c):
    f = ph.Frame(c, (0, 45), (-CUT, CUT), box=(0, 0, 3.6, 1.8))
    f.axes("f", "U", "Hz", "mm", xticks=[0, 10, 20, 30, 40], yticks=[-30, -15, 0, 15, 30], xat=0, grid=False)
    for p in (F1, 3 * F1):
        c.path([f(p, -CUT), f(p, CUT)], color="ink", width=style.CTRL, dash="dashed")
    c.label(f(F1, CUT), "13.2\\,\\mathrm{Hz}", pos="right", size="small", gap=3)
    c.label(f(3 * F1, -CUT), "39.5\\,\\mathrm{Hz}", pos="left", size="small", gap=3)
    for run in pieces():
        f.curve(([p[0] for p in run], [p[1] for p in run]), color="accent", width=style.CURVE)
    for (x, u), text, pos in zip(DOTS, ("5.0", "6.37", "26.4\\,\\mathrm{Hz}"), ("above right", "above", "above left")):
        f.point(x, u, color="accent", r=1.8)
        c.label(f(x, u), text, pos=pos, size="small", gap=3)
