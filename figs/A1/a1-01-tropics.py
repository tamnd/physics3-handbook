"""A1, Chapter 1, fig:sky-tropics. The Earth at the June solstice, cut through its axis and the Sun, with the sunlight
from the right and the night half grey.

The axis leans toward the Sun by eps = 23.44 degrees, so the noon Sun is overhead at the latitude eps (the tropic of
Cancer). The circles of latitude are seen edge on, as chords at right angles to the axis: the tropics at +-23.44 and
the polar circles at 90 - 23.44 = 66.56 degrees. The left end of the chord of the Arctic circle lies on the line
between day and night, so the whole circle is in the light; the Antarctic circle is all in the dark. Hanoi (21.03 N),
Ho Chi Minh City (10.82 N) and Sydney (33.87 S) are marked at their latitudes on the side of the noon.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure, style, tint

EPS = 23.44
e = math.radians(EPS)
U = np.array([math.sin(e), math.cos(e)])        # the axis, toward the north pole
Q = np.array([math.cos(e), -math.sin(e)])       # the equator, toward the Sun's side


def at(lat, side=1):
    """The point of the outline at latitude lat on the noon side (side=1, right) or the midnight side (-1)."""
    p = math.radians(lat)
    return side * math.cos(p) * Q + math.sin(p) * U


# the tropic of Cancer meets the noon side where the Sun is overhead, (1, 0); the Arctic circle ends on the terminator
assert np.allclose(at(EPS), (1, 0)) and abs(at(90 - EPS, -1)[0]) < 1e-12 and abs(at(EPS - 90, 1)[0]) < 1e-12
assert round(90 - EPS, 2) == 66.56

# (latitude, label, dash)
CIRCLES = [(66.56, r"Arctic circle, $66.56^\circ$ N", "dotted"),
           (23.44, r"tropic of Cancer, $23.44^\circ$ N", "dashed"),
           (0.0, "equator", "solid"), (-23.44, r"tropic of Capricorn, $23.44^\circ$ S", "dashed"),
           (-66.56, r"Antarctic circle, $66.56^\circ$ S", "dotted")]
XL = -1.12         # the x of the ends of the leaders to the labels of the circles
PLACES = [("Hanoi", 21.0285), ("Ho Chi Minh City", 10.8231), ("Sydney", -33.8688)]

ALT = ("A circle for the Earth at the June solstice, with sunlight in horizontal lines coming from the right and the "
       "left half, the night side, grey. The axis through the poles leans to the right, toward the Sun, by 23.44 "
       "degrees. Five lines cross the Earth at right angles to the axis: the Arctic circle at 66.56 degrees north, "
       "the tropic of Cancer at 23.44 degrees north, the equator, the tropic of Capricorn at 23.44 degrees south "
       "and the Antarctic circle at 66.56 degrees south. The tropic of Cancer meets the right edge where the Sun "
       "is overhead. The Arctic circle lies all on the lit side, the Antarctic circle all on the dark side. Dots "
       "on the right edge mark Hanoi, a little below the tropic of Cancer, Ho Chi Minh City, and Sydney in the south. "
       "The small Sun on the right is not to scale.")


@figure("a1-01-tropics", size=(WIDE, 2.9), alt=ALT)
def tropics(c):
    t = np.linspace(math.pi / 2, 3 * math.pi / 2, 91)
    c.region([(math.cos(a), math.sin(a)) for a in t], color="muted", k=0.55)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    c.segment(-1.3 * U, 1.3 * U, color="ink", width=style.VECTOR)
    c.text(1.3 * U, "N", pos="above", gap=1.5)
    c.text(-1.3 * U, "S", pos="below", gap=1.5)
    for lat, name, dash in CIRCLES:
        a, b = at(lat, -1), at(lat, 1)
        c.segment(a, b, color="ink", width=0.6 if lat else 0.8, dash=dash)
        c.segment(a, (XL, a[1]), color="muted", width=style.CONSTR)
        c.text((XL, a[1]), name, pos="left", gap=2)
    for y in (0.85, 0.6, 0.35, -0.55):
        x = math.sqrt(1 - y * y)
        c.arrow((2.0, y), (x + 0.06, y), color="accent", width=0.7)
    c.text((2.0, 0.85), "sunlight", pos="right", gap=3, color="accent")
    for name, lat in PLACES:
        p = at(lat)
        c.point(p, r=2.3)
        c.text(p, name, pos="above right" if name == "Hanoi" else "right", gap=3)
    k.sun(c, (2.35, 0.35), r=0.14, ray=0.09)
    k.not_to_scale(c, (1.45, -1.25), pos="right")
