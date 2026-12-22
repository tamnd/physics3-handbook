"""F2, Chapter 7, fig:cov-exr-tree (exr:cov-tree-heights). The tree of the lab of Chapter 6, sighted from 8 m and from
15 m on level ground. At each place a person holds the phone at the same eye height h_e; a dashed level line runs to
the trunk and a sight line to the top of the tree, with an arc for the angle. The distances 8 m and 15 m are marked
along the ground and h_e at the farther place. The drawing is to scale (a top 16.7 m up, an eye 1.5 m up); the
heights and the uncertainties of the exercise are not printed. The asserts check that each sight line ends at the
top.
"""

import math

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

K = 0.16  # units of the drawing per metre
D1, D2, TOP, EYE = 8.0, 15.0, 16.7, 1.5
XT = K * D2
X1, X2 = XT - K * D1, 0.0
YE, YT = K * EYE, K * TOP
TH1, TH2 = math.degrees(math.atan((TOP - EYE) / D1)), math.degrees(math.atan((TOP - EYE) / D2))
for x, th in ((X1, TH1), (X2, TH2)):
    assert abs(math.tan(math.radians(th)) * (XT - x) - (YT - YE)) < 1e-9

ALT = ("A tall tree on level hatched ground at the right, with a trunk and a crown. Two places to its left on the "
       "ground, marked 8 m and 15 m from the trunk by double arrows. At each place a short upright line stands for "
       "the person, with a dot at the eye. Both eyes are at the same height, labelled h_e at the farther place. From "
       "each eye a dashed level line runs to the trunk and a straight sight line runs up to the top of the tree, "
       "with an arc between them for the angle.")


@figure("f2-07-exr-tree", size=(4.4, 3.2), alt=ALT)
def exr_tree(c):
    ph.ground(c, -0.3, XT + 0.6, 0.0)
    c.polygon([(XT - 0.05, 0), (XT + 0.05, 0), (XT + 0.05, K * 6), (XT - 0.05, K * 6)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.45))
    crown = [(XT + 0.42 * math.sin(math.radians(a)), K * 6 + (YT - K * 6) / 2
              + (YT - K * 6) / 2 * math.cos(math.radians(a))) for a in range(0, 361, 6)]
    c.polygon(crown, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    for x in (X1, X2):
        c.segment((x, 0), (x, YE), color="ink", width=style.CURVE)
        c.segment((x, YE), (XT, YE), color="muted", width=style.CTRL, dash="dashed")
        c.segment((x, YE), (XT, YT), color="accent", width=style.CURVE)
        c.point((x, YE), color="ink")
        c.angle((x, YE), (XT, YE), (XT, YT), None, r=20 if x == X1 else 30)
    ph.dimension(c, (X1, 0), (XT, 0), r"8\,\mathrm{m}", offset=-0.2)
    ph.dimension(c, (X2, 0), (XT, 0), r"15\,\mathrm{m}", offset=-0.55)
    ph.dimension(c, (X2, 0), (X2, YE), "h_\\mathrm{e}", offset=0.22)
