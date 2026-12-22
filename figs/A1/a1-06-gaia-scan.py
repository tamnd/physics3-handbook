"""A1, Chapter 6, fig:dst-gaia-scan. How Gaia scans the sky, not to scale: the spacecraft spins about an axis held
45 degrees from the direction of the Sun, its two telescopes look along one great circle 106.5 degrees apart, and the
axis turns about the direction of the Sun, so that the great circle sweeps over the whole sky.

The numbers are those of Prusti and others (2016): a spin of 60 arcsec per second, once in 6 hours; a solar aspect angle
of 45 degrees; a basic angle of 106.5 degrees; 5.8 turns of the axis about the Sun a year, once in 63 days. The
drawing is a view in space: the Sun is along -x, and a point (x, y, z) goes to (x + 0.42 z, y + 0.3 z) on the page.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_06 as k
from phb.figlib import WIDE, figure

XI, BASIC = 45.0, 106.5
SPIN_H = 360 * 3600 / 60 / 3600
PREC_D = 365.25 / 5.8
assert SPIN_H == 6.0 and round(PREC_D) == 63


def P(v) -> np.ndarray:
    x, y, z = v
    return np.array([x + 0.42 * z, y + 0.3 * z])


SUN = np.array([-1.0, 0.0, 0.0])
PSI = math.radians(60.0)
AXIS = math.cos(math.radians(XI)) * SUN + math.sin(math.radians(XI)) * np.array([0, math.cos(PSI), math.sin(PSI)])
A = np.cross(AXIS, [0, 0, 1.0])
A /= np.linalg.norm(A)
B = np.cross(AXIS, A)
R_SCAN, L_AXIS = 1.6, 1.9

ALT = ("A drawing in space, not to scale. The Sun is far to the left. Gaia sits at the centre, with its spin axis "
       "drawn as an arrow up and to the left, 45 degrees from the direction of the Sun. A large ellipse around Gaia is "
       "the great circle that its telescopes sweep as it spins once in 6 hours. Two arrows from Gaia to this circle "
       "are the two fields of view, 106.5 degrees apart. A dashed ellipse about the line to the Sun shows the path of "
       "the tip of the axis as it turns about the direction of the Sun once in 63 days.")


@figure("a1-06-gaia-scan", size=(WIDE, 2.9), alt=ALT)
def gaia_scan(c):
    o = np.zeros(3)
    k1.sun(c, P(3.1 * SUN), r=0.2, ray=0.12)
    c.text(P(3.1 * SUN), "Sun", pos="below", gap=12)
    c.path([P(2.75 * SUN), P(o)], color="muted", width=0.5, dash="dotted")
    # the cone of the axis: its tip goes round the direction of the Sun
    tips = [P(L_AXIS * (math.cos(math.radians(XI)) * SUN + math.sin(math.radians(XI))
                        * np.array([0, math.cos(p), math.sin(p)]))) for p in np.linspace(0, 2 * math.pi, 145)]
    c.path(tips, color="muted", width=0.6, dash="dashed")
    c.text(P(L_AXIS * math.cos(math.radians(XI)) * SUN + np.array([0, -L_AXIS * 0.75, 0])),
           "the axis turns once in 63 days", pos="below", gap=2, color="mutedtext")
    # the scan circle and the two fields of view
    circ = [P(R_SCAN * (math.cos(t) * A + math.sin(t) * B)) for t in np.linspace(0, 2 * math.pi, 241)]
    c.path(circ, color="accent", width=1.0)
    t0 = math.radians(-80.0)
    f1 = R_SCAN * (math.cos(t0) * A + math.sin(t0) * B)
    t1 = t0 + math.radians(BASIC)
    f2 = R_SCAN * (math.cos(t1) * A + math.sin(t1) * B)
    c.arrow(P(o), P(f1), color="ink", width=0.8)
    c.arrow(P(o), P(f2), color="ink", width=0.8)
    c.text(P(f1), "field 1", pos="right", gap=3)
    c.text(P(f2), "field 2", pos="above right", gap=2)
    arc = [P(0.45 * (math.cos(t) * A + math.sin(t) * B)) for t in np.linspace(t0, t1, 40)]
    c.path(arc, color="ink", width=0.6)
    c.label(arc[20], r"106.5^\circ", pos="above right", gap=1.5, size="footnotesize")
    c.text(circ[200], "scan circle, once in 6 h", pos="below right", gap=3, color="accent")
    # the spin axis and the angle to the Sun
    c.arrow(P(o), P(L_AXIS * AXIS), color="ink", width=1.0)
    c.text(P(L_AXIS * AXIS), "spin axis", pos="above", gap=3)
    ang = [P(0.55 * (math.cos(t) * SUN + math.sin(t) * (AXIS - (AXIS @ SUN) * SUN)
                     / np.linalg.norm(AXIS - (AXIS @ SUN) * SUN))) for t in np.linspace(0, math.radians(XI), 20)]
    c.path(ang, color="ink", width=0.6)
    c.label(ang[10], r"45^\circ", pos="above left", gap=1, size="footnotesize")
    c.point(P(o), color="ink", r=2.2)
    c.text(P(o), "Gaia", pos="below right", gap=3)
    k.not_to_scale(c, (2.1, -1.75))
