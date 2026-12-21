"""F3, Chapter 5, fig:grd-misc-paths. A field line of gravity is not the path of a body.

(a) Near the ground the field g points straight down, and its field lines are vertical (thin, dashed). A ball
thrown from 1.0 m above the ground at 7.0 m/s and 45 degrees above the horizontal follows a parabola (accent) and
lands 5.9 m away (asserted). At three points of the path the velocity v (ink) is along the path and the field g
(the acceleration, ink) is along the field line, straight down. (b) Far from the Earth (radius R) the field lines
are radial and point to the centre. A satellite on a circle of radius 1.8 R (accent) moves across them: its
velocity is along the circle, at a right angle to the field line through it, and the field turns the velocity
without speeding the satellite up.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

G0, V0, TH, H0 = 9.81, 7.0, math.radians(45.0), 1.0


def ball(t):
    return np.array([V0 * math.cos(TH) * t, H0 + V0 * math.sin(TH) * t - 0.5 * G0 * t * t])


T_LAND = (V0 * math.sin(TH) + math.sqrt((V0 * math.sin(TH)) ** 2 + 2 * G0 * H0)) / G0
assert abs(ball(T_LAND)[0] - 5.9) < 0.06
K = 0.09                                       # m in the drawing for 1 m/s or 1 m/s^2

ALT = ("Two drawings. (a) Flat ground with thin dashed vertical lines, the field lines of gravity, every metre. "
       "A ball is thrown from 1 metre above the ground on the left and flies in a coloured parabola, up to about 2.3 "
       "metres, and lands 5.9 metres away. At three points of the parabola, near the start, at the top and near "
       "the end, an arrow v runs along the path and an arrow g points straight down along the field line. (b) The "
       "Earth as a grey disc with eight dashed straight field lines that point to its centre from all sides. A "
       "coloured circle of 1.8 Earth radii is the orbit of a satellite. At the satellite an arrow v runs along "
       "the circle, across the field line, and an arrow g points along the field line to the centre.")


@figure("f3-05-misc-paths", size=(FULL, 2.4), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def paths(a, b):
    a.view(-0.6, 7.0, -0.5, 3.4)
    a.path([(-0.5, 0), (6.8, 0)], color="ink", width=style.CURVE)
    for x in range(0, 7):
        a.path([(x, 0), (x, 3.2)], color="muted", width=style.CONSTR, dash="dashed")
    ts = np.linspace(0, T_LAND, 120)
    a.path([ball(t) for t in ts], color="accent", width=style.CURVE)
    for t in (0.12, V0 * math.sin(TH) / G0, T_LAND - 0.12):
        p = ball(t)
        v = np.array([V0 * math.cos(TH), V0 * math.sin(TH) - G0 * t])
        a.path([p, p + K * v], color="ink", width=style.VECTOR, arrow="->")
        a.path([p, p + (0, -K * G0)], color="ink", width=style.VECTOR, arrow="->")
        a.point(p)
    p = ball(0.12)
    v = np.array([V0 * math.cos(TH), V0 * math.sin(TH) - G0 * 0.12])
    a.label(p + K * v, r"\mathbf{v}", pos="left", gap=2)
    a.label(p + (0, -K * G0), r"\mathbf{g}", pos="right", gap=2)
    a.caption = "a thrown ball"

    b.view(-2.7, 2.7, -2.5, 2.5)
    b.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.75))
    for k in range(8):
        u = np.array([math.cos(k * math.pi / 4 + 0.2), math.sin(k * math.pi / 4 + 0.2)])
        b.path([2.4 * u, 1.05 * u], color="muted", width=style.CONSTR, dash="dashed", arrow="->")
    b.circle((0.0, 0.0), 1.8, color="accent", width=style.CURVE)
    ph = math.radians(45.0)
    s = 1.8 * np.array([math.cos(ph), math.sin(ph)])
    t = np.array([-math.sin(ph), math.cos(ph)])
    b.path([s, s + 0.75 * t], color="ink", width=style.VECTOR, arrow="->")
    b.path([s, s - 0.5 * s / 1.8], color="ink", width=style.VECTOR, arrow="->")
    b.path([s, s + 0.6 * s / 1.8], color="muted", width=style.CONSTR, dash="dashed")
    b.point(s)
    b.label(s + 0.75 * t, r"\mathbf{v}", pos="left", gap=2)
    b.label(s - 0.5 * s / 1.8, r"\mathbf{g}", pos="below right", gap=2)
    b.text((0.0, 0.0), "Earth", pos="center", size="footnotesize")
    b.caption = "a satellite"
