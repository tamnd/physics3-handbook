"""M1, Chapter 4, exr:swing-ride. A swing ride: chains of length 5.0 m hang from the rim of a top that turns about a
vertical axis, at 3.0 m from the axis. When the top turns at a steady rate, each chain makes 35 degrees with the
vertical and its seat moves on a horizontal circle of radius r = 3.0 + 5.0 sin(35 deg) = 5.87 m. The figure gives the
data only."""

import math

from _m1_04 import BODY, add, ground, mul, polar

from phb.figlib import WIDE, figure, style

D, L, AL = 3.0, 5.0, 35.0
r = D + L * math.sin(math.radians(AL))
assert abs(r - 5.868) < 1e-3

ALT = ("A swing ride seen from the side. A tall mast stands on the ground and carries a turning top. A chain of "
       "length 5.0 metres hangs from the rim of the top, 3.0 metres from the axis of the mast, and holds a seat. The "
       "chain makes the angle 35 degrees with the vertical.")


@figure("m1-04-exr-swing-ride", size=(WIDE, 2.6), alt=ALT)
def swing(c):
    k = 0.45
    H = 9.0 * k
    ground(c, -1.5, 4.5, 0)
    c.polygon([(-0.12, 0), (0.12, 0), (0.12, H), (-0.12, H)], fill=BODY, color="ink", width=style.VECTOR)
    c.polygon([(-D * k - 0.1, H), (D * k + 0.1, H), (D * k * 0.6, H + 0.35), (-D * k * 0.6, H + 0.35)],
              fill=BODY, color="ink", width=style.VECTOR)
    c.segment((0, H + 0.35), (0, H + 0.8), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (0, H), color="muted", width=style.CTRL, dash="dashed")
    c.arc((0, H + 0.6), 0.25, 200, 340, arrow="->", color="ink", width=style.CTRL)
    top = (D * k, H)
    seat = add(top, polar(L * k, -90 + AL))
    c.segment(top, seat, color="ink", width=style.VECTOR)
    c.polygon([add(seat, (-0.18, 0)), add(seat, (0.18, 0)), add(seat, (0.18, -0.12)), add(seat, (-0.18, -0.12))],
              fill=BODY, color="ink", width=style.VECTOR)
    c.segment(top, (D * k, H - 1.4), color="muted", width=style.CTRL, dash="dashed")
    c.angle(top, (D * k, H - 1), seat, r=22)
    c.label(add(top, polar(1.3, -90 + AL / 2)), "35^\\circ", pos="center", size="footnotesize")
    c.label(add(top, polar(L * k / 2, -90 + AL)), "5.0\\,\\mathrm{m}", pos="right", size="footnotesize")
    c.segment((0, H + 0.95), (D * k, H + 0.95), color="ink", width=style.CTRL)
    c.segment((D * k, H + 0.85), (D * k, H + 1.05), color="ink", width=style.CTRL)
    c.label((D * k / 2, H + 0.95), "3.0\\,\\mathrm{m}", pos="above", size="footnotesize")
