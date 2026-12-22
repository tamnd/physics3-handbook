"""A1, Chapter 6, fig:dst-exr-barnard-path. The straight path of Barnard's star past the Sun, to scale, in the plane
that holds the Sun, the star and its velocity (exr:dst-barnard-close): the star now at 1.83 pc, its radial velocity
110.5 km/s towards the Sun and its tangential velocity 90.1 km/s across, and the closest distance d_min.

The numbers are those of Gaia DR3 (data/A1/gaia-dr3-hyades, nearby-stars.csv). The model is a straight line at a
steady velocity; it leaves out the pull of the Galaxy. The program checks the numbers of the solution: v = 142.5 km/s,
d_min = 1.16 pc, about 9700 years from now.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_06 as k
from phb.figlib import WIDE, figure

B = k.nearby()["Barnard's star"]
D = 1000 / B["parallax"]
VT = k.v_tan(k.pm_total(B), B["parallax"])
VR = B["radial_velocity"]
V = math.hypot(VT, VR)
DMIN = D * VT / V
PC_KM = 3.0856775814913673e13
T_MIN = D * PC_KM * (-VR) / V ** 2 / k.JYEAR_S
assert round(D, 2) == 1.83 and round(VT, 1) == 90.1 and VR == -110.47 and round(V, 1) == 142.5
assert round(DMIN, 2) == 1.16 and round(T_MIN, -2) == 9700

STAR = np.array([D, 0.0])
DIR = np.array([VR, VT]) / V
CLOSE = STAR + DIR * (D * (-VR) / V)
assert abs(np.linalg.norm(CLOSE) - DMIN) < 1e-9

ALT = ("A drawing to scale of a plane in space. The Sun sits at the left. Barnard's star is 1.83 parsecs to the right, "
       "marked now. From it a long straight line, its path, runs up and to the left, passing above the Sun. At the "
       "star, an arrow v_r points towards the Sun, an arrow v_t points straight up, and an accent arrow v points "
       "along the path. A dashed line from the Sun meets the path at a right angle; its length is d_min.")


@figure("a1-06-exr-barnard-path", size=(WIDE, 2.2), alt=ALT)
def exr_barnard_path(c):
    s = 0.004       # pc per km/s for the arrows
    k1.sun(c, (0, 0), r=0.06, ray=0.04)
    c.text((0, 0), "Sun", pos="below", gap=8)
    c.path([(0, 0), STAR], color="muted", width=0.5, dash="dotted")
    c.label((D / 2, 0), "d", pos="below", gap=3)
    end = STAR + DIR * 2.6
    c.path([STAR, end], color="accent", width=0.8, dash="dashed")
    c.text(end, "path", pos="left", gap=3, color="accent")
    c.point(STAR, color="ink", r=2.2)
    c.text(STAR, "Barnard's star now", pos="below right", gap=4)
    c.arrow(STAR, STAR + (VR * s, 0), color="ink", width=0.9, label=r"v_\mathrm{r}", pos="above")
    c.arrow(STAR, STAR + (0, VT * s), color="ink", width=0.9, label=r"v_\mathrm{t}", pos="right")
    c.arrow(STAR, STAR + (VR * s, VT * s), color="accent", width=1.3, label="v", pos="above left")
    c.path([(0, 0), CLOSE], color="ink", width=0.7, dash="dashed")
    c.right_angle(CLOSE, (0, 0), STAR)
    c.label(CLOSE / 2, r"d_\mathrm{min}", pos="below left", gap=2)
    c.path([(0.0, -0.45), (1.0, -0.45)], color="ink", width=0.6)
    c.text((0.5, -0.45), "1 pc", pos="below", gap=2)
