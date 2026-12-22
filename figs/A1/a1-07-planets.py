"""A1, Chapter 7, fig:str-planets. The Sun and the eight planets to one scale, by their equatorial radii (_a1_07.PLANETS;
the Sun 695 700 km, prsa2016). Only a cap of the edge of the Sun fits in the strip; the centres of the planets are
spaced to leave room for their names, so the distances are not to scale.

The program checks the numbers of the caption: the full disk of the Sun would be 7.3 times as tall as the strip, and
at this scale (the figure 5.3 in wide) the Earth would be about 27 m from the Sun.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_07 import AU, PLANETS, R_SUN

RS = R_SUN / 1e6                  # the drawing is in thousands of km
CAP = 70.0                        # how far the cap of the Sun reaches into the strip
HALF = 95.0                       # the half-height of the strip
CENTRES = {"Mercury": 110.0, "Venus": 165.0, "Earth": 225.0, "Mars": 280.0}
GAP = 12.0
EXTRA = {"Uranus": 24.0}         # more room before Uranus, so its name above stays clear of Saturn
ABOVE = ("Mercury", "Earth", "Uranus")


def centres() -> dict[str, float]:
    out = dict(CENTRES)
    x = 320.0
    for name, r in PLANETS[4:]:
        x += EXTRA.get(name, 0.0)
        out[name] = x + r / 1e3
        x += 2 * r / 1e3 + GAP
    return out


X = centres()
RIGHT = X["Neptune"] + 24.764
WIDTH = RIGHT + 10.0              # the width of the drawing, from x = -10
assert round(2 * RS / (2 * HALF), 1) == 7.3
assert 26 < AU / 1e6 / WIDTH * FULL * 0.0254 < 29

NAMES = {"Mercury": "Mercury", "Venus": "Venus", "Earth": "Earth", "Mars": "Mars", "Jupiter": "Jupiter",
         "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune"}

ALT = ("A strip with the edge of the Sun on the left, a huge curved cap, and the eight planets to the same scale in a "
       "row: Mercury, Venus, Earth and Mars are tiny dots, Jupiter and Saturn are disks about a tenth of the Sun's "
       "radius, and Uranus and Neptune are disks less than half as wide as Saturn. The Sun's full disk would be more "
       "than seven times as tall as the strip.")


@figure("a1-07-planets", size=(FULL, 1.75), aspect="equal", alt=ALT)
def planets(c):
    cx = CAP - RS
    ys = np.linspace(-HALF, HALF, 61)
    arc = [(cx + math.sqrt(RS * RS - y * y), y) for y in ys]
    c.path(arc + [(-10.0, HALF), (-10.0, -HALF)], color=None, closed=True, fill="accent!25")
    c.path(arc, color="accent", width=style.CURVE)
    c.text((29.0, 0.0), "Sun", pos="center")
    for name, r in PLANETS:
        rr = r / 1e3
        c.circle((X[name], 0.0), rr, color="ink", width=0.5, fill="muted!35")
        y = rr if name in ABOVE else -rr
        if name == "Neptune":     # the last name ends at the right edge of its disk, so it stays in the strip
            c.text((X[name] + rr, y), NAMES[name], pos="below left", gap=3.0)
        else:
            c.text((X[name], y), NAMES[name], pos="above" if name in ABOVE else "below", gap=3.0)
