"""F2, Chapter 7, fig:cov-exr-resistors (exr:cov-resistors). Two resistors R_1 and R_2 side by side, not joined, and one
multimeter below them. Its two leads go to the ends of R_1 (solid), and the same two leads are drawn dashed to the
ends of R_2, for the second reading. The figure holds no numbers; the assert keeps the meter between the resistors.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

X1, X2, YR, YM = 0.6, 2.6, 1.25, 0.0
XM = (X1 + X2) / 2
assert X1 < XM < X2

def lead(c, p, m, q, color, dash):
    """A flexible lead from p to q, a quadratic curve pulled toward m."""
    pts = [((1 - s) ** 2 * p[0] + 2 * s * (1 - s) * m[0] + s * s * q[0],
            (1 - s) ** 2 * p[1] + 2 * s * (1 - s) * m[1] + s * s * q[1]) for s in [k / 40 for k in range(41)]]
    c.curve(pts, color=color, width=style.CTRL, dash=dash)


ALT = ("Two resistors drawn as zigzags, side by side and not joined: R 1 on the left and R 2 on the right. Below "
       "them, between the two, a multimeter: a box with a display and two sockets. Two leads run from the sockets "
       "to the two ends of R 1 as solid lines, and the same two leads are drawn as dashed lines to the two ends of "
       "R 2, for the reading that comes second.")


@figure("f2-07-exr-resistors", size=(WIDE, 2.1), alt=ALT)
def exr_resistors(c):
    L = 0.55
    for x, lab in ((X1, "R_1"), (X2, "R_2")):
        ph.resistor(c, (x - L, YR), (x + L, YR), lab, size=0.7)
        c.point((x - L, YR), color="ink", r=2.0)
        c.point((x + L, YR), color="ink", r=2.0)
    c.rounded_rect(XM - 0.45, YM - 0.1, XM + 0.45, YM + 0.6, 0.05, color="ink", width=style.CURVE,
                   fill=tint("muted", 0.85))
    c.rounded_rect(XM - 0.32, YM + 0.0, XM + 0.32, YM + 0.22, 0.02, color="ink", width=style.CTRL, fill="white")
    sa, sb = (XM - 0.2, YM + 0.45), (XM + 0.2, YM + 0.45)
    c.label((XM, YM - 0.1), r"\text{multimeter}", pos="below", gap=3)
    lead(c, sa, (XM - 1.4, YM + 0.7), (X1 - L, YR - 0.02), "ink", "solid")
    lead(c, sb, (XM + 0.1, YM + 1.0), (X1 + L, YR - 0.02), "ink", "solid")
    lead(c, sa, (XM - 0.1, YM + 1.0), (X2 - L, YR - 0.02), "muted", "dashed")
    lead(c, sb, (XM + 1.4, YM + 0.7), (X2 + L, YR - 0.02), "muted", "dashed")
    for s in (sa, sb):
        c.circle(s, 0.045, color="ink", width=style.CTRL, fill="white")
