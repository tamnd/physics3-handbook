"""S14, Chapter 10, fig:frc-exr-lab-phone (exr:frc-lab-phone, made up). A close view of the upper end of a thick shelf
on a level table, tilted to about h / d = 0.53 (the first slip of PH_H of _s14_10c), with a phone on it. The lower
part of the shelf is cut off by a zigzag line. An upright ruler stands on the table and touches the end of the shelf.
Two grey dashed lines run level from the corner of the top face and from the corner of the lower face across the
ruler. A double arrow on the right gives h, from the table to the lower face; two short arrows give the 16 mm
(PH_OFF) between the two levels. The thickness of the shelf is drawn larger than to scale, so that the two levels show.
"""

import math

from _s14_10a import slope
from _s14_10c import PH_D, PH_H, PH_L, PH_OFF

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (PH_L, PH_OFF, PH_H[0]) == (0.800, 0.016, 0.374)

S = 4.0                        # units of the drawing for each metre
L, H, D = S * PH_L, S * PH_H[0], S * PH_D[0]
T = 0.14                       # the thickness of the shelf, larger than to scale
A0 = 0.45 * L                  # where the drawn part of the shelf starts, along it

ALT = ("A close view of the upper end of a thick shelf that rises to the right from a level table, cut off on the "
       "left by a zigzag line. A phone lies on the top face of the shelf, marked phone. The top face and the lower "
       "face of the shelf are marked top face and lower face. An upright ruler with marks stands on the table and "
       "touches the end of the shelf, marked ruler. Two grey dashed lines run level to the right, one from the corner "
       "of the top face and one from the corner of the lower face. Two short arrows point at them from above and from "
       "below, marked 16 mm. A long double arrow from the table to the lower dashed line is marked h.")


@figure("s14-10-exr-lab-phone", size=(3.4, 2.1), alt=ALT)
def lab_phone(c):
    s = slope((0.0, 0.0), L, H)
    u, n = s.u, s.n
    ph.ground(c, s.at(A0)[0] - 0.9, D + 1.4, 0.0)
    c.text((s.at(A0)[0] - 0.75, 0.0), "table", pos="above right", gap=3)
    # the shelf: from A0 along to its end, cut on the left by a zigzag line
    lo0, lo1, hi1, hi0 = s.at(A0), s.at(L), s.at(L, T), s.at(A0, T)
    z1, z2 = hi0 - 0.35 * T * n + 0.05 * u, hi0 - 0.7 * T * n - 0.05 * u
    c.path([tuple(p) for p in (lo0, lo1, hi1, hi0, z1, z2)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!30")
    c.text(tuple(s.at(0.62 * L, T)), "top face", pos="above left", gap=3)
    c.text(tuple(s.at(0.66 * L)), "lower face", pos="below right", gap=3)
    # the phone on the top face
    ph_body = ph.Body(s.at(0.83 * L, T + 0.035), 0.42, 0.07, s.tilt)
    c.path([tuple(p) for p in ph_body.outline()], color="ink", width=style.CTRL, closed=True, fill="ink!65")
    c.text(tuple(ph_body.side("top")), "phone", pos="above left", gap=4)
    # the ruler, upright on the table, touching the end of the shelf
    x0, x1, top = D + 0.005, D + 0.11, H + 0.55
    c.path([(x0, 0.0), (x1, 0.0), (x1, top), (x0, top)], color="ink", width=style.CTRL, closed=True, fill="muted!10")
    for k in range(1, int(top / 0.1) + 1):
        c.path([(x1, 0.1 * k), (x1 - (0.06 if k % 5 == 0 else 0.035), 0.1 * k)], color="ink", width=style.CTRL)
    c.text((x1, top - 0.05), "ruler", pos="right", gap=3)
    # the two levels and the two lengths
    ytop = hi1[1]
    xr = x1 + 0.55
    c.helper(tuple(hi1), (xr + 0.03, ytop))
    c.helper(tuple(lo1), (xr + 0.03, H))
    ph.dimension(c, (x1 + 0.22, 0.0), (x1 + 0.22, H), None, ext=False)
    c.label((x1 + 0.22, H / 2), "h", pos="right", gap=3)
    c.arrow((xr, ytop + 0.28), (xr, ytop), color="muted", width=style.CONSTR)
    c.arrow((xr, H - 0.28), (xr, H), color="muted", width=style.CONSTR)
    c.text((xr, (H + ytop) / 2), "16 mm", pos="right", gap=4)


assert abs(math.hypot(H, D) - L) < 1e-9
