"""Q1, Chapter 10, fig:stg-spin-cone. The vector model of the spin of the electron, in units where hbar = 2 drawing
units: S has the length sqrt(3)/2 hbar and the component +-hbar/2 along z (eq:stg-sz), so it lies on one of two cones
at arccos(1/sqrt(3)) = 54.7 degrees from the axis or from its opposite. Each cone is drawn as its two outer lines and
a dashed ellipse, flattened to 0.22 of its radius; the arrows S lie in the plane of the page. The program checks the
angle.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A vertical axis labelled z with two horizontal dashed lines at plus and minus one half hbar. Two cones open "
       "from the origin, one up and one down, each drawn as two slanted lines and a dashed ellipse at the top or "
       "bottom. On each cone an arrow labelled S runs from the origin to the ellipse. An arc between the axis and the "
       "upper arrow is labelled 54.7 degrees. The upper ellipse is labelled m s = plus one half and the lower one m s "
       "= minus one half.")

HB = 2.0
S_LEN = math.sqrt(3) / 2 * HB
SZ = HB / 2
RX = math.sqrt(S_LEN ** 2 - SZ ** 2)
THETA = math.degrees(math.acos(SZ / S_LEN))
assert round(THETA, 1) == 54.7


@figure("q1-10-spin-cone", size=(3.4, 2.9), alt=ALT)
def spin_cone(c):
    c.arrow((0, -1.75), (0, 1.85), color="ink", width=style.AXIS, label="z", pos="right")
    for sz, name in ((SZ, r"m_s = +\tfrac12"), (-SZ, r"m_s = -\tfrac12")):
        c.segment((-RX - 0.5, sz), (RX + 0.5, sz), color="muted", width=style.CONSTR, dash="dashed")
        c.segment((0, 0), (-RX, sz), color="muted", width=style.CTRL)
        ph.ellipse(c, (0, sz), RX, 0.22 * RX, color="muted", width=style.CTRL, dash="dashed")
        c.arrow((0, 0), (RX, sz), color="accent", width=style.VECTOR, label=r"\mathbf{S}",
                pos="below right" if sz > 0 else "above right", at=0.6)
        c.label((RX + 0.5, sz), name, pos="right", size="footnotesize", gap=3)
        c.label((-RX - 0.5, sz), r"+\tfrac12\hbar" if sz > 0 else r"-\tfrac12\hbar", pos="left", size="footnotesize",
                gap=3)
    c.arc((0, 0), 0.55, math.degrees(math.atan2(SZ, RX)), 90, color="ink", width=style.CTRL)
    c.label((0.32, 0.72), r"54.7^\circ", pos="above right", size="footnotesize", gap=1)
    c.point((0, 0), color="ink", r=1.3)
