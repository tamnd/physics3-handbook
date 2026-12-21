"""F3, Chapter 5, fig:grd-partials. The two partial derivatives of the round hill at P, as the slopes of two cuts.

The hill of _f3_05.hill and its point P = (200 m, 300 m), h = 53.25 m. (a) The cut along the x axis through P,
h(x, 300 m), with its tangent at P of the slope dh/dx = -0.1331. (b) The cut along the y axis through P,
h(200 m, y), with its tangent of the slope dh/dy = -0.1997. Both tangents (accent) fall to the right, because the
top of the hill is to the south-west of P. The slopes come from _f3_05.hill_grad, and an assert checks them against
central differences of the cuts.
"""

import numpy as np
from _f3_05 import P_HILL, grad, hill, hill_grad

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PX, PY = P_HILL
HP = hill(PX, PY)
GX, GY = hill_grad(PX, PY)
assert np.allclose(grad(hill, PX, PY), (GX, GY), rtol=1e-6)
assert round(GX, 4) == -0.1331 and round(GY, 4) == -0.1997
D = 170.0                                   # m, the half length of each tangent along its axis

ALT = ("Two graphs of the height of the hill against the position. (a) The height along a line from west to east "
       "through P: a bump that peaks at 0 and falls on both sides, with P on its right side. A coloured tangent "
       "line touches the curve at P and falls to the right with the slope partial h by partial x. (b) The same "
       "along a line from south to north through P: a bump with P farther out on its right side, and a steeper "
       "tangent with the slope partial h by partial y. Both tangents fall to the right.")


def cut(c, xr, f, p, slope, var, name):
    fr = ph.Frame(c, xr, (0, 130), box=(0, 0, 3.2, 2.0))
    fr.axes(var, "h", "m", "m", xticks=[-400, 0, 400], yticks=[0, 50, 100])
    fr.curve(f, xr[0], xr[1], color="ink")
    fr.c.path([fr(p - D, HP - slope * D), fr(p + D, HP + slope * D)], color="accent", width=style.CURVE)
    fr.point(p, HP, color="accent", r=2.2)
    c.label(fr(p, HP), r"\mathrm{P}", pos="below left", gap=3)
    c.label(fr(p + 0.45 * D, HP + slope * 0.45 * D), rf"\partial h/\partial {var} = {slope:.3f}",
            pos="above right", color="accent", gap=6)
    c.caption = name


@figure("f3-05-partials", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def partials(a, b):
    cut(a, (-600, 700), lambda x: hill(x, PY), PX, GX, "x", r"the cut $y = 300$ m")
    cut(b, (-600, 700), lambda y: hill(PX, y), PY, GY, "y", r"the cut $x = 200$ m")
