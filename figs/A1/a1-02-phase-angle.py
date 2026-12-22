"""A1, Chapter 2, fig:ems-phase-angle. (a) The phase angle psi at the Moon, between the directions to the Sun and to
the Earth, and the elongation E at the Earth, between the Sun and the Moon, seen from the north, not to scale. (b)
The Moon seen from the Earth at the phase angle 60 degrees: the terminator is half an ellipse with the half-width
R cos psi, and the lit fraction (1 + cos psi)/2 is 0.75.

The angle at the Sun is asin(D_MOON/AU) = 0.147 degrees at most for the mean distances (_a1_02); from the Horizons
distances and elongations of 2026 and 2027 (run "year") it reaches 0.157 degrees, less than the 0.16 of the caption.
So the two lines to the Sun are drawn parallel up to a break, and psi = 180 - E. Panel (a) draws the Moon at E = 120 degrees, the
Moon of panel (b).
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

PSI = 60.0
E = 180.0 - PSI
SUN_ANGLE = math.degrees(math.asin(k.D_MOON / k.AU))
assert SUN_ANGLE < 0.15


def sun_angle(r: dict) -> float:
    """The angle at the Sun between the Earth and the Moon, degrees, from a row of Horizons (distances in au)."""
    dm, ds, e = r["moon_dist"], r["sun_dist"], math.radians(r["moon_elong"])
    s = math.sqrt(ds * ds + dm * dm - 2 * ds * dm * math.cos(e))
    return math.degrees(math.asin(dm * math.sin(e) / s))


SUN_MAX = max(sun_angle(r) for r in k.horizons("year"))
assert 0.15 < SUN_MAX < 0.16 and round(SUN_MAX, 3) == 0.157
assert abs(k.lit_fraction(PSI) - 0.75) < 1e-12

D = 1.45            # the Earth-Moon distance in the drawing
R_BODY = 0.11
XB = 2.25           # the break in the lines to the Sun
SUN = np.array([3.05, 0.5 * D * math.sin(math.radians(E))])

ALT = ("Two panels. (a) A view from the north, not to scale: the Earth at the lower left, the Moon above it and to "
       "the left, and the Sun far to the right, with the lines from the Earth and from the Moon to the Sun nearly "
       "parallel and broken to show that the Sun is far. The elongation E is the angle at the Earth between the "
       "Sun and the Moon, here 120 degrees, and the phase angle psi is the angle at the Moon between the Sun and the "
       "Earth, here 60 degrees. The angle at the Sun is less than 0.16 degrees, so psi is about 180 degrees minus "
       "E. (b) The Moon as it looks from the Earth at the phase angle 60 degrees: lit on the right, with the "
       "terminator half an ellipse whose half-width, R cos psi, is half the radius R. Three quarters of the disc, "
       "0.75, are lit.")


def broken(c, p):
    """The line from p to the Sun, horizontal up to the break, then a short piece into the Sun."""
    q = np.array([XB, p[1]])
    c.segment(p, q, color="ink", width=style.VECTOR)
    for dx in (0.0, 0.07):
        c.segment(q + (0.06 + dx - 0.04, -0.07), q + (0.06 + dx + 0.04, 0.07), color="ink", width=style.VECTOR)
    s = q + (0.2, 0.0)
    v = SUN - s
    c.segment(s, SUN - 0.2 * v / np.linalg.norm(v), color="ink", width=style.VECTOR)


@figure("a1-02-phase-angle", size=(WIDE, 2.15), panels=2, ratios=(1.75, 1), share=False, alt=ALT)
def phase_angle(a, b):
    earth = np.array([0.0, 0.0])
    moon = D * np.array([math.cos(math.radians(E)), math.sin(math.radians(E))])
    a.segment(earth, moon, color="ink", width=style.VECTOR)
    broken(a, earth)
    broken(a, moon)
    k.moon_face(a, earth, R_BODY, 90.0, waxing=True)
    k.moon_face(a, moon, 0.75 * R_BODY, 90.0, waxing=True)
    k.sun(a, SUN, r=0.13, ray=0.08)
    a.angle(earth, (1.0, 0.0), moon, "E", r=13)
    a.angle(moon, earth, moon + (1.0, 0.0), r"\psi", r=14)
    a.text(earth, "Earth", pos="below", gap=6)
    a.text(moon, "Moon", pos="above right", gap=4)
    a.text(SUN, "Sun", pos="below", gap=12, halo=True)
    k.not_to_scale(a, (0.55, -0.42), pos="right")

    R = 1.0
    k.moon_face(b, (0.0, 0.0), R, PSI, waxing=True)
    b.segment((0.0, -R), (0.0, R), color="muted", width=style.CONSTR, dash="dotted")
    hw = R * math.cos(math.radians(PSI))
    b.segment((0.0, 0.0), (-hw, 0.0), color="ink", width=style.CTRL)
    b.point((0.0, 0.0), r=1.3)
    b.label((-hw / 2, 0.0), r"R\cos\psi", pos="above", gap=2.5, halo=True)
    b.segment((0.0, 0.0), (R * math.cos(math.radians(-50)), R * math.sin(math.radians(-50))), color="ink",
              width=style.CTRL)
    b.label((0.5 * R * math.cos(math.radians(-50)), 0.5 * R * math.sin(math.radians(-50))), "R", pos="above right",
            gap=2, halo=True)
    t = math.radians(35)
    tp = (-hw * math.cos(t), R * math.sin(t))
    b.segment(tp, (-0.75, 1.12), color="muted", width=style.CONSTR)
    b.text((-0.75, 1.12), "terminator", pos="above", gap=2)
    b.label((0.0, -R), r"k = 0.75", pos="below", gap=5)
