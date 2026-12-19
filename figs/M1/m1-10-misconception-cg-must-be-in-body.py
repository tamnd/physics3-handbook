"""M1, Chapter 10, fig:misconception-cg-must-be-in-body and mis:cg-inside-body. Two forks stuck into a cork, with a
toothpick through the cork that rests on the rim of a glass; the handles of the forks hang down outside the glass.
The centre of gravity of the toy lies below the point of support, in the air. (a) At rest it is right below the
point of support. (b) Tilted by 15 degrees about the point of support, the centre of gravity rises and moves to the
side, and its weight turns the toy back. The masses are a model: cork and toothpick 4 g at the cork, each fork 40 g at
0.65 of the way from its tines to the end of its handle."""

import math

from _m1_10 import WEIGHT, add, cg_mark, force, ground, mul, rot

from phb.figlib import FULL, figure, style, tint

# the toy in its own frame, with the point of support (the tip of the toothpick on the rim) at the origin
CORK = (0.35, 0.0)
HANDLES = [((0.30, -0.05), (-0.20, -1.30)), ((0.40, -0.05), (-0.18, -1.20))]   # tine end and handle end of each fork
AT = 0.65    # the centre of mass of a fork, as a fraction of the way from its tines to the end of its handle
M_CORK, M_FORK = 4.0, 40.0


def cg_toy():
    pts = [(CORK, M_CORK)] + [(add(a, mul(AT, add(b, mul(-1, a)))), M_FORK) for a, b in HANDLES]
    m = sum(w for _, w in pts)
    return (sum(p[0] * w for p, w in pts) / m, sum(p[1] * w for p, w in pts) / m)


CG = cg_toy()
assert abs(CG[0]) < 0.02 and CG[1] < -0.4        # right below the point of support, well below it
TILT = 15.0
CG_T = rot(CG, TILT)
assert CG_T[1] > CG[1] and CG_T[0] > 0.15           # it rises, and it moves to the side

ALT = ("Two side views of a glass on a table. On the rim of the glass rests the tip of a toothpick. The toothpick "
       "goes out through a cork, and two forks are stuck into the cork, with their handles hanging down and back "
       "toward the outside of the glass. The centre of gravity of the toy is marked in the air below the rim, "
       "between the handles and the glass. (a) At rest, the centre of gravity is right below the tip of the "
       "toothpick. (b) The toy is tilted. The centre of gravity has moved up and to the side, and its weight, an "
       "arrow down, turns the toy back, as a curved arrow shows.")


def glass(c, x0):
    c.polygon([(x0 - 0.9, 0.0), (x0 - 0.2, 0.0), (x0 + 0.1, 1.6), (x0 - 1.1, 1.6)], fill=tint("ink", 0.94), color="ink",
              width=style.VECTOR)
    return (x0 + 0.1, 1.6)


def toy(c, rim, deg):
    def at(p):
        return add(rim, rot(p, deg))
    c.segment(at((0, 0)), at((0.75, 0.0)), color="ink", width=style.CTRL)
    c.polygon([at(p) for p in ((0.45, -0.09), (0.65, -0.09), (0.65, 0.09), (0.45, 0.09))], fill=tint("ink", 0.6),
              color="ink", width=style.CTRL)
    for a, b in HANDLES:
        c.segment(at(a), at(b), color="ink", width=2.0)
        c.segment(at(add(a, (0.0, 0.0))), at(add(a, (0.12, 0.08))), color="ink", width=style.CTRL)
    g = at(CG)
    cg_mark(c, g, r=0.06)
    return g


@figure("m1-10-misconception-cg-must-be-in-body", size=(FULL, 2.5), alt=ALT)
def forks(c):
    for i, deg in enumerate((0.0, TILT)):
        x0 = i * 3.0
        ground(c, x0 - 1.3, x0 + 1.4, 0.0, step=0.2, depth=0.12)
        rim = glass(c, x0)
        g = toy(c, rim, deg)
        c.segment(rim, (rim[0], g[1] - 0.1), color="muted", width=style.CONSTR, dash="dotted")
        if deg:
            force(c, g, (0, -0.5), "mg", color=WEIGHT, pos="right")
            c.arc(rim, 0.45, 285, 325, color="ink", width=style.VECTOR, arrow="<-")
        c.text((x0 - 0.2, -0.35), "(a) at rest" if i == 0 else "(b) tilted", pos="center")
