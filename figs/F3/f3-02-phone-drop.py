"""F3, Chapter 2, fig:ser-phone-drop. Three frames of the falling phone of ex:ser-phone-speed.

The exact curve is y = 1.80 m - g t^2/2 with g = 9.80665 m/s^2. Rounded to a millimetre it gives the three readings
of the example, 1.015, 0.807 and 0.574 m at 0.40, 0.45 and 0.50 s (asserted), drawn with bars of 0.5 mm. The central
chord (accent) has the slope -4.41 m/s, the tangent at 0.45 s -g (0.45 s) = -4.41 m/s, the forward chord -4.66 m/s and
the backward chord -4.16 m/s (asserted). The second difference is -10.0 m/s^2 (asserted).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

G, Y0, H = 9.80665, 1.80, 0.05
TS = (0.40, 0.45, 0.50)


def y(t: float) -> float:
    return Y0 - G * t ** 2 / 2


YS = (1.015, 0.807, 0.574)
assert all(round(y(t), 3) == r for t, r in zip(TS, YS, strict=True))
CEN, FWD, BWD = (YS[2] - YS[0]) / (2 * H), (YS[2] - YS[1]) / H, (YS[1] - YS[0]) / H
V = -G * TS[1]
assert round(CEN, 2) == -4.41 and round(V, 2) == -4.41 and round(FWD, 2) == -4.66 and round(BWD, 2) == -4.16
assert round((YS[2] - 2 * YS[1] + YS[0]) / H ** 2, 1) == -10.0

ALT = ("A graph of the height y in metres against the time t in seconds, from 0.38 to 0.52 seconds: a curve that "
       "falls ever more steeply. Three readings lie on it, y 1 = 1.015 metres at 0.40 seconds, y 2 = 0.807 metres at "
       "0.45 seconds and y 3 = 0.574 metres at 0.50 seconds. The central chord from y 1 to y 3 has the slope minus "
       "4.41 metres per second; a thin tangent at 0.45 seconds runs parallel to it, just above. A dashed forward chord "
       "from y 2 to y 3 is steeper, with the slope minus 4.66 metres per second.")


@figure("f3-02-phone-drop", size=(4.4, 2.9), alt=ALT)
def phone_drop(c):
    f = ph.Frame(c, (0.38, 0.52), (0.45, 1.15), box=(0, 0, 7.4, 5.6))
    f.axes("t", "y", "s", "m", xticks=[0.40, 0.45, 0.50], xticklabels=["0.40", "0.45", "0.50"],
           yticks=[0.6, 0.8, 1.0])
    f.curve(y, 0.38, 0.52, color="ink", width=style.VECTOR)
    t0, t1 = 0.385, 0.515
    c.segment(f(t0, y(TS[1]) + V * (t0 - TS[1])), f(t1, y(TS[1]) + V * (t1 - TS[1])), color="ink", width=style.CTRL)
    c.segment(f(TS[0], YS[0]), f(TS[2], YS[2]), color="accent", width=style.CURVE)
    c.segment(f(TS[1], YS[1]), f(TS[2], YS[2]), color="ink", width=style.VECTOR, dash="dashed")
    f.errorbars(np.array(TS), np.array(YS), yerr=0.0005, cap=0, r=2.2)
    for k, pos in ((0, "below left"), (1, "above right"), (2, "below left")):
        c.label(f(TS[k], YS[k]), f"y_{k + 1}", pos=pos, gap=4)
    c.label(f(0.425, YS[0] + CEN * 0.025), f"{CEN:.2f}\\ \\mathrm{{m/s}}", pos="below left", color="accent", gap=5)
    c.label(f(0.49, YS[1] + FWD * 0.04), f"{FWD:.2f}\\ \\mathrm{{m/s}}", pos="above right", gap=5)
