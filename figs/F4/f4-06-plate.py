"""F4, Chapter 6, fig:pde-plate. The steady temperature of a large plate heated along a strip of its edge.

The edge y = 0 is at 20 C except the heater |x| < a = 1 cm at 60 C; T = 20 C + 40 K phi/pi (@eq:pde-plate), with
phi the angle that the heater subtends (_f4_06b). (a) The plate for |x| <= 4 cm and 0 <= y <= 3 cm: grey bands,
darker where hotter, between the isotherms 25, 30, 40 and 50 C (ink arcs through the ends of the heater; the 40 C
one is the semicircle of radius a), the heater as a thick bar, and three heat-flow lines on each side (accent arcs
of the circles |z - a|/|z + a| = m for m = 0.2, 0.45, 0.7, which cross the isotherms at right angles), with
arrows. (b) T on the centre line x = 0 against the height y: T = 20 + (80/pi) arctan(a/y), 60 C at the edge, 40 C
at y = a (dot), 31.807 C at y = 2a (asserted).
"""

import math

import numpy as np
from _f4_06b import A, clip_line, plate_t, shade_plate

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-4.0, 4.0, 0.0, 3.0)
LEVELS = [25, 30, 40, 50]
TINTS = [0.90, 0.80, 0.66, 0.52]
Y = np.linspace(0.02, 3.0, 300)
TC = 20 + 80 / math.pi * np.arctan(A / Y)
assert np.allclose(TC, plate_t(0.0, Y))
assert round(float(plate_t(0.0, 2 * A)), 3) == 31.807


def flow(m, n=181):
    """The upper half of the circle |z - a|/|z + a| = m (m < 1), from its foot in the heater to its foot outside."""
    xc, r = A * (1 + m * m) / (1 - m * m), 2 * A * m / (1 - m * m)
    t = np.linspace(math.pi, 0.0, n)
    return np.stack([xc + r * np.cos(t), r * np.sin(t)], axis=1)


for _m in (0.2, 0.45, 0.7):     # the flow lines cross the isotherms at right angles: grad T is along the line
    _p = flow(_m)[60]
    _d = flow(_m)[61] - flow(_m)[59]
    _h = 1e-6
    _g = np.array([plate_t(_p[0] + _h, _p[1]) - plate_t(_p[0] - _h, _p[1]),
                   plate_t(_p[0], _p[1] + _h) - plate_t(_p[0], _p[1] - _h)])
    assert abs(_g[0] * _d[1] - _g[1] * _d[0]) < 1e-6 * np.hypot(*_g) * np.hypot(*_d)

ALT = ("(a) A wide strip of plate seen from the side of its lower edge, 8 centimetres wide and 3 high, shaded in "
       "greys that darken towards a short heater bar in the middle of the lower edge. Four arcs, all through the two "
       "ends of the heater, mark the temperatures 25, 30, 40 and 50 degrees; the 40 degree one is a semicircle. "
       "Coloured arcs with arrows leave the heater and come down on the cold edge on either side, crossing the "
       "grey arcs at right angles. (b) A graph of the temperature against the height above the middle of the "
       "heater, from 0 to 3 centimetres: it falls from 60 degrees at the edge, through 40 at 1 centimetre (a dot), "
       "to about 28 at 3 centimetres.")


@figure("f4-06-plate", size=(FULL, 1.9), panels=2, ratios=(2.2, 1.0), share=False, alt=ALT)
def plate(a, b):
    a.view(-4.2, 4.2, -0.45, 3.15)
    shade_plate(a, BOX, LEVELS, TINTS)
    a.path([(BOX[0], 0.0), (BOX[1], 0.0)], color="ink", width=style.AXIS)
    for m in (0.2, 0.45, 0.7):
        for sgn in (1, -1):
            pts = flow(m) * np.array([sgn, 1.0])
            for piece in clip_line(pts, BOX):
                a.path(piece, color="accent", width=style.VECTOR)
            i = 90 if m < 0.6 else 70
            a.arrow(pts[i], pts[i + 3], color="accent", width=style.VECTOR)
    a.path([(-A, 0.0), (A, 0.0)], color="ink", width=3.0)
    a.label((0.0, 0.0), "60\\,\\mathrm{°C}", pos="below", size="small", gap=4)
    a.label((-3.0, 0.0), "20\\,\\mathrm{°C}", pos="below", size="small", gap=3)
    a.label((3.0, 0.0), "20\\,\\mathrm{°C}", pos="below", size="small", gap=3)
    for lev, (x, y) in zip(LEVELS, ((2.448, 1.5), (0.0, 2.414), (0.0, 1.0), (0.0, 0.414))):
        a.label((x, y), f"{lev}", pos="above" if x == 0 else "right", size="small", gap=1.5)
    a.caption = "isotherms and the flow of heat"

    f = ph.Frame(b, (0, 3), (0, 65), box=(0, 0, 1.6, 1.55))
    f.axes("y", "T", "cm", "°C", xticks=[0, 1, 2, 3], yticks=[0, 20, 40, 60], grid=False)
    b.path([f(0, 20), f(3, 20)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((np.concatenate([[0.0], Y]), np.concatenate([[60.0], TC])), color="accent", width=style.CURVE)
    f.point(1.0, 40.0, r=1.8)
    b.label(f(1.0, 40.0), "40\\,\\mathrm{°C}", pos="above right", size="small", gap=3)
    b.caption = "on the centre line"
