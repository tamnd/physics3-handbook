"""F1, Chapter 4, fig:dan-opening. Four pendulums hang from one bar: two of 0.25 m and two of 1.00 m, each length
with a bob of 50 g and a bob of 200 g, drawn at a small angle. Under each pair is its period for small swings,
2 pi sqrt(L/g), which does not depend on the bob. The lengths in the drawing are to scale with each other.
"""

import math

from phb.figlib import FULL, figure, style, tint

from _f1_04 import period

SCALE = 1.9                       # inches per metre
TOP = 2.35
ANGLE = math.radians(11)
PENDULUMS = [(0.45, 0.25, 50), (1.45, 0.25, 200), (2.95, 1.00, 50), (4.15, 1.00, 200)]
T_SHORT, T_LONG = period(0.25), period(1.00)
assert f"{T_SHORT:.2f}" == "1.00" and f"{T_LONG:.2f}" == "2.01"

ALT = ("A horizontal bar at the top with four pendulums hanging from it, each swung a little to the right, with a "
       "dashed vertical line under each pivot. The first two have short threads marked 0.25 m; the first has a small "
       "bob marked 50 g and the second a larger bob marked 200 g. Under the pair is written T = 1.00 s. The last two "
       "have threads four times as long, marked 1.00 m, again with a small bob of 50 g and a larger bob of 200 g. "
       "Under this pair is written T = 2.01 s.")


@figure("f1-04-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    c.path([(0.1, TOP), (4.75, TOP)], color="ink", width=2.0)
    for x, L, grams in PENDULUMS:
        ln = L * SCALE
        bob = (x + ln * math.sin(ANGLE), TOP - ln * math.cos(ANGLE))
        r = 0.06 if grams == 50 else 0.095
        c.path([(x, TOP), (x, TOP - ln - 0.15)], color="muted", width=style.CTRL, dash="dashed")
        c.path([(x, TOP), bob], color="ink", width=0.7)
        c.circle(bob, r, color="accent", width=0.7, fill=tint("accent", 0.55 if grams == 200 else 0.8))
        c.text((bob[0] + r + 0.04, bob[1]), f"{grams} g", pos="right", gap=2)
        mid = (x + 0.5 * ln * math.sin(ANGLE), TOP - 0.5 * ln * math.cos(ANGLE))
        c.text((mid[0] + 0.05, mid[1]), f"{L:.2f} m", pos="right", gap=2)
    c.label((0.95, TOP - 0.25 * SCALE - 0.45), r"T = 1.00\ \mathrm{s}", pos="center")
    c.label((3.55, TOP - 1.00 * SCALE - 0.4), r"T = 2.01\ \mathrm{s}", pos="center")
