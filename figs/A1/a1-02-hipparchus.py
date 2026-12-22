"""A1, Chapter 2, fig:ems-hipparchus. The eclipse diagram of Hipparchus: the Sun, the Earth, the umbra of the Earth
and the Moon in it. The lines that touch the Sun and the Earth on the same side bound the umbra. Seen from the centre
of the Earth, s_sun is the angular radius of the Sun and s_u that of the umbra (radius r_u) at the distance of the
Moon; pi_M is the angle that the radius of the Earth covers seen from the Moon and pi_sun the same seen from the Sun.
Then pi_M + pi_sun = s_sun + s_u (eq:ems-hipparchus).

The drawing is not to scale: the Sun has 2.9 times the radius of the Earth and is 5 units away, the Moon 1.6 units.
The program checks that the relation holds for the drawn angles (to the small-angle error of the large angles of
the drawing), and the numbers of the text for the eclipse of 7 September 2025: 0.7266 + 0.2645 - 0.0024 = 0.9887
degrees, d_M = R_E/sin pi_M = 58.0 R_E = 369 600 km.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import figure, style, tint

RS, RE, DS, DM = 1.3, 0.45, 5.0, 1.6
S = np.array([0.0, 0.0])
E = np.array([DS, 0.0])
M = np.array([DS + DM, 0.0])
XA = DS * RS / (RS - RE)                       # the apex of the umbra, from the centre of the Sun
SIN_A = (RS - RE) / DS                         # the lines touch the two circles
COS_A = math.sqrt(1 - SIN_A ** 2)
TS = S + RS * np.array([SIN_A, COS_A])         # the upper points of contact on the Sun and on the Earth
TE = E + RE * np.array([SIN_A, COS_A])
APEX = np.array([XA, 0.0])
RU = (XA - M[0]) * SIN_A / COS_A               # the radius of the umbra at the Moon
U = np.array([M[0], RU])

s_sun = math.degrees(math.atan(RS / DS))
s_u = math.degrees(math.atan(RU / DM))
pi_m = math.degrees(math.atan(RE / DM))
pi_sun = math.degrees(math.atan(RE / DS))
assert abs((pi_m + pi_sun) - (s_sun + s_u)) < 0.5                  # degrees, for angles of 5 to 16 degrees
assert abs(RE / DM + RE / DS - RS / DS - RU / DM) < 0.03          # the radians of the derivation, nearly equal

# the eclipse of 7 September 2025 (Horizons and eq:ems-shadow-radii, in the text)
PI_M = 0.7266 + 0.2645 - 0.0024
assert round(PI_M, 4) == 0.9887
R_E = 6378.137
d = R_E / math.sin(math.radians(PI_M))
assert round(d / R_E, 1) == 58.0 and round(d, -2) == 369600

ALT = ("A diagram, not to scale, of the Sun at the left, the Earth in the middle and the Moon at the right on one "
       "axis. Two lines touch the Sun and the Earth on the same side, top and bottom, and meet behind the Earth; "
       "between them behind the Earth is the shaded umbra, and the Moon sits inside it, where the umbra has the "
       "radius r_u. Four angles are marked. At the centre of the Earth, s_sun is the angular radius of the Sun and "
       "s_u that of the umbra at the Moon. At the Moon, pi_M is the angle that the radius of the Earth covers; at "
       "the Sun, pi_sun is the same angle. The sum pi_M plus pi_sun equals s_sun plus s_u.")


def big_sun(c, p, r):
    """The Sun as a large disc: a light accent disc with an accent edge and short rays."""
    c.circle(p, r, color="accent", width=style.VECTOR, fill=tint("accent", 0.8))
    for i in range(16):
        a = 2 * math.pi * (i + 0.5) / 16
        u = np.array([math.cos(a), math.sin(a)])
        c.path([p + (r + 0.06) * u, p + (r + 0.2) * u], color="accent", width=style.VECTOR)


@figure("a1-02-hipparchus", size=(5.25, 2.5), alt=ALT)
def hipparchus(c):
    # the umbra, behind the Earth
    TEb = TE * np.array([1, -1])
    c.region([TE, APEX, TEb], color="muted", k=0.7)
    c.segment(S + (-RS - 0.3, 0), APEX + (0.5, 0), color="muted", width=style.CONSTR, dash="dashed")
    big_sun(c, S, RS)
    c.circle(E, RE, color="ink", width=style.VECTOR, fill="white")
    # the two lines that touch the Sun and the Earth on the same side
    for sgn in (1, -1):
        f = np.array([1, sgn])
        c.segment(TS * f, APEX, color="ink", width=style.VECTOR)
    # the Moon in the umbra, and the radius of the umbra at the Moon
    c.circle(M, 0.06, color="ink", width=style.CTRL, fill=tint("muted", 0.4))
    c.segment(M + (0, -0.75), M + (0, 0.75), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(M, U, color="ink", width=style.CTRL)
    c.label(U, "r_u", pos="above right", gap=2)
    # the four angles: the two seen from the Earth, s_sun (below the axis) and s_u (above), and the two
    # parallaxes, pi_sun at the Sun (above) and pi_M at the Moon (below), so that no two arcs share a place
    bot_sun = np.array([0.0, -RS])
    top_e = np.array([DS, RE])
    bot_e = np.array([DS, -RE])
    c.segment(E, bot_sun, color="ink", width=style.CTRL)
    c.segment(E, U, color="ink", width=style.CTRL)
    c.segment(M, bot_e, color="ink", width=style.CTRL)
    c.segment(S, top_e, color="ink", width=style.CTRL)
    c.angle(E, S, bot_sun, r=62)
    c.label(E + 2.0 * np.array([-math.cos(math.radians(s_sun / 2)), -math.sin(math.radians(s_sun / 2))]),
            r"s_\odot", pos="center", halo=True)
    c.angle(E, M, U, r=36)
    c.label(E + 1.15 * np.array([math.cos(math.radians(s_u / 2)), math.sin(math.radians(s_u / 2))]) + (0.06, 0),
            "s_u", pos="right", gap=1, halo=True)
    c.angle(M, E, bot_e, r=16)
    c.label(M + (-0.48, -0.17), r"\pi_M", pos="left", gap=1, halo=True)
    c.angle(S, E, top_e, r=78)
    c.label(S + 2.45 * np.array([math.cos(math.radians(pi_sun / 2)), math.sin(math.radians(pi_sun / 2))]),
            r"\pi_\odot", pos="right", gap=1, halo=True)
    c.point(E, r=1.4)
    c.point(M, r=1.0)
    c.text(S + (0, -RS - 0.2), "Sun", pos="below", gap=3)
    c.text(E + (0, -RE), "Earth", pos="below", gap=3)
    c.text(M + (0, -0.75), "Moon", pos="below", gap=2)
    c.text((XA + 0.15, -0.35), "umbra", pos="right", gap=0, color="mutedtext")
    k.not_to_scale(c, (DS + 1.3, 1.25))
