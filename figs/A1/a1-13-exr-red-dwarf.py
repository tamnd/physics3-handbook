"""A1, Chapter 13, fig:exo-exr-red-dwarf (exr:exo-red-dwarf). A planet of the size of the Earth in front of the Sun
and in front of TRAPPIST-1, drawn to the same scale.

The radii in units of the Sun's: the Earth 6.371e6 m / 6.957e8 m = 0.00916, TRAPPIST-1 0.119 (the exercise; agol2021
gives 0.1192). At this scale the Earth is a dot about a point across, and it covers 1/0.119^2 = 70 times more of the
small star than of the Sun.
"""

from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

KE = s.R_EARTH / s.R_SUN
RT = 0.119
assert abs(KE - 0.00916) < 5e-6 and abs(1 / RT ** 2 - 70.6) < 0.05

ALT = ("Two stars drawn to the same scale. Left: a large disk, the Sun, with a tiny black dot near its middle, a "
       "planet of the size of the Earth. Right: a small disk, the red dwarf TRAPPIST-1, about one eighth as wide as "
       "the Sun, with a dot of the same size in front of it, now a visible share of the disk.")


@figure("a1-13-exr-red-dwarf", size=(WIDE, 2.1), alt=ALT)
def exr_red_dwarf(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("accent", 0.18))
    c.circle((0.1, -0.2), KE, color="ink", width=0.2, fill="ink")
    c.path([(0.12, -0.22), (0.55, -0.6)], color="ink", width=style.CONSTR)
    c.text((0.55, -0.6), "Earth", pos="below right", size="footnotesize")
    c.text((0, 1.0), "Sun", pos="above")
    cx = 3.3
    c.circle((cx, 0), RT, color="ink", width=style.VECTOR, fill=tint("accent", 0.18))
    c.circle((cx + 0.01, -0.02), KE, color="ink", width=0.2, fill="ink")
    c.path([(cx + 0.02, -0.04), (cx + 0.45, -0.6)], color="ink", width=style.CONSTR)
    c.text((cx + 0.45, -0.6), "Earth", pos="below right", size="footnotesize")
    c.text((cx, RT), "TRAPPIST-1", pos="above")
