"""E3, Chapter 5, fig:pol-sky. The polarization of the blue sky.
(a) The geometry, in an orthographic View of _e3_05 (a rotation, so the frame stays right handed): the plane of
scattering is drawn as a tinted sheet in perspective; it holds the Sun, the patch of air and the eye. The sunray comes
from the Sun along +x to the air, and the scattered ray leaves the air toward the eye at the scattering angle gamma
to the direction of the sunlight (drawn at 90 degrees, where sec:pol-nature starts). Unpolarized sunlight swings
both across the plane (z) and in it across the ray (y); the scattered light keeps only the swing along z, at a right
angle to the plane through Sun, air and eye (asserted: z is normal to the plane, and to the scattered ray).
(b) The degree of polarization of light scattered once, P(gamma) = sin^2 gamma / (1 + cos^2 gamma) (eq:pol-sky, sky_P
of _e3_05b), from 0 to 180 degrees, ticks every 30 degrees; P(60) = 0.60 and P(90) = 1 (asserted). The point is the
largest value that Pust and Shaw measured in a clear sky, P = 0.66 at 450 nm and gamma = 90 degrees [pust2008].
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05 import View, W
from _e3_05b import PUST, sky_P
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(sky_P(60), 2) == 0.60 and abs(sky_P(90) - 1) < 1e-12 and PUST < sky_P(90)

GAMMA = 90.0                                        # the drawn scattering angle
SUN, AIR = np.array([-3.4, 0.0, 0.0]), np.array([0.0, 0.0, 0.0])
D = np.array([math.cos(math.radians(GAMMA)), -math.sin(math.radians(GAMMA)), 0.0])   # the scattered ray
EYE = AIR + 2.75 * D
Z = np.array([0.0, 0.0, 1.0])
_n = np.cross(AIR - SUN, EYE - AIR)
assert np.allclose(np.cross(_n / np.linalg.norm(_n), Z), 0) and abs(Z @ D) < 1e-12
assert abs(math.degrees(math.acos(D @ (AIR - SUN) / np.linalg.norm(AIR - SUN))) - GAMMA) < 1e-9
VIEW = View((-0.35, -1.0, 0.7), (0, 0, 1))

ALT = ("Two panels. (a) A tinted sheet seen at a slant is the plane of scattering. On it, sunlight goes from the "
       "Sun on the left to a patch of air, and a scattered ray goes from the air toward an eye in front, at the "
       "angle gamma to the direction of the sunlight. On the sunray, double arrows show the swing of the field "
       "both across the sheet and in it. On the scattered ray, double arrows stand at a right angle to the sheet: "
       "the scattered light swings only across the plane through the Sun, the air and the eye. (b) A graph of the "
       "degree of polarization P against gamma from 0 to 180 degrees. The curve for light scattered once is 0 at "
       "0 and 180 degrees and rises to 1 at 90 degrees. A point at 90 degrees and P = 0.66 marks the largest value "
       "that Pust and Shaw measured.")


def _eye(c, p, d, s=0.24):
    """A small eye at p (page), looking along the page direction d (toward the air)."""
    d = np.asarray(d, float) / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    ts = np.linspace(-1, 1, 25)
    upper = [p + s * (t * d + 0.55 * (1 - t * t) * n) for t in ts]
    lower = [p + s * (t * d - 0.55 * (1 - t * t) * n) for t in ts[::-1]]
    c.path(upper + lower, color="ink", width=style.VECTOR, closed=True, fill="white")
    c.circle(p + 0.25 * s * d, 0.33 * s, color="ink", width=style.CTRL, fill="ink!70")


@figure("e3-05-sky", size=(W(1.0), 2.35), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def sky(a, b):
    P = VIEW.P
    # the plane of scattering
    corners = [(-4.4, -3.4, 0), (1.7, -3.4, 0), (1.7, 0.9, 0), (-4.4, 0.9, 0)]
    a.path(P(np.array(corners, float)), color="muted", width=style.CTRL, closed=True, fill="muted!10")
    a.text(P(np.array([-4.2, -3.25, 0.0])), "plane of scattering", pos="above right", gap=2.0)
    # the sunray, its line on past the air (dashed), and the scattered ray
    a.arrow(P(SUN + (0.45, 0, 0)), P(AIR - (0.15, 0, 0)), color="ink", width=style.VECTOR)
    a.segment(P(AIR), P(AIR + (1.4, 0, 0)), color="muted", width=style.CTRL, dash="dashed")
    a.arrow(P(AIR + 0.15 * D), P(EYE - 0.3 * D), color="ink", width=style.VECTOR)
    # the angle gamma, in the plane, from the direction of the sunlight to the scattered ray
    ts = np.radians(np.linspace(0, -GAMMA, 40))
    arc = P(np.stack([0.75 * np.cos(ts), 0.75 * np.sin(ts), 0 * ts], axis=1))
    a.path(arc, color="ink", width=style.CTRL)
    mid = P(np.array([0.75 * math.cos(math.radians(-GAMMA / 2)), 0.75 * math.sin(math.radians(-GAMMA / 2)), 0]))
    out = mid - P(AIR)
    a.label(mid, r"\gamma", pos=math.degrees(math.atan2(out[1], out[0])), gap=2.0)
    # the Sun
    s2 = P(SUN)
    a.circle(s2, 0.22, color="ink", width=style.VECTOR, fill="white")
    for k in range(8):
        u = np.array([math.cos(k * math.pi / 4), math.sin(k * math.pi / 4)])
        a.segment(s2 + 0.3 * u, s2 + 0.42 * u, color="ink", width=style.CTRL)
    a.text(s2 + (0, 0.42), "Sun", pos="above", gap=2.0)
    # the air: a small patch of molecules
    a2 = P(AIR)
    for q in ((0, 0), (0.09, 0.07), (-0.08, 0.06), (0.06, -0.08), (-0.07, -0.06), (0.0, 0.12)):
        a.point(a2 + np.array(q), r=1.1, color="ink")
    a.text(a2 + (0, 0.14), "air", pos="above", gap=2.0)
    # the eye, looking back up the scattered ray
    e2 = P(EYE)
    _eye(a, e2, P(AIR) - e2)
    a.text(e2 + (0.3, -0.04), "eye", pos="right", gap=2.0)
    # the swing of E: both ways on the sunray, across the plane only on the scattered ray
    m = SUN + (1.7, 0, 0)
    a.arrow(P(m - 0.36 * Z), P(m + 0.36 * Z), color="accent", width=style.VECTOR, both=True)
    a.arrow(P(m - (0, 0.55, 0)), P(m + (0, 0.55, 0)), color="accent", width=style.VECTOR, both=True)
    for t in (0.95, 1.85):
        q = AIR + t * D
        a.arrow(P(q - 0.36 * Z), P(q + 0.36 * Z), color="accent", width=style.VECTOR, both=True)
    # a right angle between E and the scattered ray, in the plane that holds them both
    q = AIR + 1.85 * D
    sq = 0.16
    a.path(P(np.array([q + sq * Z, q + sq * Z - sq * D, q - sq * D])), color="ink", width=style.CTRL)
    a.label(P(q + 0.36 * Z), r"\mathbf{E}", pos="right", gap=2.5)
    a.caption = "the geometry"

    # (b) P against gamma
    f = ph.Frame(b, (0, 180), (0, 1), box=(0, 0, 3.0, 2.2))
    f.axes(r"\gamma", "P", xticks=range(0, 181, 30), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1),
           xticklabels=[f"{t}^\\circ" for t in range(0, 181, 30)], over=0.22)
    f.curve(sky_P, 0, 180)
    leader(b, f(132, sky_P(132)), f(150, 0.86), "scattered once", pos="above")
    b.point(f(90, PUST), r=2.4, color="ink")
    leader(b, f(90, PUST), f(95, 0.33), "Pust and Shaw", pos="below")
    b.caption = r"$P$ against $\gamma$"
