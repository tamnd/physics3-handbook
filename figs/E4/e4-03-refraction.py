"""E4, Chapter 3, fig:fim-refraction. Lines of E that cross a flat surface from oil (eps_r = 3) into air.

The surface is y = 0, the oil below and the air above, with no free charge on it. In the oil the field makes 45 deg
with the normal; in the air tan(theta) = tan(45 deg)/3, theta = 18.43 deg (eq:fim-refraction); asserted. In units of
the part of E along the surface, E_par = 1 on both sides: the normal part is 1 in the oil and 3 in the air (D_perp,
eps_r E_perp, is 3 on both sides), so E is sqrt(2) in the oil and sqrt(10) in the air, sqrt(5) = 2.24 times more.
The lines are lines of E, drawn with their density proportional to E: they cross the surface 0.4 apart in the air and
1.2 apart in the oil (the normal part of E is 3 times larger in the air). Every third line of the air goes on into
the oil, and the other two start on the surface, on the positive bound charge P_perp of the top face of the oil. The
distance between neighbouring lines, across the lines, is 1.2 cos 45 = 0.85 in the oil and 0.4 cos 18.43 = 0.38 in
the air: the ratio is the ratio of the fields, 2.24 (asserted). The short accent arrows are the parts of E along the
surface just below and just above it, of equal length, and the parts of D along the normal, also of equal length.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

ER = 3.0
T_OIL = math.radians(45.0)
T_AIR = math.atan(math.tan(T_OIL) / ER)
assert abs(math.degrees(T_AIR) - 18.43) < 0.005
E_OIL, E_AIR = math.hypot(1, 1), math.hypot(1, 3)
STEP = 0.4
assert abs(E_AIR / E_OIL - math.sqrt(5)) < 1e-12
assert abs((3 * STEP * math.cos(T_OIL)) / (STEP * math.cos(T_AIR)) - E_AIR / E_OIL) < 1e-12
X0, X1, Y0, Y1 = -2.45, 2.45, -1.15, 1.15
XS = [-2.4 + STEP * i for i in range(13)]
GOES_ON = [i % 3 == 1 for i in range(13)]


def head(c, p, d, size=0.04):
    d = np.asarray(d, float) / math.hypot(*d) * size
    p = np.asarray(p, float)
    c.path([p - d, p + d], color="ink", width=style.VECTOR, arrow="->")


ALT = ("A horizontal surface with shaded oil below and air above. Straight field lines run up and to the right. "
       "In the oil they are few and far apart and make 45 degrees with the dashed vertical normal; at the surface "
       "each bends toward the normal and goes on into the air at 18.4 degrees. In the air the lines are three times "
       "as many along the surface: two of every three start on the surface itself. Short accent arrows just above "
       "and below the surface, along it, are of equal length and marked E parallel; short accent arrows along the "
       "normal, just above and below, are of equal length and marked D perpendicular.")


@figure("e4-03-refraction", size=(WIDE, 2.15), alt=ALT)
def refraction(c):
    c.view(X0, X1, Y0, Y1)
    c.polygon([(X0, Y0), (X1, Y0), (X1, 0), (X0, 0)], fill=tint("muted", 0.8), color=None, layer=0)
    c.segment((X0, 0), (X1, 0), color="ink", width=style.CURVE)
    ta, to = math.tan(T_AIR), math.tan(T_OIL)
    for x, on in zip(XS, GOES_ON):
        c.segment((x, 0), (x + Y1 * ta, Y1), color="ink", width=style.VECTOR)
        head(c, (x + 0.6 * ta, 0.6), (ta, 1))
        if on:
            c.segment((x + Y0 * to, Y0), (x, 0), color="ink", width=style.VECTOR)
            head(c, (x - 0.55 * to, -0.55), (to, 1))
    # the angles at one crossing
    xc = XS[4]
    c.segment((xc, -0.85), (xc, 0.85), color="muted", width=style.CTRL, dash="dashed")
    c.angle((xc, 0), (xc - 1, -1), (xc, -1), r=22)
    c.label((xc - 0.27, -0.66), "45°", pos="center", size="footnotesize", math=False, halo=True)
    c.angle((xc, 0), (xc + ta, 1), (xc, 1), r=28)
    c.label((xc + 0.39, 0.6), "18.4°", pos="center", size="footnotesize", math=False)
    # the equal parts: E along the surface, D along the normal
    # (both pairs sit in gaps between the lines: E between the air lines from -1.6 and -1.2, left of the oil line
    # from -0.8; D right of the lines from 1.6 and left of the air line from 2.0)
    xe, le = -1.49, 0.26
    for y in (0.13, -0.13):
        c.arrow((xe, y), (xe + le, y), color="accent", width=style.CURVE)
    c.label((xe + le / 2, -0.13), "E_\\parallel", pos="below", color="accent", size="footnotesize", halo=True)
    xd, ld = 1.9, 0.38
    c.arrow((xd, 0.04), (xd, 0.04 + ld), color="accent", width=style.CURVE)
    c.arrow((xd, -0.04 - ld), (xd, -0.04), color="accent", width=style.CURVE)
    c.label((xd, -0.04 - ld), "D_\\perp", pos="below", color="accent", size="footnotesize", halo=True)
    c.text((X0 + 0.1, Y1 - 0.15), "air", pos="right", size="footnotesize", halo=True)
    c.text((X0 + 0.1, Y0 + 0.15), "oil, $\\varepsilon_\\mathrm{r} = 3$", pos="right", size="footnotesize",
           halo=True)
