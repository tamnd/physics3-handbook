"""F1, Chapter 10, fig:ssm-steak. The part of the step of temperature, (T - T0)/(Ts - T0), across a steak 3 cm thick
with D = 1.4e-7 m^2/s and both faces held at Ts from t = 0, at 1, 3, 10 and 30 minutes. Solid: the series of B1
Chapter 6, eq:cok-slab-series (_f1_10.steak_series). Dashed: the sum of the two self-similar fronts from the faces,
erfc(x/(2 sqrt(D t))) + erfc((L - x)/(2 sqrt(D t))) (_f1_10.steak_fronts). The dotted line is the whole step.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_10 import STEAK_L, STEAK_MIN, steak_fronts, steak_series

COLS = ["series1", "series2", "series3", "series4"]
XR, YR = (0, 30), (0, 1.6)
LABEL_X = {1: 2.6, 3: 4.5, 10: 15.0, 30: 15.0}

ALT = ("A graph of the part of the step that has arrived, from 0 to 1.5 up, against the depth x in millimetres, "
       "from 0 to 30 across, with a dotted level line at 1. Four solid curves, marked 1 min, 3 min, 10 min and 30 "
       "min, are 1 at both faces and dip in the middle. At 1 min the dip reaches zero within a few millimetres of "
       "each face; at 10 min the middle is at one half; at 30 min it is near 0.9. A dashed curve in the colour of "
       "each lies on the solid curve at 1, 3 and 10 min. At 30 min the dashed curve lies above the solid one and "
       "rises to 1.5 at the faces.")


@figure("f1-10-steak", size=(FULL, 2.6), alt=ALT)
def steak(c):
    f = Frame(c, XR, YR, (0, 0, 4.4, 2.1))
    f.axes(xlabel=r"$x$ (mm)", ylabel=r"$(T - T_0)/(T_\mathrm{s} - T_0)$", xticks=[0, 10, 20, 30],
           yticks=[0, 0.5, 1.0, 1.5], xticklabels=["0", "10", "20", "30"], yticklabels=["0", "0.5", "1", "1.5"])
    f.hline(1.0, color="ink", width=0.6, dash="dotted")
    xs = [30 * i / 300 for i in range(301)]
    for m, col in zip(STEAK_MIN, COLS):
        t = 60 * m
        c.path(f.pts(xs, [steak_series(x * 1e-3, t) for x in xs]), color=col, width=1.0)
        c.path(f.pts(xs, [steak_fronts(x * 1e-3, t) for x in xs]), color=col, width=0.8, dash="dashed")
        xl = LABEL_X[m]
        c.text(f(xl, steak_series(xl * 1e-3, t)), f"{m} min", pos="above right" if m < 10 else "below", gap=3,
               color=col)
    assert abs(STEAK_L - 0.030) < 1e-12
