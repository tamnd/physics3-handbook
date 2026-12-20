"""M2, Chapter 1, fig:sho-guitar. A string with fixed ends, pulled at its middle by y (ex:sho-guitar).

The ends are L apart and the middle is moved by y to the side; the sideways scale is stretched (y/L is drawn as 0.18,
not the 0.003 of the example). The two pulls of the tension F_T along the halves have parts along the line of the
ends, which cancel, and parts across it, F_T sin(theta) each, which add.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, Y = 6.0, 1.1
TH = math.atan2(Y, L / 2)
F = 1.5
ALT = ("A string fixed at two ends L apart, with a dashed line between the ends. The middle of the string is pulled "
       "up by y, so the string makes two straight halves at a small angle theta to the dashed line. At the middle "
       "two arrows F T point along the halves, down to the left and down to the right. Dashed parts of the two "
       "arrows along the dashed line point opposite ways; their parts across it both point "
       "down, and a longer arrow down from the middle, 2 F T sin theta, is their sum.")


@figure("m2-01-guitar", size=(FULL, 1.9), alt=ALT)
def guitar(c):
    for x in (0, L):
        c.path([(x - 0.18, -0.3), (x + 0.18, -0.3), (x, 0)], color="ink", width=ph.PART, closed=True,
               fill="light")
    c.segment((0, 0), (L, 0), color="muted", width=style.CTRL, dash="dashed")
    m = (L / 2, Y)
    c.path([(0, 0), m, (L, 0)], color="ink", width=ph.PART)
    c.point(m, r=2.0)
    c.angle((0, 0), (1, 0), m, label="\\theta", r=24)
    c.segment((L / 2 - 0.3, 0), (L / 2 - 0.3, Y), color="ink", width=style.CTRL, arrow="<->")
    c.label((L / 2 - 0.3, Y / 2), "y", pos="left", gap=2)
    for s in (-1, 1):
        d = (s * math.cos(TH), -math.sin(TH))
        ph.force(c, m, (F * d[0], F * d[1]), "F_\\mathrm{T}", kind="tension", pos="above" if s < 0 else "above")
        c.arrow(m, (m[0] + F * d[0], m[1]), color="series4", width=style.CTRL, dash="dashed")
    c.arrow((m[0] + 0.12, m[1]), (m[0] + 0.12, m[1] - 2 * F * math.sin(TH)), color="series4", width=style.VECTOR)
    c.label((m[0] + 0.12, m[1] - F * math.sin(TH)), "2F_\\mathrm{T}\\sin\\theta", pos="right", color="series4", gap=3)
    ph.dimension(c, (0, -0.55), (L, -0.55), "L")
