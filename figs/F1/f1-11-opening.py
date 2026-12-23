"""F1, Chapter 11, fig:phe-opening. The tallest mountain of five bodies, from base to peak, drawn to one scale of
height (data/F1/planet-peaks): Maxwell Montes on Venus, the Southern Farside Mountain of the Moon, Mauna Kea on the
Earth (with the sea over its lower 6 km), Boosaule Montes South on Io and Olympus Mons on Mars. Under each body is
the gravity at its surface from _f1_11.GRAV. The shapes and the widths are drawn by hand and are not to scale.
"""

import math

from phb.figlib import FULL, figure, style, tint

from _f1_11 import GRAV, PEAKS

BODIES = ("Venus", "Moon", "Earth", "Io", "Mars")
H = {b: PEAKS[b][1] / 1e3 for b in BODIES}                  # km
assert [round(H[b], 1) for b in BODIES] == [6.4, 7.0, 10.2, 17.5, 21.9]
SEA = 6.0                                                   # km of Mauna Kea under the sea, a round value
K = 1.75 / 22.0                                             # inches per km
Y0 = 0.62                                                   # the base line
X_AXIS = 0.32
XS = (1.0, 1.95, 2.9, 3.85, 4.8)
HALF = 0.42                                                 # half the width of the slot of a mountain


def shape(body: str, u: float) -> float:
    """The height of the mountain as a part of its peak at u = x / HALF in [-1, 1]; drawn by hand."""
    a = abs(u)
    if body == "Mars":                                      # a broad shield with a cliff at its foot
        return 0.0 if a > 0.95 else min(1.0, 0.22 + 0.78 * (1 - a**1.6) / 0.97)
    if body == "Earth":                                     # a shield volcano
        return max(0.0, 1 - a**1.25)
    if body == "Io":                                        # a block with a steep side
        v = u + 0.15
        return max(0.0, 1 - (abs(v) / 0.85) ** 3) if v < 0 else max(0.0, 1 - (v / 0.85) ** 1.2)
    if body == "Venus":                                     # a high block on a plateau
        return max(0.0, math.exp(-((u / 0.5) ** 4)) * 0.75 + 0.25 * max(0.0, 1 - a**2) - 0.0)
    return max(0.0, math.exp(-((u / 0.55) ** 2)) - math.exp(-((1 / 0.55) ** 2)))   # the Moon: a round massif


def profile(body: str, x0: float):
    n = 80
    us = [-1 + 2 * i / n for i in range(n + 1)]
    top = max(shape(body, u) for u in us)
    return [(x0 + u * HALF, Y0 + K * H[body] * shape(body, u) / top) for u in us]


ALT = ("Five mountains side by side on one base line, drawn in light brown against a vertical axis in kilometres "
       "from 0 to 20. From left to right they are on Venus, 6.4 km high, the Moon, 7.0 km, the Earth, 10.2 km, Io, "
       "17.5 km, and Mars, 21.9 km. The mountain of the Earth stands with its lower part in a light blue sea. Under "
       "each mountain is the name of its body and its gravity: 8.87, 1.61, 9.80, 1.80 and 3.72 metres per second "
       "squared.")


@figure("f1-11-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    top = Y0 + K * 22.0
    c.path([(X_AXIS, Y0), (X_AXIS, top + 0.12)], color="ink", width=style.AXIS, arrow="->", layer=0)
    for v in (0, 5, 10, 15, 20):
        p = (X_AXIS, Y0 + K * v)
        c.tick(p, (1, 0))
        c.label(p, f"{v}", pos="left", gap=2.6, tick=True)
        if v:
            c.path([(X_AXIS, p[1]), (5.25, p[1])], color="light", width=style.GRID, layer=0)
    c.text((X_AXIS + 0.08, top + 0.12), "height (km)", pos="right")
    c.path([(X_AXIS, Y0), (5.25, Y0)], color="ink", width=style.AXIS)
    for b, x0 in zip(BODIES, XS):
        pts = profile(b, x0)
        if b == "Earth":
            ys = Y0 + K * SEA
            c.polygon([(x0 - HALF, Y0), (x0 + HALF, Y0), (x0 + HALF, ys), (x0 - HALF, ys)], fill=tint("series1", 0.8),
                      color=None)
            c.text((x0 + HALF - 0.04, ys - 0.02), "sea", pos="below left", color="series1")
        c.polygon(pts, fill=tint("series2", 0.72), color="series2", width=0.8)
        peak = max(pts, key=lambda p: p[1])
        c.label(peak, rf"{H[b]:.1f}\ \mathrm{{km}}", pos="above", gap=3)
        c.text((x0, Y0 - 0.06), b, pos="below")
        c.label((x0, Y0 - 0.3), rf"g = {GRAV[b]:.2f}\ \mathrm{{m/s^{{2}}}}", pos="below")
