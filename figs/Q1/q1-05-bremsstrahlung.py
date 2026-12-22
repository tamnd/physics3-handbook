"""Q1, Chapter 5, fig:xry-bremsstrahlung. Bremsstrahlung, a scheme: the path of an electron bent by the attraction of
a nucleus, a branch of a hyperbola with the nucleus at its focus, longer arrows of the velocity before the bend and
shorter ones after it, and the photon h nu sent out at the bend."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import wavy  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("A scheme of a dot labelled nucleus plus Ze near the centre. A path labelled electron comes in from the left "
       "along a straight line above the nucleus, bends down around it, and leaves to the lower right more slowly, "
       "shown by shorter arrows. From the bend a wavy arrow labelled photon h nu goes up to the right.")

P, ECC, PHI0 = 1.8, 2.0, 60.0       # the hyperbola r = P / (1 + ECC cos(phi - PHI0)), the nucleus at the origin


def at(phi: float) -> tuple[float, float]:
    r = P / (1 + ECC * math.cos(math.radians(phi - PHI0)))
    return r * math.cos(math.radians(phi)), r * math.sin(math.radians(phi))


PATH = [at(PHI0 + 119 - 238 * s / 600) for s in range(601)]
PATH = [p for p in PATH if -3.2 <= p[0] <= 3.0 and p[1] > -2.5]


def tangent(k: int, axis: int, value: float, length: float, shift: tuple[float, float]):
    """An arrow of the velocity of the given length, along the path where its coordinate axis has the value, moved
    off the path by shift; k = 0 searches the incoming arm and k = 1 the outgoing arm."""
    half = PATH[: len(PATH) // 2] if k == 0 else PATH[len(PATH) // 2:]
    i = min(range(len(half) - 1), key=lambda j: abs(half[j][axis] - value))
    p, q = half[i], half[i + 1]
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    a = (p[0] + shift[0], p[1] + shift[1])
    return a, (a[0] + length * (q[0] - p[0]) / d, a[1] + length * (q[1] - p[1]) / d)


@figure("q1-05-bremsstrahlung", size=(WIDE, 2.4), alt=ALT)
def bremsstrahlung(c):
    c.path(PATH, color="ink", width=style.CURVE)
    c.point((0, 0), color="accent", r=3.0)
    c.label((0, 0), r"+Ze", pos="below left", gap=4, color="accent")
    c.text((0, 0), "nucleus", pos="below right", gap=6)
    for x in (-3.0, -1.9):
        c.arrow(*tangent(0, 0, x, 0.8, (0.0, 0.3)), width=style.VECTOR)
    for y in (-1.1, -1.9):
        c.arrow(*tangent(1, 1, y, 0.45, (0.3, 0.1)), width=style.VECTOR)
    c.text(PATH[0], "electron", pos="below right", gap=5)
    b = at(PHI0)
    wavy(c, (b[0] + 0.1, b[1] + 0.1), (b[0] + 1.6, b[1] + 1.2), color="accent", width=style.VECTOR, waves=3.5)
    c.text((b[0] + 1.6, b[1] + 1.2), r"photon $h\nu$", pos="right", color="accent", gap=3)
