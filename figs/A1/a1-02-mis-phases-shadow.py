"""A1, Chapter 2, fig:ems-mis-phases-shadow. (a) A crescent Moon with the lit fraction 0.25 (phase angle 120 degrees):
the terminator is half an ellipse of half-width R cos psi = R/2, and the horns are the ends of a diameter. (b) The
Moon in the partial phase of an eclipse with the same part covered, 0.75 of the disc: the edge of the shadow is an arc
of a circle 2.7 times as wide as the Moon, and it meets the limb at two points that are not the ends of a diameter.
(c) Where the Moon is for each, seen from the north: the crescent at the elongation 60 degrees, near the line to the
Sun, and the eclipse on the far side of the Earth, in its shadow. Not to scale.

The umbra of the Earth at the Moon, @eq:ems-shadow-radii with the mean distances, has the radius 4600 km, 2.65 times
the radius of the Moon; the air of the Earth widens it by 1 to 2 percent, so 2.7. The distance of the centre of the
shadow from the centre of the Moon in (b) is found so that the overlap of the two discs is 0.75 of the disc.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style, tint

PSI = 120.0
assert abs(k.lit_fraction(PSI) - 0.25) < 1e-12
RU, _ = k.shadow_radii(k.D_MOON, k.AU, k.R_E)
assert round(RU, -2) == 4600 and round(RU / k.R_M, 2) == 2.65
assert round(1.01 * RU / k.R_M, 1) == 2.7 and round(1.02 * RU / k.R_M, 1) == 2.7
S = 2.7               # the radius of the shadow in radii of the Moon


def overlap(d: float, r: float = 1.0, R: float = S) -> float:
    """The area common to two discs of radii r and R whose centres are d apart (R - r < d < R + r)."""
    a = r * r * math.acos((d * d + r * r - R * R) / (2 * d * r))
    b = R * R * math.acos((d * d + R * R - r * r) / (2 * d * R))
    return a + b - 0.5 * math.sqrt((-d + r + R) * (d + r - R) * (d - r + R) * (d + r + R))


lo, hi = S - 1 + 1e-9, S + 1 - 1e-9          # bisection: the overlap falls as d grows
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if overlap(mid) > 0.75 * math.pi else (lo, mid)
DSH = (lo + hi) / 2
assert abs(overlap(DSH) / math.pi - 0.75) < 1e-9
XI = -(DSH * DSH + 1 - S * S) / (2 * DSH)   # the x of the two meeting points (the shadow centre at x = -DSH)
YI = math.sqrt(1 - XI * XI)
assert XI > 0.1                              # the chord between them misses the centre

ALT = ("Three panels. (a) A crescent Moon lit on the right, with a quarter of the disc lit. Its inner edge, the "
       "terminator, is half an ellipse, and the two horns are the two ends of a diameter, drawn dotted. (b) The Moon "
       "in the partial phase of an eclipse with the same three quarters covered by the shadow of the Earth. The edge "
       "of the shadow is part of a large circle, 2.7 times as wide as the Moon, flatter than the edge of the Moon. "
       "It meets the edge of the Moon at two points joined by a dotted line that passes to the right of the centre, "
       "so they are not the ends of a diameter. (c) A view from the north with sunlight from the right, not to "
       "scale: the crescent Moon is up and to the right of the Earth, near the line to the Sun, and the eclipsed "
       "Moon is on the far side of the Earth, in the shadow that points away from the Sun.")


@figure("a1-02-mis-phases-shadow", size=(WIDE, 2.1), panels=3, ratios=(1, 1, 1.45), share=False, alt=ALT)
def mis_phases_shadow(a, b, c):
    # (a) the crescent
    k.moon_face(a, (0.0, 0.0), 1.0, PSI, waxing=True)
    a.segment((0.0, -1.0), (0.0, 1.0), color="ink", width=style.CTRL, dash="dotted")
    a.points([(0.0, 1.0), (0.0, -1.0)], r=1.6)
    a.point((0.0, 0.0), r=1.1)
    a.label((0.0, -1.0), "k = 0.25", pos="below", gap=4)
    a.caption = "crescent"

    # (b) the eclipse: the Moon full, the shadow of radius S centred at (-DSH, 0)
    b.circle((0.0, 0.0), 1.0, color=None, fill="white")
    t1 = math.atan2(YI, XI)
    limb = [(math.cos(t), math.sin(t)) for t in np.linspace(t1, 2 * math.pi - t1, 120)]
    f = math.atan2(YI, XI + DSH)
    edge = [(-DSH + S * math.cos(t), S * math.sin(t)) for t in np.linspace(-f, f, 60)]
    b.path(limb + edge, color=None, closed=True, fill=tint("muted", 0.4))
    b.arc((-DSH, 0.0), S, -math.degrees(f) - 8, -math.degrees(f), color="muted", width=style.CONSTR, dash="dashed")
    b.arc((-DSH, 0.0), S, math.degrees(f), math.degrees(f) + 8, color="muted", width=style.CONSTR, dash="dashed")
    b.path(edge, color="ink", width=style.CTRL)
    b.circle((0.0, 0.0), 1.0, color="ink", width=style.VECTOR)
    b.segment((XI, YI), (XI, -YI), color="ink", width=style.CTRL, dash="dotted")
    b.points([(XI, YI), (XI, -YI)], r=1.6)
    b.point((0.0, 0.0), r=1.1)
    b.caption = "eclipse"

    # (c) seen from above
    ro, re, rm = 1.15, 0.2, 0.085
    c.path([(0.0, re), (-1.75, 0.55 * re), (-1.75, -0.55 * re), (0.0, -re)], color=None, closed=True,
           fill=tint("muted", 0.65), layer=1)
    c.circle((0.0, 0.0), ro, color="muted", width=style.CONSTR, dash="dotted")
    k.moon_face(c, (0.0, 0.0), re, 90.0, waxing=True)
    u = np.array([math.cos(math.radians(60)), math.sin(math.radians(60))])
    k.moon_face(c, ro * u, rm, 90.0, waxing=True)
    k.moon_face(c, (-ro, 0.0), rm, 180.0, waxing=True)
    for y in (0.75, 0.2, -0.35, -0.9):
        c.arrow((2.05, y), (1.55, y), color="accent", width=0.7)
    c.text((2.05, -0.9), "sunlight", pos="below left", gap=5, color="accent", halo=True)
    c.text(ro * u, "crescent", pos="above left", gap=5, halo=True)
    c.text((-ro, 0.0), "eclipse", pos="above", gap=9, halo=True)
    c.text((-1.2, -0.25), "shadow", pos="below", gap=3, color="mutedtext")
    c.text((0.0, -re), "Earth", pos="below", gap=3, halo=True)
    k.not_to_scale(c, (-1.75, -1.55), pos="right")
    c.caption = "from above"
