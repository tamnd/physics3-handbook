"""M1, Chapter 8, fig:work-torque-area. (a) A force F acts at the point P, at the distance r from the axis O. In a small
turn d(theta) the point moves r d(theta) along the circle, and only the part F_par of the force along the circle does
work, F_par r d(theta) = tau d(theta). (b) A torque that changes with the angle: the work from theta_1 to theta_2 is the
area under the graph, and one thin strip is the work tau d(theta) of one small turn."""

import math

from _m1_08 import Frame, axis_dot

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A body that turns about an axis O, seen along the axis. A point P of the body is at the distance r from "
       "O. A force F acts at P at a slant. It splits into a part along the radius and a part F parallel along the "
       "circle. A short arc from P, of length r d theta, shows how far P moves in a small turn. (b) A graph of the "
       "torque against the angle: a curve that rises and falls. The area under it from theta 1 to theta 2 is shaded, "
       "and one thin strip of width d theta in it is darker.")

R = 1.0
PA = -15.0                             # the angle of P, degrees
FA = PA + 50.0                         # the direction of the force, degrees
F = 0.85                               # its length in the drawing


def tau(th):
    return 2.2 + 0.9 * math.sin(th) + 0.4 * math.sin(2 * th + 0.5)


TH1, TH2, S0, DS = 0.7, 5.0, 2.7, 0.25
assert all(tau(0.01 * k) > 0.5 for k in range(600))
# The parts of the force: along the radius and along the circle (the direction of the turn).
F_PAR = F * math.cos(math.radians(FA - (PA + 90)))
F_RAD = F * math.cos(math.radians(FA - PA))
assert F_PAR > 0 and abs(F_PAR ** 2 + F_RAD ** 2 - F ** 2) < 1e-12


@figure("m1-08-work-torque-area", size=(WIDE, 2.1), alt=ALT)
def work_area(c):
    o = (0.0, 0.0)
    pts = [(1.25 * math.cos(math.radians(a)) * (1 + 0.08 * math.sin(math.radians(3 * a))),
            1.25 * math.sin(math.radians(a)) * (1 + 0.08 * math.sin(math.radians(3 * a)))) for a in range(0, 360, 4)]
    c.polygon(pts, fill=tint("muted", 0.88), color="ink", width=style.VECTOR)
    axis_dot(c, o, label="O", pos="below left")
    p = (R * math.cos(math.radians(PA)), R * math.sin(math.radians(PA)))
    c.segment(o, p, color="ink", width=style.CTRL)
    c.label((0.5 * p[0], 0.5 * p[1]), "r", pos="below")
    c.arc(o, R, PA, PA + 14, color="ink", width=style.CURVE, arrow="->")
    q = (R * math.cos(math.radians(PA + 14)), R * math.sin(math.radians(PA + 14)))
    c.label(q, r"r\,\mathrm{d}\theta", pos="left")
    c.point(p, "P", pos="below")
    ux, uy = math.cos(math.radians(FA)), math.sin(math.radians(FA))
    end = (p[0] + F * ux, p[1] + F * uy)
    c.arrow(p, end, color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right", at=1.0)
    tx, ty = math.cos(math.radians(PA + 90)), math.sin(math.radians(PA + 90))
    rx, ry = math.cos(math.radians(PA)), math.sin(math.radians(PA))
    c.helper(end, (p[0] + F_PAR * tx, p[1] + F_PAR * ty))
    c.helper(end, (p[0] + F_RAD * rx, p[1] + F_RAD * ry))
    c.arrow(p, (p[0] + F_PAR * tx, p[1] + F_PAR * ty), color="ink", width=style.VECTOR, label=r"F_\parallel",
            pos="left", at=1.0)
    c.text((-1.6, 1.55), "(a)", pos="right")
    f = Frame(c, (0, 6), (0, 3.6), (2.3, -1.2, 5.6, 1.3))
    f.axes(xlabel=r"\theta", ylabel=r"\tau", xticks=(TH1, TH2), xticklabels=(r"\theta_1", r"\theta_2"), grid=False)
    area = f.fn(tau, TH1, TH2, n=120)
    c.region([f(TH1, 0)] + area + [f(TH2, 0)], color="accent", k=0.85)
    strip = f.fn(tau, S0, S0 + DS, n=10)
    c.region([f(S0, 0)] + strip + [f(S0 + DS, 0)], color="muted", k=0.55)
    c.curve(f.fn(tau, 0, 5.8, n=200), color="accent")
    c.label(f(S0 + DS / 2, 0), r"\mathrm{d}\theta", pos="below")
    c.label(f(S0 + DS, tau(S0 + DS)), r"\tau\,\mathrm{d}\theta", pos="above right")
    c.text((1.75, 1.55), "(b)", pos="right")
