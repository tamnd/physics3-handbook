"""S15, Chapter 10, fig:rot-blade (ex:rot-blade). A fan with three blades seen from the front, turning
counterclockwise and slowing down. A point on one blade, 0.20 m from the axis: its velocity v along the tangent, in
the direction of the turn, and its tangential acceleration a_t the other way (_s15_10b.BLD_*). The arrows show
directions only, not sizes to scale.
"""

import numpy as np

from _s15_10b import BLD_R, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

BLADES = (60.0, 180.0, 300.0)  # the blades, degrees; the point is on the first
L_V, L_A = 0.09, 0.06          # the lengths of the arrows in the drawing


def blade(c, a):
    """A blade along the direction a degrees: an oval from the hub out to 0.22 m."""
    u, n = unit(a), unit(a + 90.0)
    t = np.linspace(0.0, 2 * np.pi, 60)
    pts = [tuple(0.125 * u + 0.095 * np.cos(s) * u + 0.032 * np.sin(s) * n) for s in t]
    c.polygon(pts, fill="light", color="ink", width=style.VECTOR)


ALT = ("A fan with three oval blades seen from the front, round a hub whose centre is marked as the axis by a small "
       "circle with a dot. A curved arrow between two blades shows a counterclockwise turn, marked omega. A dashed "
       "line runs along one blade from the axis to a dot near its tip, marked r equals 0.20 m. From the dot an "
       "arrow marked v points along the tangent, in the direction of the turn. A shorter arrow marked a sub t "
       "points the opposite way.")


@figure("s15-10-blade", size=(2.4, 2.0), alt=ALT)
def blade_fig(c):
    o = np.zeros(2)
    for a in BLADES:
        blade(c, a)
    c.circle((0.0, 0.0), 0.035, color="ink", width=style.VECTOR, fill="white")
    axis_mark(c, o, 0.008)
    a0 = BLADES[0]
    p = BLD_R * unit(a0)
    c.path([tuple(0.035 * unit(a0)), tuple(p)], color="muted", width=style.CTRL, dash="dashed")
    c.label(tuple(0.11 * unit(a0) + 0.032 * unit(a0 + 90.0)), rf"r = {BLD_R:.2f}\,\mathrm{{m}}", pos=a0 + 90.0,
            gap=3)
    c.arrow(tuple(p), tuple(p + L_V * unit(a0 + 90.0)), color="ink", width=style.CURVE, label="v",
            pos=a0 + 90.0)
    c.arrow(tuple(p), tuple(p + L_A * unit(a0 - 90.0)), color="accent", width=style.CURVE, label="a_t",
            pos=a0 - 90.0)
    c.point(tuple(p))
    turn_arrow(c, o, 0.13, 205.0, 275.0, ccw=True)
    c.label(tuple(0.13 * unit(240.0)), r"\omega", pos=240.0, gap=3)
