"""F1, Chapter 10, fig:ssm-steak. The part of the step of temperature, (T - T0)/(Ts - T0), across a steak 3 cm thick
with D = 1.4e-7 m^2/s and both faces held at Ts from t = 0, at 1, 3, 10 and 30 minutes. Solid: the series of B1
Chapter 6, eq:cok-slab-series (_f1_10.steak_series). Dashed: the sum of the two self-similar fronts from the faces,
erfc(x/(2 sqrt(D t))) + erfc((L - x)/(2 sqrt(D t))) (_f1_10.steak_fronts). The dotted line is the whole step.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_10 import STEAK_L, STEAK_MIN, steak_fronts, steak_series

COLS = ["series1", "series2", "series3", "series4"]
XR, YR = (0, 30), (0, 1.3)
HALF_L = 15.0                                                   # mm, the middle
LABEL_AT = {1: (0.10, "right"), 3: (0.30, "right"), 10: (None, "below"), 30: (None, "below")}


def arrived_series(x_mm, t):
    """The part of the step that has arrived at the depth x_mm from one face, from the series of B1."""
    return 1 - steak_series((x_mm - HALF_L) * 1e-3, t)


def arrived_fronts(x_mm, t):
    """The same from the sum of the two self-similar fronts."""
    return 1 - steak_fronts((x_mm - HALF_L) * 1e-3, t)


def depth_at(level, t):
    """The depth (mm) in the left half where the series curve at t falls to the level, by bisection."""
    lo, hi = 0.0, HALF_L
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if arrived_series(mid, t) > level else (lo, mid)
    return lo


ALT = ("A graph of the part of the step that has arrived, from 0 to a little above 1 up, against the depth x in "
       "millimetres, from 0 to 30 across, with a dotted level line at 1. Four solid curves, marked 1 min, 3 min, 10 "
       "min and 30 min, are 1 at both faces and dip in the middle. At 1 min the curve falls to near zero about 10 "
       "mm from each face; at 10 min the middle is at one half; at 30 min it is near 0.9. A dashed curve in the "
       "colour of each lies on the solid curve at 1, 3 and 10 min. At 30 min the dashed curve lies above the solid "
       "one and rises to about 1.2 at the faces.")


@figure("f1-10-steak", size=(FULL, 2.6), alt=ALT)
def steak(c):
    f = Frame(c, XR, YR, (0, 0, 4.4, 2.1))
    f.axes(xlabel=r"$x$ (mm)", ylabel=r"$(T - T_0)/(T_\mathrm{s} - T_0)$", xticks=[0, 10, 20, 30],
           yticks=[0, 0.5, 1.0], xticklabels=["0", "10", "20", "30"], yticklabels=["0", "0.5", "1"])
    f.hline(1.0, color="ink", width=0.6, dash="dotted")
    xs = [30 * i / 300 for i in range(301)]
    for m, col in zip(STEAK_MIN, COLS):
        t = 60 * m
        c.path(f.pts(xs, [arrived_series(x, t) for x in xs]), color=col, width=1.0)
        c.path(f.pts(xs, [arrived_fronts(x, t) for x in xs]), color=col, width=0.8, dash="dashed")
        level, pos = LABEL_AT[m]
        xl = HALF_L if level is None else depth_at(level, t)
        c.text(f(xl, arrived_series(xl, t)), f"{m} min", pos=pos, gap=4, color=col, halo=True)
    assert abs(STEAK_L - 0.030) < 1e-12
