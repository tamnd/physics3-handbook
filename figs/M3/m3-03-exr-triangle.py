"""M3, Chapter 3, fig:act-exr-triangle. The trial path of exr:act-triangle for a ball thrown up and caught after T =
1.0 s: up at a steady speed to h at T/2 and down again (ink), with h = g T^2/8 = 1.23 m, the best h; the true parabola
z = (g/2) t (T - t) with the same top is dashed."""

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H = k.G * k.T ** 2 / 8
assert abs(H - 1.226) < 1e-3 and abs(k.z_true(k.T / 2) - H) < 1e-12
ALT = ("A graph of the height against time, from 0 to T. A black path rises in a straight line to the height h at "
       "T over 2 and falls in a straight line back to zero at T, like a roof. A dashed parabola with the same top "
       "runs above the roof on both sides.")


@figure("m3-03-exr-triangle", size=(0.6 * FULL, 2.2), alt=ALT)
def triangle(c):
    f = ph.Frame(c, (0, 1), (0, 1.5), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z", xticks=[0, 0.5, 1], xticklabels=["0", "T/2", "T"], yticks=[0, H], yticklabels=["0", "h"])
    f.curve(k.z_true, 0, 1, color="muted", width=style.CTRL, dash="dashed")
    c.path([f(0, 0), f(0.5, H), f(1, 0)], color="ink", width=style.VECTOR)
    f.point(0.5, H, color="ink", r=2.0)
