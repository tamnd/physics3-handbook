"""A1, Chapter 7, fig:str-shell. The forces on a small block of gas in a star, in hydrostatic equilibrium
(eq:str-hydrostatic): the pressure below pushes it out, the pressure above pushes it in, and the gravity of the mass
m(r) inside the radius r pulls it in. Not to scale.

The program checks the balance of the drawing's lengths: the arrow of the pressure below equals the sum of the
arrows of the pressure above and of the weight.
"""

import math

from phb.figlib import WIDE, figure, style

from _a1_07 import not_to_scale

RS = 2.6                          # the radius of the star in the drawing
RB = 1.6                          # the radius of the inner face of the block
H, W = 0.36, 0.5                  # the height and the width of the block
UP, DOWN = 0.75, 0.45             # the arrows of the pressure below and above
WEIGHT = UP - DOWN
assert math.isclose(UP, DOWN + WEIGHT)

ALT = ("A quarter of a star with its centre at the lower left. A small block of gas sits at the radius r, with its "
       "top a little farther out than its bottom. An arrow from below pushes the block outward, labelled P of r times "
       "A. A shorter arrow from above pushes it inward, labelled P of r plus d r times A. A third arrow from its centre "
       "points to the centre of the star, labelled with its weight. The sphere inside r is shaded and holds the mass "
       "m of r.")


@figure("a1-07-shell", size=(WIDE, 2.6), alt=ALT)
def shell(c):
    star = [(RS * math.cos(math.radians(a)), RS * math.sin(math.radians(a))) for a in range(0, 91, 3)]
    c.path([(0, 0)] + star, color="muted", width=style.CTRL, closed=True, fill="accent!8")
    inner = [(RB * math.cos(math.radians(a)), RB * math.sin(math.radians(a))) for a in range(0, 91, 3)]
    c.path([(0, 0)] + inner, color="accent", width=style.CTRL, closed=True, fill="accent!22", dash="dashed")
    c.label((0.55 * math.cos(math.radians(60)), 0.55 * math.sin(math.radians(60))), r"m(r)", pos="center")
    # the radius r, along a line at 15 degrees
    rr = (RB * math.cos(math.radians(15)), RB * math.sin(math.radians(15)))
    c.path([(0, 0), rr], color="ink", width=style.CTRL, dash="dashed")
    c.label((0.8 * rr[0], 0.8 * rr[1]), "r", pos=105, gap=2.0)
    # the block, on the line at 45 degrees, from r to r + dr
    ang = math.radians(45)
    u = (math.cos(ang), math.sin(ang))
    v = (-u[1], u[0])

    def p(s: float, t: float) -> tuple[float, float]:
        return (u[0] * s + v[0] * t, u[1] * s + v[1] * t)

    c.path([p(RB, -W / 2), p(RB + H, -W / 2), p(RB + H, W / 2), p(RB, W / 2)],
           color="ink", width=style.VECTOR, closed=True, fill="muted!40")
    c.label(p(RB + H / 2, W / 2), r"\mathrm{d}r", pos=135, gap=2.0)
    # the pressure below pushes out, the pressure above pushes in, the weight pulls in
    c.arrow(p(RB - UP, -W / 4), p(RB, -W / 4), color="accent", width=style.VECTOR)
    c.label(p(RB - UP / 2, -W / 4), r"P(r)\,A", pos=-45, color="accent", gap=2.0, halo=True)
    c.arrow(p(RB + H + DOWN, -W / 4), p(RB + H, -W / 4), color="accent", width=style.VECTOR)
    c.label(p(RB + H + DOWN / 2, -W / 4), r"P(r + \mathrm{d}r)\,A", pos=-45, color="accent", gap=2.0, halo=True)
    tip = p(RB + H / 2 - WEIGHT - 0.25, W / 4)
    c.arrow(p(RB + H / 2, W / 4), tip, color="ink", width=style.VECTOR)
    c.label(tip, r"\frac{G\,m(r)\,\rho A\,\mathrm{d}r}{r^2}", pos="left", gap=3.0, halo=True)
    not_to_scale(c, (RS, 0), pos="below left")
