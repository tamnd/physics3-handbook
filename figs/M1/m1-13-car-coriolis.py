"""M1, Chapter 13, fig:car-coriolis. The car of ex:car-coriolis: it drives north at v' = 30 m/s at the latitude 45
degrees. (a) On the road, seen from above: the Coriolis force m a_Cor points east, to the right of the motion, and
the friction of the road, m a_Cor to the west, balances it, so the car keeps a straight line. The arrows are not to
scale: a_Cor = 2 Omega v' sin(lambda) = 3.09e-3 m/s^2, 3.15e-4 of g. (b) On ice, with no friction: the car moves
on a circle to the right, clockwise seen from above, of radius v'^2 / a_Cor = 291 km, drawn to scale in km."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import CORF_45, G, add, box

ALT = ("Two panels seen from above, north up and east to the right. Left: a car on a straight road that runs north, "
       "with its velocity v prime up the page. On the car, the Coriolis force m a Cor points east, to the right, "
       "and the friction of the road, of the same size, points west; a Cor is 3.09 times 10 to the minus 3 metres "
       "per second squared. Right: on ice the car would turn to the right on a circle of radius 291 kilometres, "
       "clockwise, drawn to scale with a bar of 100 kilometres; the straight road is a dashed line along the start "
       "of the circle.")

V = 30.0
A_COR = CORF_45 * V                 # m/s^2, 2 Omega v' sin 45
R_ICE = V ** 2 / A_COR / 1e3        # km
assert abs(A_COR - 3.09e-3) < 0.005e-3 and abs(A_COR / G - 3.15e-4) < 0.005e-4
assert abs(R_ICE - 291) < 0.5


def compass(c, p, s=0.35):
    c.arrow(p, add(p, (0, s)), color="muted", width=style.CTRL)
    c.arrow(p, add(p, (s, 0)), color="muted", width=style.CTRL)
    c.label(add(p, (0, s)), "\\text{N}", pos="above", gap=1.5)
    c.label(add(p, (s, 0)), "\\text{E}", pos="right", gap=1.5)


@figure("m1-13-car-coriolis", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1), alt=ALT)
def car(a, b):
    # (a) the road and the forces on the car
    for x in (-0.6, 0.6):
        a.segment((x, -1.3), (x, 1.5), color="ink", width=style.VECTOR)
    a.segment((0, -1.3), (0, 1.5), color="muted", width=style.CONSTR, dash="dashed")
    a.rounded_rect(-0.2, -0.38, 0.2, 0.38, 0.08, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    a.arrow((0, 0.38), (0, 1.3), color="ink", width=1.2, label="\\mathbf{v}'", pos="right")
    a.arrow((0.2, 0), (1.95, 0), color="accent", width=1.2)
    a.label((1.3, 0), "m a_\\text{Cor}", pos="above", gap=3)
    a.label((1.3, 0), "\\text{Coriolis}", pos="below", gap=3, color="accent")
    a.arrow((-0.2, 0), (-1.95, 0), color="ink", width=1.2)
    a.label((-1.3, 0), "m a_\\text{Cor}", pos="above", gap=3)
    a.label((-1.3, 0), "\\text{friction}", pos="below", gap=3)
    a.label((0, -1.3), f"a_\\text{{Cor}} = {A_COR * 1e3:.2f}\\times 10^{{-3}}\\ \\mathrm{{m/s^2}}", pos="below",
            gap=4)
    compass(a, (1.3, 0.9))
    a.caption = "on the road"
    # (b) on ice: a circle to the right, to scale in km
    k = 1 / 100.0                   # drawing units per km
    r = R_ICE * k
    b.segment((0, -1.7), (0, 3.4), color="muted", width=style.CTRL, dash="dashed")
    b.label((0, 3.4), "\\text{road}", pos="above", gap=2, color="mutedtext")
    b.circle((r, 0), r, color="accent", width=style.CURVE, fill=None)
    for ang in (150, 30, -90):
        t = math.radians(ang)
        p = (r + r * math.cos(t), r * math.sin(t))
        d = (math.sin(t), -math.cos(t))      # clockwise
        b.arrow(add(p, d, -0.01), add(p, d, 0.12), color="accent", width=style.CURVE)
    b.point((r, 0), r=1.8)
    b.arrow((r, 0), (2 * r, 0), color="ink", width=style.CTRL, both=True)
    b.label((1.5 * r, 0), f"{R_ICE:.0f}\\ \\mathrm{{km}}", pos="above", gap=2)
    box(b, -0.18, -0.25, 0.18, 0.25, fill=tint("muted", 0.75), width=style.CTRL)
    b.arrow((0, 0.25), (0, 0.95), color="ink", width=1.0, label="\\mathbf{v}'", pos="left")
    b.segment((-1.4, -2.75), (-0.4, -2.75), color="ink", width=style.VECTOR)
    for x in (-1.4, -0.4):
        b.tick((x, -2.75), (0, 1), length=3)
    b.label((-0.9, -2.75), "100\\ \\mathrm{km}", pos="below", gap=2)
    compass(b, (-1.3, 2.2), s=0.5)
    b.caption = "on ice, with no friction"
