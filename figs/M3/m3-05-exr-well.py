"""M3, Chapter 5, fig:orb-exr-well. Paths through a sphere of radius a = 1 that pulls a particle in at its surface,
U = -U_0 inside, with U_0 = 3E: inside the speed is n = 2 times larger, and a path bends like a ray of light,
sin(alpha) = n sin(beta). The impact parameters are 0.2, 0.4, 0.6, 0.8 and 0.95 a; the scattering angle is
2 (alpha - beta), 31.0 degrees at b = a/2 and at most 120 degrees."""

import math

import numpy as np

from phb.figlib import figure, style

N = 2.0
BS = (0.2, 0.4, 0.6, 0.8, 0.95)


def ray(b, out=1.6):
    """The entry, the exit and the far end of the path at the height b, and the angle of the exit (radians)."""
    al = math.asin(b)
    be = math.asin(b / N)
    p = np.array([-math.cos(al), b])
    th_in = al - be                                  # the turn at the entry, towards the centre (downward)
    v = np.array([math.cos(th_in), -math.sin(th_in)])
    t = -2 * np.dot(p, v)                            # the chord
    q = p + t * v
    th = 2 * (al - be)
    w = np.array([math.cos(th), -math.sin(th)])
    return p, q, q + out * w, th


assert round(math.degrees(ray(0.5)[3]), 1) == 31.0
assert abs(np.hypot(*ray(0.8)[1]) - 1) < 1e-12
assert round(math.degrees(2 * (math.pi / 2 - math.asin(1 / N)))) == 120

ALT = ("A shaded circle. Five straight lines come in from the left at different heights above the axis. Each bends "
       "down as it enters the circle, crosses it in a straight line, and bends down again as it leaves, so it goes "
       "out below the axis on the right; the higher the line came in, the more it is turned.")


@figure("m3-05-exr-well", size=(3.2, 2.0), alt=ALT)
def exr_well(c):
    c.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE, fill="light")
    c.segment((-2.0, 0.0), (2.2, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    for b in BS:
        p, q, e, _ = ray(b)
        c.path([(-2.0, b), tuple(p), tuple(q)], color="accent", width=style.VECTOR)
        c.arrow(tuple(q), tuple(e), color="accent", width=style.VECTOR)
    c.segment((0.0, 0.0), (0.0, -1.0), color="ink", width=style.CTRL)
    c.label((0.0, -0.5), "a", pos="left", gap=2)
