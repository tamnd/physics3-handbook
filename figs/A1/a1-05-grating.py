"""A1, Chapter 5, fig:spc-grating. A grating, not to scale: clear strips d apart in an opaque screen, lit square on
by a plane wave from the left. In the direction theta the paths from two neighbouring strips differ by d sin(theta),
the short side of the small right triangle; where this step is one wavelength (m = 1 in eq:spc-grating) the waves
from all strips arrive in phase. The red rays (700 nm) leave at 24.8 degrees and the violet rays (400 nm) at 13.9
degrees, the first-order angles of a grating of 600 lines per millimetre (the spacing itself is drawn far larger).

The program checks the two angles.
"""

import math

import numpy as np
from phb.figlib import figure, style

import _a1_05 as s

D_NM = 1e6 / 600
TH_R, TH_V = math.asin(700 / D_NM), math.asin(400 / D_NM)
assert (round(math.degrees(TH_R), 1), round(math.degrees(TH_V), 1)) == (24.8, 13.9)

D = 0.55                                    # the spacing in the drawing
SLITS = [k * D for k in (-2, -1, 0, 1, 2)]
GAP = 0.06                                  # half the width of a clear strip
RAY = 2.6

ALT = ("A sketch of a grating: a vertical screen with five narrow clear strips, the distance d apart. Parallel "
       "arrows of a plane wave come from the left. From each strip a red ray leaves up and to the right at the "
       "angle theta from the normal, and a violet ray at a smaller angle. Between two neighbouring strips a small "
       "right triangle shows the extra path d sine theta of the lower red ray.")


@figure("a1-05-grating", size=(4.25, 2.6), alt=ALT)
def grating(c):
    top, bot = SLITS[-1] + D / 2, SLITS[0] - D / 2
    # the opaque parts of the screen
    edges = [bot] + [y for k in SLITS for y in (k - GAP, k + GAP)] + [top]
    for a, b in zip(edges[0::2], edges[1::2]):
        c.polygon([(-0.05, a), (0.05, a), (0.05, b), (-0.05, b)], fill="ink", color=None)
    c.text((0.0, top), "grating", pos="above", gap=3)
    # the plane wave
    for y in SLITS:
        c.path([(-1.5, y), (-0.12, y)], color="ink", width=style.CONSTR, arrow="->")
    for x in (-1.25, -0.85, -0.45):
        c.path([(x, bot + 0.1), (x, top - 0.1)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((-0.85, bot + 0.1), "plane wave", pos="below", gap=3)
    # the rays
    ur = np.array([math.cos(TH_R), math.sin(TH_R)])
    uv = np.array([math.cos(TH_V), math.sin(TH_V)])
    for y in SLITS:
        o = np.array([0.06, y])
        c.path([o, o + 0.92 * RAY * uv], color=s.spectrum_colour(410), width=0.6)
        c.path([o, o + RAY * ur], color=s.spectrum_colour(690), width=0.8)
    end = np.array([0.06, SLITS[-1]])
    c.text(end + RAY * ur, "red", pos="right", gap=3)
    c.text(np.array([0.06, SLITS[0]]) + 0.92 * RAY * uv, "violet", pos="right", gap=3)
    # the normal, the angle and the path step between the strips at 0 and d
    o = np.array([0.06, 0.0])
    c.path([o, o + (2.4, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.angle(o, o + (1, 0), o + ur, label=r"\theta", r=46)
    q = np.array([0.06, D])
    foot = o + D * math.sin(TH_R) * ur
    c.path([q, foot], color="ink", width=style.CONSTR)
    c.right_angle(foot, q, o, s=5)
    c.path([o, foot], color="accent", width=1.4)
    c.label(0.5 * (o + foot), r"d\sin\theta", pos="below right", gap=2, size="footnotesize")
    c.brace((-0.18, 0.0), (-0.18, D), "d")
