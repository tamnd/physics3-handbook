"""E3, Chapter 11, fig:fop-scale. The dots of one grating in the focal planes of three lenses, computed.

A grating of bars (open and dark in equal widths) with 100 lines per mm, d = 0.01 mm, in red light of 650 nm. In
the focal plane of a lens of focal length f the dot of the order m lies at X = lambda f m/d (eq:fop-scale; the
small-angle form, which differs from f tan(theta) by less than 0.1 mm for the first dots and 1.5 mm at X = 78 mm),
with the irradiance bars_I(m) of _e3_11 in units of the middle dot: 1 at m = 0, 0.405, 0.045, 0.016 at m = +-1,
+-3, +-5, and none at the even orders. Each row draws the dots as stems against X from -85 to 85 mm on one common
axis, for f = 100, 200 and 400 mm; only the dots inside the axis are drawn (the fifth dots of 400 mm lie at
+-130 mm). The first dots lie at 6.5, 13.0 and 26.0 mm and the third at 19.5, 39.0 and 78.0 mm, three times as
far out (asserted), all inside the axis. The distance from the middle dot to the first is marked in each row,
its label to the right of the mark, clear of the middle stem, and the focal length is written at the top right. The
rows are drawn with aspect="auto", so that each fills the width.
"""

import math

import numpy as np

from _e3_11 import LAM_MM, W, bars_I
from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 0.01
XM = 85.0
FS = (100.0, 200.0, 400.0)
X1 = [LAM_MM * f / D for f in FS]
X3 = [3 * LAM_MM * f / D for f in FS]
assert [round(x, 1) for x in X1] == [6.5, 13.0, 26.0]
assert [round(x, 1) for x in X3] == [19.5, 39.0, 78.0] and max(X3) < XM
assert round(400.0 * math.tan(math.asin(3 * LAM_MM / D)) - X3[2], 1) == 1.5
assert 400.0 * math.tan(math.asin(LAM_MM / D)) - X1[2] < 0.1
MS = (-5, -3, -1, 0, 1, 3, 5)
assert [round(float(bars_I(m)), 3) for m in (1, 3, 5)] == [0.405, 0.045, 0.016]

ALT = ("Three rows, each a graph of the dots of the same grating of bars, 100 lines per mm, in red light of "
       "650 nm, drawn as upright stems against the distance X from minus 85 to 85 mm on one common axis. Each row "
       "has a tall middle stem, stems of 0.405 of its height at the first dots, and short stems further out at the "
       "third and fifth dots. (a) A lens of 100 mm: the first dots 6.5 mm from the middle. (b) A lens of 200 mm: "
       "13.0 mm. (c) A lens of 400 mm: 26.0 mm, with the third dots at 78 mm and the fifth outside the axis. The "
       "pattern grows in step with the focal length.")


def row(c, f, x1):
    fr = ph.Frame(c, (-XM, XM), (0.0, 1.15), box=(0.0, 0.0, 6.0, 0.62))
    fr.axes("X", r"I/I_0", "mm", "", xticks=list(range(-80, 81, 20)), yticks=[0, 1], grid=False, over=0.15)
    for m in MS:
        x = LAM_MM * f * m / D
        if abs(x) > XM:
            continue
        v = float(bars_I(m))
        c.segment(fr(x, 0.0), fr(x, v), color="accent", width=style.CURVE)
        c.point(fr(x, v), color="accent", r=1.8)
    ph.dimension(c, fr(0.0, 0.62), fr(x1, 0.62), None, ext=False, color="ink")
    c.label(fr(x1, 0.62), rf"{x1:.1f}\ \mathrm{{mm}}", pos="right", gap=3)
    c.label(fr(XM, 1.0), rf"f = {f:.0f}\ \mathrm{{mm}}", pos="left", gap=4)


@figure("e3-11-scale", size=(W(1.0), 3.5), panels=3, cols=1, aspect="auto", share=False, alt=ALT)
def scale(a, b, c):
    for cv, f, x1 in zip((a, b, c), FS, X1):
        row(cv, f, x1)
    assert np.all(np.diff(X1) > 0)
