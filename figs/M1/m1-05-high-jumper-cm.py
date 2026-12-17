"""M1, Chapter 5, fig:high-jumper-cm. In a flop the body bends round the bar, and its centre of mass can pass
below the bar while each part of the body passes over it."""

import math

from phb.figlib import WIDE, figure, tint

from _m1_05 import G, cm_mark

ALT = ("A high jumper in a flop, drawn as a curved band arched over a bar. The centre of mass, found from the "
       "shape of the arch, lies about 6 cm below the bar. A dashed parabola shows the path of the centre of mass from "
       "take-off to landing.")

RB, A, BAR, TOP = 0.5, 85.0, 2.0, 0.10   # radius (m) and half angle (degrees) of the arch, bar height, arch top
HW = 0.06                                # half the thickness of the body (m)


@figure("m1-05-high-jumper-cm", size=(WIDE, 2.4), alt=ALT)
def jumper(c):
    a = math.radians(A)
    yc = BAR + TOP - RB                   # the centre of the arch
    ycm = yc + RB * math.sin(a) / a       # the centre of mass of a uniform arc
    assert abs((BAR - ycm) - 0.064) < 0.001
    assert BAR + TOP - HW > BAR + 0.03     # the whole body passes over the bar
    s = 5.0                               # units of the drawing for 1 m
    # the parabola of the centre of mass, with a horizontal speed of 2 m/s
    vx = 2.0
    Y0 = 1.5                              # the drawing shows heights from 1.5 m up
    xm = vx * ((2 * (ycm - Y0) / G) ** 0.5)
    xs = [-xm + 2 * xm * i / 80 for i in range(81)]
    c.path([(s * x, s * (ycm - G * x * x / (2 * vx * vx) - Y0)) for x in xs], color="muted", dash="dashed")
    # the bar and its stands
    c.segment((0, 0), (0, s * (BAR - Y0)), color="ink", width=0.6)
    c.circle((0, s * (BAR - Y0)), 0.06, color="ink", fill="ink")
    # the body: a band along the arc, thicker at the trunk
    out = [(s * (RB + HW) * math.cos(math.pi / 2 + t), s * (yc - Y0 + (RB + HW) * math.sin(math.pi / 2 + t)))
           for t in [-a + 2 * a * i / 40 for i in range(41)]]
    inn = [(s * (RB - HW) * math.cos(math.pi / 2 + t), s * (yc - Y0 + (RB - HW) * math.sin(math.pi / 2 + t)))
           for t in [a - 2 * a * i / 40 for i in range(41)]]
    c.polygon(out + inn, color="accent", fill=tint("accent", 0.7))
    hx, hy = s * RB * math.cos(math.pi / 2 + a), s * (yc - Y0 + RB * math.sin(math.pi / 2 + a))
    c.circle((hx - 0.1, hy - 0.1), 0.17, color="accent", fill=tint("accent", 0.7))
    cm_mark(c, (0, s * (ycm - Y0)), r=0.1)
    c.text((-0.12, s * (BAR - Y0) + 0.05), "bar", pos="left", size="footnotesize")
    c.brace((0.3, s * (BAR - Y0)), (0.3, s * (ycm - Y0)), "6.4\\,\\mathrm{cm}")
    c.label((0.05, 0.25), "1.5\\,\\mathrm{m}", pos="right", size="footnotesize")
    c.label((0.05, s * (BAR - Y0) - 0.75), "2\\,\\mathrm{m}", pos="right", size="footnotesize")
