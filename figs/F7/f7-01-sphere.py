"""F7, Chapter 1, fig:rdp-sphere, Section 2 (ecliptic longitude). The ecliptic longitude and latitude of a star on
the celestial sphere, drawn in an orthographic view from a little above the ecliptic. The ecliptic is the circle of
latitude 0; the celestial equator is tilted to it by 23.4 degrees about the line to the spring equinox. The star is
at longitude 55 degrees and latitude 45 degrees (a sketch, not a real star). A great circle from the pole P of the
ecliptic through the star meets the ecliptic at the foot F; lambda is the arc from the equinox to F, beta the arc
from F to the star. Arcs on the far side of the sphere are dashed."""

import math

import numpy as np

from phb.figlib import figure

EPS = math.radians(23.44)
LAM, BET = math.radians(55), math.radians(45)
AZ, EL = math.radians(-117), math.radians(18)   # the view: turned about the pole, then tipped toward the eye

ALT = ("A sphere drawn as a circle with two tilted ellipses across it, the celestial equator and the ecliptic, which "
       "cross at a point marked spring equinox. A point on the sphere above the ecliptic is marked star. A great "
       "circle from the pole of the ecliptic at the top passes through the star and meets the ecliptic. An arc along "
       "the ecliptic from the equinox to that meeting point is marked lambda, and an arc from the meeting point up "
       "to the star is marked beta.")


def ecl(lam, bet):
    """The unit vector of ecliptic longitude lam and latitude bet (radians)."""
    return np.array([math.cos(bet) * math.cos(lam), math.cos(bet) * math.sin(lam), math.sin(bet)])


def equ(alpha):
    """A point of the celestial equator at right ascension alpha, in the ecliptic frame. The equator is tilted by EPS
    about the x axis (the line to the spring equinox); for alpha from 0 to 180 degrees it lies south of the ecliptic,
    since the Sun crosses the equator going north at the spring equinox."""
    return np.array([math.cos(alpha), math.sin(alpha) * math.cos(EPS), -math.sin(alpha) * math.sin(EPS)])


assert abs(math.degrees(math.asin(equ(math.pi / 2)[2])) + 23.44) < 1e-9   # the equator at RA 90 deg: beta = -23.44 deg


def view(v):
    """Turn by AZ about z, tip by EL about the screen x axis; returns (screen x, screen y, depth toward the eye)."""
    x, y, z = v
    x, y = x * math.cos(AZ) - y * math.sin(AZ), x * math.sin(AZ) + y * math.cos(AZ)
    # the eye looks along -y' from y' = -inf: the screen is (x, z), the depth is -y
    y, z = y * math.cos(EL) - z * math.sin(EL), y * math.sin(EL) + z * math.cos(EL)
    return np.array([x, z, -y])


def draw(c, vs, color="ink", width=0.8):
    """A curve on the sphere, solid where it faces the eye and dashed behind."""
    p = np.array([view(v) for v in vs])
    front = p[:, 2] >= 0
    start = 0
    for i in range(1, len(p) + 1):
        if i == len(p) or front[i] != front[start]:
            seg = p[start:min(i + 1, len(p)), :2]
            c.path(seg, color=color, width=width, dash="solid" if front[start] else "dashed")
            start = i


def onscreen(v):
    return tuple(view(v)[:2])


@figure("f7-01-sphere", size=(3.4, 3.0), aspect="equal", alt=ALT)
def sphere(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    t = np.linspace(0, 2 * math.pi, 241)
    draw(c, [ecl(a, 0) for a in t], color="ink", width=1.0)
    draw(c, [equ(a) for a in t], color="muted", width=0.6)
    pole, star, foot, eq = ecl(0, math.pi / 2), ecl(LAM, BET), ecl(LAM, 0), ecl(0, 0)
    assert view(pole)[2] > 0 and view(star)[2] > 0 and view(foot)[2] > 0 and view(eq)[2] > 0
    draw(c, [ecl(LAM, b) for b in np.linspace(0, math.pi / 2, 60)], color="muted", width=0.5)
    draw(c, [ecl(a, 0) for a in np.linspace(0, LAM, 60)], color="accent", width=1.6)
    draw(c, [ecl(LAM, b) for b in np.linspace(0, BET, 40)], color="accent", width=1.6)
    c.point(onscreen(pole), color="ink", r=1.8, label="P", pos="above")
    c.point(onscreen(eq), color="ink", r=1.8)
    lab = (onscreen(eq)[0] + 0.40, onscreen(eq)[1] - 0.36)   # below the ecliptic and the equator, with a leader
    c.segment(onscreen(eq), (lab[0], lab[1] + 0.05), color="ink", width=0.4)
    c.text(lab, "spring equinox", pos="below", gap=1)
    c.point(onscreen(star), color="accent", r=2.4)
    c.text(onscreen(star), "star", pos="right", gap=3, color="accent")
    c.point(onscreen(foot), color="ink", r=1.4)
    c.label(onscreen(ecl(LAM / 2, 0)), r"\lambda", pos="below", color="accent", gap=3)
    c.label(onscreen(ecl(LAM, BET / 2)), r"\beta", pos="right", color="accent", gap=3)
    east = max((ecl(a, 0) for a in t), key=lambda v: view(v)[0])
    c.text(onscreen(east), "ecliptic", pos="right", gap=3)   # outside the sphere
    # the equator leaves the front of the sphere where its depth changes sign on the right of the screen
    limb = [equ(a) for a, b in zip(t[:-1], t[1:]) if (view(equ(a))[2] >= 0) != (view(equ(b))[2] >= 0)]
    right = max(limb, key=lambda v: view(v)[0])
    c.text(onscreen(right), "celestial equator", pos="right", gap=3, color="muted")
