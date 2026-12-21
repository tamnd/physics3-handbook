"""A1, Chapter 1, fig:sky-beam. One beam of sunlight 1 m wide at the noon of the two solstices in Hanoi, to scale, seen
from the east (south on the left, north on the right).

The noon altitudes are those of ex:sky-noon-sun from skychart (summary.json): 87.59 degrees in the north on 21 June
and 45.54 degrees in the south on 22 December. A beam of width w falls on the ground over w / sin h: 1.00 m in June
and 1.40 m in December, so each square metre of ground gets sin h of the power of a square metre of the beam.
"""

import json
import math
import os

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

NOON = json.load(open(os.path.join(k.OUT, "summary.json")))["noon_alt"]
H_JUN, H_DEC = NOON["Hanoi Jun"], NOON["Hanoi Dec"]
assert round(H_JUN, 2) == 87.59 and round(H_DEC, 2) == 45.54
L_JUN, L_DEC = 1 / math.sin(math.radians(H_JUN)), 1 / math.sin(math.radians(H_DEC))
assert round(L_JUN, 2) == 1.00 and round(L_DEC, 2) == 1.40
LB = 1.35          # the length of the beam drawn above the ground, m

ALT = ("Two panels drawn to scale, seen from the east, with south on the left and north on the right. Each shows a "
       "beam of sunlight 1 metre wide falling on level ground at noon in Hanoi. In June the Sun is at 87.6 degrees, "
       "a little north of the zenith, and the beam falls almost straight down and covers 1.00 metre of ground. In "
       "December the Sun is at 45.5 degrees in the south, and the same beam falls at a slant and covers 1.40 metres.")


def panel(c, h, side, L, cover, angle_label, caption):
    """The beam of the Sun at altitude h on the side side (+1 north, on the right; -1 south, on the left)."""
    u = np.array([side * math.cos(math.radians(h)), math.sin(math.radians(h))])     # toward the Sun
    n = np.array([u[1], -u[0]])                                                       # across the beam
    p0, p1 = np.array([0.0, 0.0]), np.array([L, 0.0])
    q0, q1 = p0 + LB * u, p1 + LB * u
    if np.dot(n, p1 - p0) < 0:
        n = -n
    x0, x1 = min(0.0, q0[0], q1[0]) - 0.25, max(L, q0[0], q1[0]) + 0.25
    k.horizon(c, x0, x1, gap=0.1, depth=0.09)
    c.text((x0, 0.0), "S", pos="left", color="mutedtext", gap=2)
    c.text((x1, 0.0), "N", pos="right", color="mutedtext", gap=2)
    c.path([p0, p1, q1, q0], color=None, closed=True, fill=tint("accent", 0.8))
    c.segment(p0, q0, color="accent", width=0.8)
    c.segment(p1, q1, color="accent", width=0.8)
    for t in (0.25, 0.5, 0.75):
        a = p0 + t * (p1 - p0)
        c.arrow(a + 0.95 * LB * u, a + 0.06 * u, color="accent", width=0.6)
    # the width of the beam, 1 m across it, near its top
    a = q0 - 0.12 * u if n[1] <= 0 else q1 - 0.12 * u            # start on the edge from which n goes down
    b = a + n if n[1] <= 0 else a - n
    c.arrow(a, b, color="ink", width=0.5, both=True)
    c.label((a + b) / 2 + 0.03 * u, r"1\ \mathrm{m}", pos=math.degrees(math.atan2(u[1], u[0])), gap=2, halo=True)
    # the ground it covers
    ph.dimension(c, p0 + (0, -0.16), p1 + (0, -0.16), None, ext=False)
    c.label((L / 2, -0.16), cover, pos="below", gap=2)
    # the altitude of the Sun at the end of the beam on the far side from the Sun
    v = p1 if side > 0 else p0
    g = v + (0.5 * side, 0)
    c.angle(v, g if side > 0 else v + u, v + u if side > 0 else g, angle_label, r=16)
    c.caption = caption


@figure("a1-01-beam", size=(WIDE, 2.4), panels=2, ratios=(1, 1.9), alt=ALT)
def beam(a, b):
    panel(a, H_JUN, +1, L_JUN, r"1.00\ \mathrm{m}", r"87.6^\circ", "21 June")
    panel(b, H_DEC, -1, L_DEC, r"1.40\ \mathrm{m}", r"45.5^\circ", "22 December")
