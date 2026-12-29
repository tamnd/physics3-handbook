"""S15, Chapter 12, fig:amo-diver (02). A diver in the air seen from the side, as a rough stick shape, with the axis
of the somersault through the middle of the body, seen end on. (a) The layout: the body straight, the arms along the
sides; a long curved arrow in the accent round the axis, omega_1. (b) The tuck: the knees pulled to the chest and the
hands on the shins; a short, thicker curved arrow round the axis, omega_2. Under each shape, the moment of inertia of
the rough estimate in 02: about 14 kg m^2 (a thin rod of 60 kg and 1.7 m about its middle) and about 3.5 kg m^2 (a
solid ball of 60 kg and radius 0.38 m) (DV_* of _s15_12a.py).
"""

import numpy as np
from _s15_12a import DV_I_LAYOUT, DV_I_TUCK, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

assert f"{DV_I_LAYOUT:.0f}" == "14" and f"{DV_I_TUCK:.1f}" == "3.5"

ALT = ("Two panels with a diver in the air seen from the side, drawn as a simple stick shape. The axis of the turn "
       "is a small circle with a dot at the middle of the body. (a) Layout: the body is straight and the arms lie "
       "along the sides. A long curved arrow in colour, labelled omega 1, goes round the axis. Under the body: I "
       "about 14 kilogram metres squared. (b) Tuck: the knees are pulled up to the chest and the hands hold the "
       "shins. A short, thicker curved arrow in colour, labelled omega 2, goes round the axis. Under the body: I "
       "about 3.5 kilogram metres squared.")

LIMB, TRUNK = 2.4, 5.0                           # widths in points: the arms and legs, the trunk
TILT = 12.0                                      # (a) the tilt of the straight body, degrees


def rot(p, a):
    u, n = unit(a), unit(a + 90)
    return tuple(p[0] * u + p[1] * n)


def layout(c):
    P = {k: rot(v, TILT) for k, v in dict(foot=(-0.86, 0.0), hip=(-0.08, 0.0), sh=(0.48, 0.0), head=(0.64, 0.0),
                                           hand=(-0.06, 0.07), arm=(0.46, 0.06)).items()}
    c.segment(P["foot"], P["hip"], color="ink", width=LIMB)
    c.segment(P["hip"], P["sh"], color="ink", width=TRUNK)
    c.segment(P["arm"], P["hand"], color="ink", width=LIMB * 0.8)
    c.circle(P["head"], 0.10, color="ink", width=style.VECTOR, fill="white")


def tuck(c):
    hip, sh, head = (-0.14, -0.10), (0.02, 0.22), (0.15, 0.35)
    knee, foot, hand = (0.24, 0.05), (0.05, -0.21), (0.15, -0.07)
    c.path([hip, knee, foot], color="ink", width=LIMB)
    c.segment(hip, sh, color="ink", width=TRUNK)
    c.path([(0.04, 0.20), (0.20, 0.10), hand], color="ink", width=LIMB * 0.8)
    c.circle(head, 0.095, color="ink", width=style.VECTOR, fill="white")


@figure("s15-12-diver", size=(4.2, 2.0), panels=2, ratios=(1.55, 1.0), alt=ALT)
def diver(a, b):
    a.caption = "layout"
    b.caption = "tuck"
    layout(a)
    turn_arrow(a, (0.0, 0.0), 0.95, 40, 140, color="accent")
    a.label(tuple(0.95 * unit(90)), r"\omega_1", pos="above", gap=2.5, color="accent")
    axis_mark(a, (0.0, 0.0), 0.04)
    a.label((0.0, -0.50), r"I \approx 14\ \mathrm{kg\,m^2}", pos="center")

    o = np.array([0.05, 0.05])
    tuck(b)
    turn_arrow(b, tuple(o), 0.52, 40, 140, color="accent", width=1.4)
    b.label(tuple(o + 0.52 * unit(90)), r"\omega_2", pos="above", gap=2.5, color="accent")
    axis_mark(b, tuple(o), 0.04)
    b.label((0.05, -0.50), r"I \approx 3.5\ \mathrm{kg\,m^2}", pos="center")
