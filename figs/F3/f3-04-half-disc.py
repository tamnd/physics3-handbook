"""F3, Chapter 4, fig:mul-half-disc. The centres of mass of a uniform half disc and of a half ring of thin wire.

Both have the radius R, drawn side by side on one straight line. The height of the centre of mass of the half disc is
the integral of y = r sin(phi) over the area, with the element r dr dphi, divided by the area pi R^2/2: 4R/(3 pi) =
0.424 R. For the wire all the mass is at r = R, and the integral of R sin(phi) R dphi over the length pi R gives
2R/pi = 0.637 R. Both are computed by numerical integration and compared with the formulas (asserted); the half disc
is below the dashed line R/2 and the wire above it, in the empty space inside the arc.
"""

import math

import numpy as np

from phb.figlib import figure, style

R = 1.5
XG, WG = np.polynomial.legendre.leggauss(24)     # Gauss-Legendre nodes and weights on [-1, 1]
RS, WR = R / 2 * (XG + 1), R / 2 * WG
PS, WP = np.pi / 2 * (XG + 1), np.pi / 2 * WG
MOM = float(np.sum(np.outer(WR, WP) * np.outer(RS * RS, np.sin(PS))))    # y = r sin(phi), dA = r dr dphi
YD = MOM / (math.pi * R ** 2 / 2)
YW = float(np.sum(WP * R * np.sin(PS) * R)) / (math.pi * R)
assert abs(YD - 4 * R / (3 * math.pi)) < 1e-9 and abs(YW - 2 * R / math.pi) < 1e-9
assert round(4 / (3 * math.pi), 3) == 0.424 and round(2 / math.pi, 3) == 0.637
assert YD < R / 2 < YW < R
GAP = 1.95                                       # the distance of each centre from the middle of the drawing

ALT = ("Two shapes of the same radius R stand side by side on one straight line. On the left, a grey half disc. On "
       "the right, a half ring of thin wire, drawn as a thick dark arc with nothing inside it; a dotted line joins "
       "its ends. A thin vertical line marks the axis of symmetry of each. A dashed horizontal line across both "
       "marks the height R over 2. The "
       "centre of mass of the half disc, an accent dot at 4 R over 3 pi, lies on its axis below the dashed line. "
       "The centre of mass of the wire, an open dot at 2 R over pi, lies on its axis above the dashed line, in the "
       "empty space inside the arc.")


@figure("f3-04-half-disc", size=(4.3, 1.95), alt=ALT)
def half_disc(c):
    t = np.radians(np.linspace(0, 180, 121))
    arc = np.stack([R * np.cos(t), R * np.sin(t)], axis=1)
    cd, cw = np.array([-GAP, 0.0]), np.array([GAP, 0.0])
    c.region(cd + arc, color="muted", k=0.72, edge="ink")
    c.path(cw + arc, color="ink", width=2.2)
    c.segment(cw + (-R, 0), cw + (R, 0), color="muted", width=style.CONSTR, dash="dotted")
    for o in (cd, cw):
        c.construction(o, o + (0, R + 0.2))
        u = np.array([math.cos(math.radians(150)), math.sin(math.radians(150))])
        c.segment(o, o + R * u, color="ink", width=style.CTRL)
        c.label(o + 0.55 * R * u, "R", pos="below left", gap=1.5)
    c.helper((-GAP - R - 0.25, R / 2), (GAP + R + 0.25, R / 2))
    c.label((-GAP - R - 0.25, R / 2), "R/2", pos="left", gap=2)
    c.point(cd + (0, YD), r=2.2, color="accent")
    c.label(cd + (0, YD), "4R/(3\\pi)", pos=-35, gap=4)
    c.point(cw + (0, YW), r=2.2, hollow=True)
    c.label(cw + (0, YW), "2R/\\pi", pos=15, gap=4)
    c.text(cd + (0, -0.05), "half disc", pos="below")
    c.text(cw + (0, -0.05), "wire", pos="below")
