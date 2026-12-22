"""F2, Chapter 8, fig:cmb-exr-tree (exr:cmb-tree). The tree of the lab of Chapter 6 sighted from 8 m, 15 m and 40 m
on level ground (_f2_08, _f2_06). At each place a short upright line stands for the person, with the phone at the same
eye height h_e; a dashed level line runs to the trunk and a sight line to the top of the tree, with an arc for the
angle. The three distances are marked along the ground and h_e at the farthest place. The drawing is to scale, with
the simulated tree TR_TRUE high and the eye at _p6.HE; the heights and the uncertainties of the exercise are not
printed. The asserts check that each sight line ends at the top.
"""

import math

from _f2_08 import TR_TRUE, _p6

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

K = 0.1                                       # units of the drawing per metre
D = _p6.LAB_D
assert D == (8.0, 15.0, 40.0) and TR_TRUE == 16.50 and _p6.HE == 1.50
XT = K * D[-1]
XS = [XT - K * d for d in D]
YE, YT = K * _p6.HE, K * TR_TRUE
TH = [math.degrees(math.atan((TR_TRUE - _p6.HE) / d)) for d in D]
for x, th in zip(XS, TH, strict=True):
    assert abs(math.tan(math.radians(th)) * (XT - x) - (YT - YE)) < 1e-9

ALT = ("A tall tree on level hatched ground at the right, with a trunk and a crown. Three places to its left on the "
       "ground, marked 8 m, 15 m and 40 m from the trunk by double arrows below the ground. At each place a short "
       "upright line stands for the person, with a dot at the eye. All three eyes are at the same height, labelled "
       "h_e at the farthest place. From each eye a dashed level line runs to the trunk and a straight sight line "
       "runs up to the top of the tree, with an arc between them for the angle; the farther the place, the flatter "
       "the line.")


@figure("f2-08-exr-tree", size=(4.7, 2.3), alt=ALT)
def exr_tree(c):
    ph.ground(c, -0.3, XT + 0.5, 0.0)
    c.polygon([(XT - 0.05, 0), (XT + 0.05, 0), (XT + 0.05, K * 6), (XT - 0.05, K * 6)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.45))
    crown = [(XT + 0.32 * math.sin(math.radians(a)), K * 6 + (YT - K * 6) / 2
              + (YT - K * 6) / 2 * math.cos(math.radians(a))) for a in range(0, 361, 6)]
    c.polygon(crown, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    for x, r in zip(XS, (16, 24, 40), strict=True):
        c.segment((x, 0), (x, YE), color="ink", width=style.CURVE)
        c.segment((x, YE), (XT, YE), color="muted", width=style.CTRL, dash="dashed")
        c.segment((x, YE), (XT, YT), color="accent", width=style.CURVE)
        c.point((x, YE), color="ink")
        c.angle((x, YE), (XT, YE), (XT, YT), None, r=r)
    for x, d, off in zip(XS, D, (-0.18, -0.42, -0.66), strict=True):
        ph.dimension(c, (x, 0), (XT, 0), rf"{d:.0f}\,\mathrm{{m}}", offset=off)
    ph.dimension(c, (XS[-1], 0), (XS[-1], YE), None, offset=0.2)
    c.label((XS[-1] - 0.2, YE), r"h_\mathrm{e}", pos="above", gap=3)   # above the arrow, clear of the ground
