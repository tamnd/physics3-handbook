"""B1, Chapter 6, fig:cok-collapse, Section 2 (a step at the surface). (a) The temperature near a face held at T_s
from t = 0, theta = erf(x / (2 sqrt(D t))) (eq:cok-erf), with D = 1.4e-7 m^2/s, at 1, 3, 10, 30 and 60 min, against
the depth x in mm. (b) The same five curves, as dots every 2 mm of depth, against x / sqrt(D t): they fall onto the
one curve erfc(z / 2). The asserts check the half-change depths 0.954 sqrt(D t) of the text: 2.8 mm after 1 min,
8.7 mm after 10 min and 21 mm after 60 min."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import D_MEAT

MIN = (1, 3, 10, 30, 60)
COL = ("series1", "series2", "series3", "series4", "series5")
Z50 = 2 * 0.47694                       # erf(0.47694) = 0.5
assert abs(math.erf(0.47694) - 0.5) < 1e-5
HALF = {m: 1000 * Z50 * math.sqrt(D_MEAT * 60 * m) for m in MIN}
assert (round(HALF[1], 1), round(HALF[10], 1), round(HALF[60])) == (2.8, 8.7, 21)


def rise(x_mm, m):
    """(T - T_0) / (T_s - T_0) at the depth x_mm after m minutes."""
    return math.erfc(x_mm / 1000 / (2 * math.sqrt(D_MEAT * 60 * m)))


def depth(level, m):
    """The depth in mm where the rise is level after m minutes, by bisection on erfc."""
    lo, hi = 0.0, 100.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rise(mid, m) > level else (lo, mid)
    return lo


LEVEL = {1: 0.12, 3: 0.12, 10: 0.12, 30: 0.12, 60: 0.4}   # where each curve carries its name

ALT = ("Two graphs. (a) The temperature, from T_0 to T_s, against the depth from 0 to 40 millimetres, at 1, 3, 10, "
       "30 and 60 minutes. Each curve starts at T_s at the face and falls to T_0; the later the time, the deeper "
       "the fall. Half of the step is at about 3, 5, 9, 15 and 21 millimetres. (b) The same values as dots against "
       "x over the square root of D t, from 0 to 4. The dots of all five times lie on one falling curve, which "
       "passes half of the step at about 0.95.")


@figure("b1-06-collapse", size=(5.3, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def collapse(a, b):
    ph.plot_frame(a, 0, 40, 0, 1, x="x", xunit="mm", y="T", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1],
                  yticklabels=["T_0", "", r"T_\mathrm{s}"])
    for m, col in zip(MIN, COL):
        a.curve([(k / 5, rise(k / 5, m)) for k in range(201)], color=col)
        a.label((depth(LEVEL[m], m), LEVEL[m]), rf"\text{{{m}}}", pos="above right" if m == 60 else "right", color=col,
                size="footnotesize")
    a.label((40, 0.9), r"t\ (\mathrm{min})", pos="left", color="mutedtext")
    a.caption = "against the depth"
    ph.plot_frame(b, 0, 4, 0, 1, x=r"x/\sqrt{Dt}", y="T", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1],
                  yticklabels=["T_0", "", r"T_\mathrm{s}"])
    b.curve([(k / 50, math.erfc(k / 100)) for k in range(201)], color="ink", width=0.6)
    for m, col in zip(MIN, COL):
        sq = 1000 * math.sqrt(D_MEAT * 60 * m)
        pts = [(x / sq, rise(x, m)) for x in range(2, 41, 2) if x / sq <= 4]
        for p in pts:
            b.point(p, color=col, r=1.3)
    b.caption = "against x over the square root of D t"
