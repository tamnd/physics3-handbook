"""M1, Chapter 6, fig:braking-fbd. (a) A car that brakes on a flat road, moving to the right. (b) Its free-body
diagram as a point: weight, normal force of the road and friction against the motion. F_N = F_g; the friction is
drawn as mu F_N with mu = 0.7."""

from _m1_06 import dot, force, ground

from phb.figlib import FULL, figure, style

ALT = ("Left: the side view of a car on a flat road with an arrow v to the right. Right: a dot with three forces: the "
       "normal force up, the weight down, of the same length, and the friction to the left, about two thirds as long.")


def car(c, x, y):
    body = [(x, y + 0.25), (x + 2.6, y + 0.25), (x + 2.6, y + 0.75), (x + 2.0, y + 0.8), (x + 1.6, y + 1.2),
            (x + 0.6, y + 1.2), (x + 0.25, y + 0.8), (x, y + 0.75)]
    c.polygon(body, fill="white", color="ink", width=style.VECTOR)
    for wx in (x + 0.55, x + 2.05):
        c.circle((wx, y + 0.25), 0.25, color="ink", width=style.VECTOR, fill="white")


@figure("m1-06-braking-fbd", size=(FULL, 1.8), alt=ALT)
def brake(c):
    ground(c, -0.3, 4.6, 0.0)
    car(c, 0.6, 0.0)
    c.arrow((1.3, 1.6), (2.8, 1.6), label=r"\mathbf{v}", pos="right")
    c.text((-0.3, 2.0), "(a)", pos="right")
    o = (7.2, 0.6)
    dot(c, o)
    force(c, o, (0, 1.0), r"\mathbf{F}_N", pos="above")
    force(c, o, (0, -1.0), r"\mathbf{F}_g", pos="below")
    force(c, o, (-0.7, 0), r"\mathbf{F}_f", pos="left")
    c.text((5.7, 2.0), "(b)", pos="right")
