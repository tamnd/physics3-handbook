"""F3, Chapter 5, fig:grd-wall. The temperature in a brick wall and the heat flux across it, from ex:grd-wall.

A wall of the thickness L = 0.25 m with lambda = 0.70 W/(m K), its inner face at 18 C and its outer face at 2 C. The
depth x is measured from the inner face, so the room is at x < 0. (a) T(x) = 18 - 64 x, a straight line, with
grad T = -64 K/m along x: it points back into the room. (b) The wall seen edge-on, shaded from warm (dark) to cold
(light), with its isotherms every 2 C as lines across it (planes seen edge-on) and the heat flux q = 44.8 W/m^2
(asserted) in the accent, out of the room, at a right angle to them.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

L, LAM, TIN, TOUT = 0.25, 0.70, 18.0, 2.0
DTDX = (TOUT - TIN) / L
Q = -LAM * DTDX
assert abs(DTDX + 64.0) < 1e-12 and abs(Q - 44.8) < 1e-9


def T(x):
    return TIN + DTDX * x


ALT = ("(a) A graph of the temperature in degrees against the depth x in metres, from minus 0.2 to 0.35. It is flat "
       "at 18 degrees in the room on the left, falls on a straight line across the wall, shaded, from 18 degrees "
       "at x = 0 to 2 degrees at x = L = 0.25, and is flat at 2 degrees outdoors. An arrow grad T under the "
       "sloping line points to the left, into the room. (b) The wall seen edge-on, a vertical band shaded dark "
       "grey at its inner face on the left and light at its outer face on the right, with thin vertical lines "
       "across it where the temperature is 16, 14 and so on down to 4 degrees. Three coloured arrows q cross "
       "the lines from left to right, out of the room. The words room and outdoors are on the two sides.")


@figure("f3-05-wall", size=(WIDE, 2.1), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def wall(a, b):
    f = ph.Frame(a, (-0.20, 0.35), (0, 20), box=(0, 0, 2.6, 1.7))
    f.axes("x", "T", "m", r"^\circ C", xticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3], yticks=[0, 5, 10, 15, 20])
    a.region([f(0, 0), f(L, 0), f(L, 20), f(0, 20)], color="ink", k=0.9)
    f.curve(([-0.20, 0, L, 0.35], [TIN, TIN, TOUT, TOUT]))
    a.label(f(L, 20), "L", pos="above", size="footnotesize")
    p = f(0.165, 6.0)
    a.path([p, f(0.065, 6.0)], color="ink", width=style.VECTOR, arrow="->")
    a.label(f(0.115, 6.0), r"\nabla T", pos="below", size="footnotesize")
    a.text(f(-0.095, 14.5), "room", pos="below", size="footnotesize")
    a.text(f(0.30, 5.0), "outdoors", pos="above", size="footnotesize")
    a.caption = "the temperature"

    w, h = 1.25, 1.7                           # the wall in the drawing: L across, a height of wall
    n = 30
    for i in range(n):
        x0 = i * w / n
        k = 0.55 + 0.4 * (i + 0.5) / n
        b.path([(x0, 0), (x0 + w / n, 0), (x0 + w / n, h), (x0, h)], color=None, closed=True,
               fill=tint("ink", k), layer=0)
    for t in range(4, 17, 2):
        x = (t - TIN) / DTDX / L * w
        b.path([(x, 0), (x, h)], color="muted", width=style.CTRL)
    b.path([(0, 0), (w, 0), (w, h), (0, h)], color="ink", width=style.VECTOR, closed=True)
    for y in (0.35, 0.85, 1.35):
        b.path([(-0.25, y), (w + 0.3, y)], color="accent", width=style.CURVE, arrow="->")
    b.label((w + 0.3, 1.35), r"\mathbf{q}", pos="right", color="accent")
    ph.dimension(b, (0, h), (w, h), "L", offset=0.18)
    b.text((-0.15, 1.65), "room", pos="left", size="footnotesize")
    b.text((w + 0.12, 1.65), "outdoors", pos="right", size="footnotesize")
    b.caption = "the heat flux"
