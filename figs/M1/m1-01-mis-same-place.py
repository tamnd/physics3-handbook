"""M1, Chapter 1, fig:mis-same-place. Same position is not same speed, for the misconception mis:same-place-same-speed.

Car A: x = 75 + 10 t (m). Car B: from rest at x = 0 with a = 2.0 m/s^2, x = t^2. They meet at t = 15 s (x = 225 m), where B
moves at 30 m/s. The speeds are equal at t = 5 s, where the tangent to B, x = 25 + 10 (t - 5), is parallel to A; then
A is at 125 m and B at 25 m.
"""

from _m1_01 import Frame

from phb.figlib import figure, style

VA, XA, AB = 10.0, 75.0, 2.0


def xa(t):
    return XA + VA * t


def xb(t):
    return 0.5 * AB * t * t


TM = 15.0
TE = VA / AB
assert abs(xa(TM) - xb(TM)) < 1e-9 and AB * TM == 30.0 and TE == 5.0 and xa(TE) - xb(TE) == 100.0

ALT = ("A graph of position against time from 0 to 18 seconds. A straight line for car A starts at 75 metres and rises "
       "steadily. A curve for car B starts at zero and bends up. They cross at 15 seconds and 225 metres, where the "
       "curve is much steeper than the line. A dashed line touches the curve of B at 5 seconds and is parallel to the "
       "line of A; there A is 100 metres ahead of B.")


@figure("m1-01-mis-same-place", size=(3.0, 2.3), alt=ALT)
def same_place(c):
    f = Frame(c, (0, 18.5), (0, 340), (0, 0, 9.0, 6.4))
    f.axes(ylabel="x\\,(\\mathrm{m})", xticks=[5, 10, 15], yticks=[100, 200, 300])
    c.curve(f.fn(xa, 0, 18), color="series1", width=style.CURVE)
    c.curve(f.fn(xb, 0, 18), color="series2", width=style.CURVE)
    c.curve(f.fn(lambda t: xb(TE) + VA * (t - TE), 0.5, 11), color="series2", width=style.CTRL, dash="dashed")
    c.point(f(TM, xa(TM)), color="ink", r=1.7)
    c.point(f(TE, xb(TE)), color="series2", r=1.5)
    c.point(f(TE, xa(TE)), color="series1", r=1.5)
    c.path([f(TE, xb(TE)), f(TE, xa(TE))], color="muted", width=style.CTRL, dash="dotted")
    c.label(f(18, xa(18)), "A", pos="right", gap=2)
    c.label(f(18, xb(18)), "B", pos="right", gap=2)
    c.label(f(TE, (xa(TE) + xb(TE)) / 2), "100\\,\\mathrm{m}", pos="right", gap=2)
