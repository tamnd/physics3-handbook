"""Q1, Chapter 10, fig:stg-trace. The two traces of February 1922 on the glass plate, drawn to one scale (1 mm = 5
units) from the numbers of the paper (data/Q1/gerlach-stern1922). (a) Without the field: a line 1.1 mm long, drawn
0.10 mm wide at its middle and 0.06 mm wide 0.05 mm from its rounded ends. (b) With the field: the same two bands as
in fig:stg-opening, with the gap a = 0.11 mm and the distance b = 0.20 mm between the middles of the bands at the
middle of the trace. The program checks the widths, a and b.
"""

import math

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels drawn to one scale. Panel a, without field: a thin straight horizontal band 1.1 mm long, with "
       "dimension lines for its length and for its width, 0.10 mm at the middle and 0.06 mm near the ends. Panel b, "
       "with field: two bands that meet at both ends and bow apart at the middle. Dimension lines mark the length 1.1 "
       "mm, the gap a = 0.11 mm and the distance b = 0.20 mm between the middles of the bands. An arrow labelled "
       "towards knife edge points up.")

SETUP = {r["quantity"]: float(r["value"]) for r in rows("gerlach-stern1922", "setup")}
LEN, A_GAP, B_MID = SETUP["trace with field length"], SETUP["trace with field width a"], SETUP["trace with field width b"]
W_MAX = SETUP["trace without field width largest"]
W_MIN = SETUP["trace without field width smallest"]
XE = LEN / 2
K = 5.0                                     # units of the drawing per millimetre
XS = [XE * (-1 + 2 * i / 220) for i in range(221)]


def s(x):
    return 1 - (x / XE) ** 2


def taper(x):
    return math.sqrt(max(0.0, 1 - (x / XE) ** 20))


def upper(x):
    return 0.090 * s(x) + 0.015 * math.exp(-(x / 0.1) ** 2) * s(x)


def lower(x):
    return -0.095 * s(x)


def hw(x):
    return (0.03 + 0.015 * s(x)) * taper(x)


X1 = XE - 0.05                              # where the rounded ends of the line without field begin


def hw0(x):
    if abs(x) <= X1:
        return W_MIN / 2 + (W_MAX - W_MIN) / 2 * (1 - (x / X1) ** 2)
    return W_MIN / 2 * math.sqrt(max(0.0, 1 - ((abs(x) - X1) / 0.05) ** 2))


assert abs(upper(0) - lower(0) - B_MID) < 1e-9
assert abs((upper(0) - hw(0)) - (lower(0) + hw(0)) - A_GAP) < 1e-9
assert abs(2 * hw0(0) - W_MAX) < 1e-9 and abs(2 * hw0(X1) - W_MIN) < 1e-9


def band(c, mid, half):
    top = [(K * x, K * (mid(x) + half(x))) for x in XS]
    bot = [(K * x, K * (mid(x) - half(x))) for x in reversed(XS)]
    c.polygon(top + bot, fill="ink", color=None, opacity=0.8)


def length(c, y):
    ph.dimension(c, (K * XE, K * y), (-K * XE, K * y), r"1.1\ \mathrm{mm}")


@figure("q1-10-trace", size=(FULL, 3.2), panels=2, cols=1, share=True, alt=ALT)
def trace(a, b):
    band(a, lambda x: 0.0, hw0)
    length(a, -0.12)
    for x, w in ((0.0, W_MAX), (X1, W_MIN)):
        a.segment((K * x, K * w / 2), (K * x, K * 0.11), color="muted", width=style.CONSTR)
        a.segment((K * x, -K * w / 2), (K * x, -K * 0.11), color="muted", width=style.CONSTR)
        a.arrow((K * x, K * 0.11), (K * x, K * w / 2), color="muted", width=style.CONSTR)
        a.arrow((K * x, -K * 0.11), (K * x, -K * w / 2), color="muted", width=style.CONSTR)
        a.label((K * x, K * 0.11), rf"{w:.2f}\ \mathrm{{mm}}", pos="above", size="footnotesize", gap=2)
    a.caption = "without field"
    band(b, upper, hw)
    band(b, lower, hw)
    length(b, -0.17)
    y0, y1 = lower(0) + hw(0), upper(0) - hw(0)
    ph.dimension(b, (0.0, K * y0), (0.0, K * y1), r"a")
    xr = K * (XE + 0.08)
    for y in (upper(0), lower(0)):
        b.segment((0.15, K * y), (xr + 0.1, K * y), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(b, (xr, K * upper(0)), (xr, K * lower(0)), r"b")
    b.arrow((-K * (XE + 0.12), -0.3), (-K * (XE + 0.12), 0.5), color="ink", width=style.VECTOR)
    b.text((-K * (XE + 0.12), 0.5), "towards knife edge", pos="above", size="footnotesize", gap=2)
    b.label((K * 0.3, K * 0.2), r"a = 0.11\ \mathrm{mm},\quad b = 0.20\ \mathrm{mm}", pos="right",
            size="footnotesize")
    b.caption = "with field"
