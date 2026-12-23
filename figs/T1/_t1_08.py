"""T1, Chapter 8: the numbers and the drawings that several figures of the chapter share.

The gas of the two paths is 0.10 mol of air with R = 8.314 J/(mol K), gamma = 1.40 and C_V = (5/2) n R = 2.0785 J/K,
from A (300 K, 2.5 L, 99.8 kPa) to B (450 K, 5.0 L, 74.8 kPa). Water has c = 4186 J/(kg K) and ice a latent heat of
334 kJ/kg, as in Chapter 4. A pressure in kPa times a volume in L is an energy in J.
"""

import math

from phb.figlib import style, tint

R, GAMMA = 8.314, 1.40
C_WATER, L_ICE, ZERO = 4186.0, 334e3, 273.15
SOFT, PALE, GREY = tint("accent", 0.6), tint("accent", 0.85), tint("muted", 0.75)

N = 0.10
CV = 2.5 * N * R
TA, VA, TB, VB = 300.0, 2.5, 450.0, 5.0
PA, PB = N * R * TA / VA, N * R * TB / VB
P1, P2 = N * R * TA / VB, N * R * TB / VA          # the corners of path 1 and of path 2
WARM = CV * (TB - TA)
Q1, Q2 = WARM + N * R * TA * math.log(2), WARM + N * R * TB * math.log(2)
S_WARM, S_ROOM = CV * math.log(TB / TA), N * R * math.log(VB / VA)
assert round(CV, 4) == 2.0785 and round(PA, 1) == 99.8 and round(PB, 1) == 74.8
assert round(P1, 1) == 49.9 and round(P2, 1) == 149.7
assert round(WARM, 1) == 311.8 and round(Q1, 1) == 484.7 and round(Q2, 1) == 571.1
assert round(S_WARM, 3) == 0.843 and round(S_ROOM, 3) == 0.576 and round(S_WARM + S_ROOM, 3) == 1.419


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def mid_arrow(c, f, p, q, color="accent", width=style.CURVE):
    """An arrowhead halfway from p to q, in the data units of the frame f, pointing to q."""
    a = (p[0] + 0.48 * (q[0] - p[0]), p[1] + 0.48 * (q[1] - p[1]))
    b = (p[0] + 0.52 * (q[0] - p[0]), p[1] + 0.52 * (q[1] - p[1]))
    c.path([f(*a), f(*b)], color=color, width=width, arrow="->")
