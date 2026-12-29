"""E4, Chapter 3, fig:fim-cavity. Three holes in a dielectric with eps_r = 3, in a uniform field E upward.

Each panel is a block of the dielectric, 2.5 wide and 2.8 high, with a hole at its centre. The field in the material
far from the hole is E, drawn as two ink arrows 0.7 long near the sides. The field in the hole is the accent arrow:
(a) a needle along the field, 0.14 wide and 1.7 long: E_parallel is continuous along its walls, so the field in it is
E, an arrow 0.7 long; (b) a sphere of radius 0.62: eq:fim-cavity gives 3 eps_r/(2 eps_r + 1) E = 9/7 E, an arrow
0.9 long (to the scale of the ink arrows); (c) a flat disc across the field, 1.44 wide and 0.26 thick: D_perp is
continuous across its faces, so the field in it is D/eps0 = eps_r E = 3E; the disc is too thin for an arrow 2.1 long,
so it holds a row of short arrows, and the label gives the size. The bound charge sigma_b = P.n, with n the outward
normal of the material, is marked on the faces of the material round each hole: on the upper wall the material lies
above, n points down and P up, so sigma_b < 0 (minus signs, ink); on the lower wall sigma_b > 0 (plus signs, accent).
The sphere carries -P cos(theta), so its signs sit at 15, 38 and 62 degrees from each pole and none near the
equator; the disc carries -P and +P on its two faces; the walls of the needle carry none along their length, only
the small charges at its two tips. Asserted: 9/7, the factors 1.38 for glass and 1.49 for water, and the signs.
"""

import math

import numpy as np

from _e4_03b import MATTER, minus, plus
from phb.figlib import FULL, figure, style

EPS = 3.0
SPH = 3 * EPS / (2 * EPS + 1)
assert abs(SPH - 9 / 7) < 1e-12
assert round(3 * 6 / 13, 2) == 1.38 and round(3 * 78 / 157, 2) == 1.49
L = 0.7
BW, BH = 1.25, 1.4
S = 0.055
P = np.array([0.0, 1.0])
# sigma_b = P.n, n the outward normal of the material: on the upper wall of a hole the material lies above
assert P @ np.array([0.0, -1.0]) < 0 and P @ np.array([0.0, 1.0]) > 0
NH, NW = 0.85, 0.07           # the needle: half length, half width
R = 0.62                      # the sphere
DH, DW = 0.13, 0.72           # the disc: half thickness, half width
assert SPH * L < 2 * R - 0.2 and L < 2 * NH - 0.2 and EPS * L > 2 * DH
ANG = [15, 38, 62]

ALT = ("Three blocks of a grey dielectric, each with a white hole at its centre, in a field that points up; two ink "
       "arrows E near the sides of each block show the field in the material. (a) A long thin needle-shaped hole "
       "along the field holds an accent arrow as long as the ink arrows, marked E; a minus sign sits at its upper "
       "tip and a plus sign at its lower tip, and its long walls carry no charge. (b) A round hole holds a longer "
       "accent arrow, marked 9/7 E; minus signs line the upper part of its wall and plus signs the lower part, "
       "crowded toward the top and the bottom and absent near the sides. (c) A flat disc-shaped hole across the "
       "field, with minus signs along its upper face and plus signs along its lower face, holds a row of short "
       "accent arrows, marked D over epsilon 0 equals 3E; the disc is too thin to hold an arrow of that length.")


def block(c, label=True):
    c.view(-BW - 0.05, BW + 0.05, -BH - 0.05, BH + 0.05)
    c.polygon([(-BW, -BH), (BW, -BH), (BW, BH), (-BW, BH)], fill=MATTER, color="ink", width=style.VECTOR)
    for x in (-0.98, 0.98):
        c.arrow((x, 0.45), (x, 0.45 + L), color="ink", width=style.VECTOR)
    if label:
        c.label((-0.98, 0.45 + L / 2), "\\mathbf{E}", pos="left", gap=3)


@figure("e4-03-cavity", size=(FULL, 2.2), panels=3, alt=ALT)
def cavity(a, b, c):
    # (a) the needle
    block(a)
    a.polygon([(-NW, -NH), (NW, -NH), (NW, NH), (-NW, NH)], fill="white", color="accent", width=style.VECTOR)
    a.arrow((0, -L / 2), (0, L / 2), color="accent", width=style.VECTOR)
    a.label((NW, 0.0), "\\mathbf{E}", pos="right", color="accent", gap=2)
    minus(a, (0, NH + 0.09), S)
    plus(a, (0, -NH - 0.09), S)
    a.label((0, -1.18), "\\varepsilon_\\mathrm{r} = 3", pos="center")
    a.caption = "needle"

    # (b) the sphere
    block(b)
    b.circle((0, 0), R, color="accent", width=style.VECTOR, fill="white")
    b.arrow((0, -SPH * L / 2), (0, SPH * L / 2), color="accent", width=style.VECTOR)
    b.label((0.03, 0.0), "\\tfrac97\\mathbf{E}", pos="right", color="accent", gap=2)
    for t in ANG:
        for s in (1, -1):
            th = math.radians(t)
            x, y = s * (R + 0.09) * math.sin(th), (R + 0.09) * math.cos(th)
            minus(b, (x, y), S)
            plus(b, (x, -y), S)
    b.caption = "sphere"

    # (c) the flat disc
    block(c)
    c.polygon([(-DW, -DH), (DW, -DH), (DW, DH), (-DW, DH)], fill="white", color="accent", width=style.VECTOR)
    for x in np.linspace(-0.54, 0.54, 5):
        c.arrow((x, -DH + 0.02), (x, DH - 0.02), color="accent", width=style.VECTOR)
    for x in np.linspace(-0.6, 0.6, 7):
        minus(c, (x, DH + 0.09), S)
        plus(c, (x, -DH - 0.09), S)
    c.label((0, -DH - 0.2), "\\mathbf{D}/\\varepsilon_0 = 3\\mathbf{E}", pos="below", color="accent", gap=2)
    c.caption = "flat disc"
