"""M1, Chapter 8, fig:radian. (a) An angle theta at the centre of a circle of radius r cuts the arc s = r theta.
(b) One radian is the angle whose arc equals the radius: about 57.3 degrees. A full turn is 2 pi rad."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A circle with its centre O. Two radii of length r make an angle theta, and the arc between them, of "
       "length s, is drawn thick. (b) The same circle with an angle of one radian: the arc is as long as the radius, "
       "and a note under the circle says that one radian is about 57.3 degrees.")

assert abs(math.degrees(1.0) - 57.3) < 0.01


@figure("m1-08-radian", size=(WIDE, 1.9), alt=ALT)
def radian(c):
    r = 1.3
    for ox, th, lab, name in ((0.0, 1.25, r"\theta", "(a)"), (3.6, 1.0, r"1\ \mathrm{rad}", "(b)")):
        o = (ox, 0.0)
        c.circle(o, r, color="muted", width=style.CONSTR)
        a = (ox + r, 0.0)
        b = (ox + r * math.cos(th), r * math.sin(th))
        c.region([o] + [(ox + r * math.cos(th * i / 40), r * math.sin(th * i / 40)) for i in range(41)],
                 color="accent", k=0.85)
        c.segment(o, a)
        c.segment(o, b)
        c.arc(o, r, 0, math.degrees(th), color="accent", width=style.CURVE)
        c.angle(o, a, b, label=lab, r=13)
        c.point(o, "O", pos="below left")
        c.label(((ox + ox + r) / 2, 0.0), "r", pos="below")
        c.text((ox - r - 0.1, r + 0.1), name, pos="right")
        if name == "(a)":
            m = (ox + r * math.cos(th / 2), r * math.sin(th / 2))
            c.label(m, "s = r\\theta", pos=math.degrees(th / 2), color="accent")
        else:
            m = (ox + r * math.cos(0.5), r * math.sin(0.5))
            c.label(m, "s = r", pos=28, color="accent")
            c.label((ox, -r), r"1\ \mathrm{rad} \approx 57.3^\circ", pos="below")
