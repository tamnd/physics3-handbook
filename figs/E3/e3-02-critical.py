"""E3, Chapter 2, fig:rfr-critical (eq:rfr-critical). A lamp 2.4 units under water (n = 1.333) sends three rays to the
surface: ray 1 at 30 degrees leaves at 41.8 degrees, ray 2 at the critical angle 48.6 degrees grazes the surface, and
ray 3 at 65 degrees is totally reflected (all asserted).
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, mark, ray, snell, water
from phb.figlib import figure, style

D = 2.4
TC = math.degrees(math.asin(1 / N_WATER))
assert round(TC, 1) == 48.6
T1, T3 = 30.0, 65.0
T1_OUT = snell(T1, N_WATER, 1.0)
assert round(T1_OUT, 1) == 41.8 and snell(T3, N_WATER, 1.0) is None

LAMP = np.array([0.0, -D])


def hit(t):
    return np.array([D * math.tan(math.radians(t)), 0.0])


def up(t):
    return np.array([math.sin(math.radians(t)), math.cos(math.radians(t))])


def down(t):
    return np.array([math.sin(math.radians(t)), -math.cos(math.radians(t))])


Q1, Q2, Q3 = hit(T1), hit(TC), hit(T3)

ALT = ("A lamp under water sends three rays up and to the right to the flat surface, each steeper than the one before. "
       "Ray 1 meets the surface at a small angle from the normal; it leaves into the air, bent away from the normal, "
       "and a faint part is reflected back down. Ray 2 meets the surface at the critical angle theta c, and the ray "
       "that leaves runs along the surface. Ray 3 meets the surface at a larger angle, and all of it is reflected "
       "back down into the water.")


@figure("e3-02-critical", size=(W(0.8), 2.3), alt=ALT)
def critical(c):
    c.view(-1.0, 7.0, -2.9, 1.5)
    water(c, -0.9, 6.9, -2.75, 0.0)
    c.segment((-0.9, 0.0), (6.9, 0.0), color="ink", width=style.VECTOR)
    for q in (Q1, Q2, Q3):
        c.segment(q + (0, 0.75), q - (0, 0.75), color="muted", width=style.CTRL, dash="dashed")
    ray(c, LAMP, Q1, width=style.VECTOR)
    ray(c, Q1, Q1 + 1.35 * up(T1_OUT), width=style.VECTOR)
    ray(c, Q1, Q1 + 0.55 * down(T1), width=style.CTRL, at=0.6)
    ray(c, LAMP, Q2, width=style.VECTOR)
    ray(c, Q2, Q2 + 1.7 * up(88.5), width=style.VECTOR)
    ray(c, LAMP, Q3, width=style.VECTOR)
    ray(c, Q3, Q3 + 1.75 * down(T3), width=style.VECTOR)
    mark(c, Q2, Q2 - (0, 1), LAMP, r"\theta_\mathrm{c}", r=30)
    c.point(LAMP, None)
    c.text(LAMP, "lamp", pos="left")
    c.text(Q1 + 1.35 * up(T1_OUT), "1", pos="right")
    c.text(Q2 + 1.7 * up(88.5), "2", pos="right")
    c.text(Q3 + 1.75 * down(T3), "3", pos="above right")
    c.text((6.9, 0.0), "air", pos="above left")
    c.text((6.9, -2.75), "water", pos="above left")
