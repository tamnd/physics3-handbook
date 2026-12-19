"""M1, Chapter 8, fig:falling-stick. A uniform stick of length L on a hinge at one end, let go from rest at the angle
phi above the horizontal. About the hinge, tau = M g (L/2) cos(phi) = (1/3) M L^2 alpha, so alpha = 3 g cos(phi)/(2L).
The free end has the tangential acceleration alpha L = (3/2) g cos(phi), at right angles to the stick, and its
downward part is (3/2) g cos^2(phi). It is more than g for cos^2(phi) > 2/3, that is phi < 35.3 degrees."""

import math

from _m1_08 import Frame, box, wall

from phb.figlib import WIDE, figure, style, tint

PHI0 = math.degrees(math.acos(math.sqrt(2 / 3)))
assert abs(PHI0 - 35.26) < 0.01


def a_end(phi):
    return 1.5 * math.cos(math.radians(phi)) ** 2


assert abs(a_end(0) - 1.5) < 1e-12 and abs(a_end(PHI0) - 1) < 1e-12

ALT = ("(a) A stick hinged at its left end on a wall, raised at an angle phi above the horizontal and let go. A small "
       "coin rests on its free end. A curved arrow shows that the stick swings down. (b) A graph of the downward "
       "acceleration of the free end in units of g against phi from 0 to 90 degrees. The curve starts at 1.5 at "
       "zero and falls to zero at 90 degrees. A dashed line at 1 is the fall of the coin, g. The curve crosses it "
       "at 35 degrees; to the left of that the end falls faster than the coin.")


@figure("m1-08-falling-stick", size=(WIDE, 2.0), alt=ALT)
def stick(c):
    h = (0.0, 0.6)
    wall(c, 0.0, -0.3, 1.9, side="left")
    phi = math.radians(25)
    L = 2.4
    e = (h[0] + L * math.cos(phi), h[1] + L * math.sin(phi))
    nx, ny = -math.sin(phi) * 0.06, math.cos(phi) * 0.06
    c.polygon([(h[0] - nx, h[1] - ny), (e[0] - nx, e[1] - ny), (e[0] + nx, e[1] + ny), (h[0] + nx, h[1] + ny)],
              fill=tint("muted", 0.7), color="ink", width=style.VECTOR)
    c.circle(h, 0.07, color="ink", width=style.VECTOR, fill="white")
    c.segment(h, (h[0] + 1.2, h[1]), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(h, (h[0] + 1, h[1]), e, label=r"\varphi", r=22)
    cx, cy = e[0] - 0.14 * math.cos(phi) + nx, e[1] - 0.14 * math.sin(phi) + ny
    box(c, cx, cy, 0.22, 0.06, angle=math.degrees(phi), fill=tint("accent", 0.5))
    c.arc(h, L + 0.3, 8, 24, color="ink", width=style.VECTOR, arrow="<-")
    c.label((h[0] + L / 2 * math.cos(phi), h[1] + L / 2 * math.sin(phi)), "L", pos="above left")
    c.text((-0.4, 2.2), "(a)", pos="right")
    f = Frame(c, (0, 90), (0, 1.6), (3.6, -0.2, 6.6, 1.9))
    f.axes(xlabel=r"\varphi\ (^\circ)", ylabel=r"a_\mathrm{end}/g", xticks=(30, 60, 90), yticks=(0.5, 1, 1.5))
    c.curve(f.fn(a_end, 0, 90), color="accent")
    c.helper(f(0, 1), f(90, 1))
    c.label(f(90, 1), "g", pos="above left")
    c.point(f(PHI0, 1), color="accent")
    c.label(f(PHI0, 1), r"35^\circ", pos="above right", size="footnotesize")
    c.text((3.1, 2.2), "(b)", pos="right")
