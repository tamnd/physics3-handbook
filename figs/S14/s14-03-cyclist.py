"""S14, Chapter 3, fig:acc-cyclist. A cyclist brakes from 8 m/s to rest in 2 s (ex:acc-cyclist), not to scale.

The axis x points in the direction of the ride. At 0, 1 and 2 s the cyclist is at 0, 6 and 8 m (x = 8 t - 2 t^2) and
the velocity is 8, 4 and 0 m/s; the acceleration is -4 m/s^2 until the bicycle stops, so the last
drawing has no acceleration arrow. The places are to scale along the road,
0.6 units of the drawing per metre; the lengths of the open arrows are 0.18 units per m/s.
"""

from _s14_03a import CYC_A, CYC_V0, acc_arrow, bicycle, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

TIMES = [0, 1, 2]
XS = [CYC_V0 * t + 0.5 * CYC_A * t * t for t in TIMES]
VS = [CYC_V0 + CYC_A * t for t in TIMES]
assert XS == [0.0, 6.0, 8.0] and VS == [8.0, 4.0, 0.0]
K, KV = 0.6, 0.18

ALT = ("A cyclist drawn three times along a straight road, at 0 m, 6 m and 8 m, with the times t = 0, t = 1 s and "
       "t = 2 s under them. Above the first an open arrow to the right is marked v = 8 m/s; above the second a "
       "shorter open arrow is marked v = 4 m/s; the third is marked v = 0. Above the first two cyclists a thin solid "
       "arrow of the same length points to the left and is marked a. An axis x under the road points right.")


@figure("s14-03-cyclist", size=(4.6, 2.0), alt=ALT)
def cyclist(c):
    ph.ground(c, -0.8, 5.6, 0.0)
    for t, x, v in zip(TIMES, XS, VS):
        px = K * x
        bicycle(c, (px, 0.0), s=0.95, color="accent")
        if v > 0:
            open_arrow(c, (px, 1.35), (px + KV * v, 1.35), w=0.04, head=0.2)
            c.label((px + KV * v / 2, 1.42), rf"v = {v:.0f}\,\mathrm{{m/s}}", pos="above", color="accent", gap=3)
            acc_arrow(c, (px + 0.35, 2.05), (px - 0.35, 2.05))
            c.label((px - 0.35, 2.05), "a", pos="left", gap=2)
        else:
            c.label((px, 1.42), "v = 0", pos="above", color="accent", gap=3)
        c.label((px, -0.25), "t = 0" if t == 0 else rf"t = {t}\,\mathrm{{s}}", pos="below", gap=2)
    y = -0.85
    c.path([(-0.6, y), (5.6, y)], color="ink", width=style.AXIS, arrow="->")
    c.label((5.6, y), "x", pos="right", gap=2)
