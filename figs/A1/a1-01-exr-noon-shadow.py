"""A1, Chapter 1, fig:sky-exr-noon-shadow. A stick 1.00 m tall on level ground in Hanoi with its noon shadow on the
two solstices of 2027, seen from the east (south on the left, north on the right), to scale, in two panels with the
same scale.

The altitudes of the noon Sun are those of the exercise and of summary.json: 87.59 degrees in the north on 21 June
and 45.54 degrees in the south on 22 December. The shadow is 1.00 m / tan h long and points away from the Sun:
0.042 m to the south in June, 0.98 m to the north in December. The figure draws them to scale but gives no length,
since the exercise asks for them.
"""

import json
import math
import os

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure, style

NOON = json.load(open(os.path.join(k.OUT, "summary.json")))["noon_alt"]
H_JUN, H_DEC = NOON["Hanoi Jun"], NOON["Hanoi Dec"]
assert round(H_JUN, 2) == 87.59 and round(H_DEC, 2) == 45.54
STICK = 1.00
S_JUN, S_DEC = STICK / math.tan(math.radians(H_JUN)), STICK / math.tan(math.radians(H_DEC))
assert round(S_JUN, 3) == 0.042 and round(S_DEC, 2) == 0.98
RAY = 1.55         # the length of the ray drawn from the top of the stick toward the Sun, m

ALT = ("Two panels drawn to the same scale, seen from the east, with south on the left and north on the right. In "
       "each a stick 1.00 metre tall stands on level ground in Hanoi, and a ray of sunlight comes down past the top "
       "of the stick to the end of its shadow. On 21 June the Sun is at 87.59 degrees on the north side and the "
       "shadow is a short stub on the south side of the foot of the stick. On 22 December the Sun is at 45.54 "
       "degrees on the south side and the shadow reaches about as far to the north as the stick is tall.")


def panel(c, h, side, shadow, label, caption, x0, x1):
    """The stick at x = 0, the Sun at altitude h on the side side (+1 north, on the right; -1 south, on the left)."""
    u = np.array([side * math.cos(math.radians(h)), math.sin(math.radians(h))])      # toward the Sun
    top = np.array([0.0, STICK])
    tip = top - STICK / u[1] * u                                                       # where the ray meets the ground
    assert abs(tip[1]) < 1e-12 and abs(abs(tip[0]) - shadow) < 1e-12 and tip[0] * side < 0
    k.horizon(c, x0, x1, gap=0.1, depth=0.07)
    c.text((x0, 0.0), "S", pos="left", color="mutedtext", gap=2)
    c.text((x1, 0.0), "N", pos="right", color="mutedtext", gap=2)
    c.path([(0.0, 0.0), tip], color="ink", width=3.2)
    c.segment((0.0, 0.0), top, color="ink", width=1.6)
    c.arrow(top + RAY * u, tip, color="accent", width=0.7)
    k.sun(c, top + (RAY + 0.13) * u, r=0.07, ray=0.05)
    c.text((0.0, 0.5 * STICK), "stick", pos="left", gap=4)
    c.text(tip, "shadow", pos="below", gap=5)
    g = tip + (0.4 * side, 0.0)
    c.angle(tip, g if side > 0 else tip + u, tip + u if side > 0 else g, label, r=22 if side > 0 else 16)
    c.caption = caption


@figure("a1-01-exr-noon-shadow", size=(WIDE, 2.5), panels=2, ratios=(0.75, 1.45), alt=ALT)
def exr_noon_shadow(a, b):
    panel(a, H_JUN, +1, S_JUN, r"87.59^\circ", "21 June", -0.45, 0.45)
    panel(b, H_DEC, -1, S_DEC, r"45.54^\circ", "22 December", -0.35, 1.25)
