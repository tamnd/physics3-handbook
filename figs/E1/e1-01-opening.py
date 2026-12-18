"""E1, Chapter 1, fig:chg-opening. A rubbed balloon on a wall, cut open.

The balloon carries extra electrons on its rubbed side. The wall has no net charge, but each molecule near the balloon
is stretched along the line to the balloon, its positive end nearer. The stretch is drawn proportional to 1/r^2 from
the centre of the charge on the balloon (capped), so it falls off away from the point of contact. The inset shows one
molecule: the pull on its near positive end is longer than the push on its far negative end.
"""

import math

from _e1_01 import NEG, POS, sign

from phb.figlib import FULL, figure, style, tint

BC, BR = (-1.8, 0.0), 1.75         # the balloon: centre and radius (the wall face is x = 0)
WALL = (0.0, 2.3, -2.6, 2.6)       # x0, x1, y0, y1
Q = (-1.1, 0.0)                     # the centre of the extra charge, on the rubbed side


def stretch(p):
    """The stretch of a molecule at p, from 0 to 1: proportional to 1/r^2 from Q, capped at 1."""
    r = math.dist(p, Q)
    return min(1.0, (1.45 / r) ** 2)


assert stretch((0.35, 0.0)) > 0.99 and stretch((2.05, 2.25)) < 0.25   # near molecules stretch, far ones barely


def molecule(c, p, s, k=1.0, size="tiny"):
    """A molecule at p as two overlapping discs: the nucleus side (positive) pulled towards Q, the electron side
    pushed away, apart by an amount that grows with the stretch s. k scales the drawing."""
    ux, uy = Q[0] - p[0], Q[1] - p[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    d = (0.01 + 0.075 * s) * k
    r = 0.11 * k
    pp = (p[0] + ux * d, p[1] + uy * d)
    pm = (p[0] - ux * d, p[1] - uy * d)
    c.circle(pm, r, color=NEG, width=0.3, fill=tint(NEG, 0.75))
    c.circle(pp, r * 0.8, color=POS, width=0.3, fill=tint(POS, 0.7))
    if size:
        sign(c, (pp[0] + ux * 0.04 * k, pp[1] + uy * 0.04 * k), +1, size)
        sign(c, (pm[0] - ux * 0.05 * k, pm[1] - uy * 0.05 * k), -1, size)


ALT = ("A balloon rubbed on hair rests against a wall. A cut through the balloon and the wall shows extra electrons on "
       "the rubbed side of the balloon. In the wall the molecules near the balloon are stretched, with their positive "
       "ends turned towards the balloon and their negative ends turned away. An inset shows one stretched molecule "
       "with the positive end nearer to the balloon than the negative end.")


@figure("e1-01-opening", size=(FULL, 3.1), alt=ALT)
def opening(c):
    x0, x1, y0, y1 = WALL
    # the wall, cut open
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", k=0.9)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR)
    pick = (0.3, 0.4)
    for i in range(5):
        for j in range(13):
            p = (0.3 + 0.43 * i, -2.4 + 0.4 * j)
            molecule(c, p, stretch(p), size="")
    # the balloon, cut open: a thin rubber shell with extra electrons on the side that touches the wall
    c.circle(BC, BR, color="series2", width=1.6, fill=tint("series2", 0.9))
    knot = (BC[0] - 0.25, BC[1] - BR)
    c.polygon([(knot[0] - 0.12, knot[1] - 0.2), (knot[0] + 0.12, knot[1] - 0.2), (knot[0], knot[1] + 0.02)],
              color="series2", width=style.CTRL, fill=tint("series2", 0.6))
    c.curve([(knot[0], knot[1] - 0.2), (knot[0] + 0.15, knot[1] - 0.45), (knot[0] - 0.1, knot[1] - 0.7),
             (knot[0] + 0.05, y0)], color="muted", width=style.CTRL, smooth=True)
    for a in range(-63, 64, 14):
        t = math.radians(a)
        sign(c, (BC[0] + (BR - 0.2) * math.cos(t), BC[1] + (BR - 0.2) * math.sin(t)), -1, "small")
    c.text((BC[0] - 0.2, BC[1] + 0.25), "balloon", size="small")
    c.text(((x0 + x1) / 2, y1), "wall", pos="above", size="small")
    c.text((BC[0] + 0.8, BC[1] + BR + 0.05), "extra electrons", pos="above", size="footnotesize", color=NEG)
    c.segment((BC[0] + 0.75, BC[1] + BR + 0.05), (BC[0] + 0.88, BC[1] + 1.5), color=NEG, width=style.CONSTR)
    # the inset: one molecule, enlarged
    ix0, ix1, iy0, iy1 = 3.2, 6.9, -1.75, 1.75
    c.rounded_rect(ix0, iy0, ix1, iy1, 0.15, color="ink", width=style.CTRL, fill="white")
    c.segment((pick[0] + 0.1, pick[1] + 0.17), (ix0, iy1), color="muted", width=style.CONSTR, layer=1)
    c.segment((pick[0] + 0.1, pick[1] - 0.17), (ix0, iy0), color="muted", width=style.CONSTR, layer=1)
    c.circle(pick, 0.2, color="ink", width=style.CTRL)
    m = (5.05, 0.08)
    cn = (m[0] + 0.22, m[1])            # the centre of the electron cloud, pushed away from the balloon
    cp = (m[0] - 0.3, m[1])             # the nucleus, pulled towards it
    c.circle(cn, 0.8, color=NEG, width=style.CTRL, fill=tint(NEG, 0.8))
    c.circle(cp, 0.2, color=POS, width=style.CTRL, fill=tint(POS, 0.6))
    sign(c, cp, +1, "small")
    sign(c, (cn[0] + 0.45, cn[1]), -1, "small")
    c.arrow((cp[0] - 0.25, -1.0), (cp[0] - 1.35, -1.0), color="series3", width=style.VECTOR)
    c.arrow((cn[0] + 0.25, -1.0), (cn[0] + 0.85, -1.0), color="series3", width=style.VECTOR)
    c.segment((cp[0], cp[1] - 0.22), (cp[0], -1.05), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((cn[0], cn[1] - 0.82), (cn[0], -1.05), color="muted", width=style.CONSTR, dash="dashed")
    c.text((cp[0] - 0.75, -1.0), "strong pull", pos="below", size="scriptsize")
    c.text((cn[0] + 0.55, -1.0), "weak push", pos="below", size="scriptsize")
    c.text(((ix0 + ix1) / 2, iy1), "one molecule, enlarged", pos="below", size="footnotesize", gap=4)
    c.arrow((ix0 + 1.3, iy1 - 0.65), (ix0 + 0.25, iy1 - 0.65), color="muted", width=style.CTRL)
    c.text((ix0 + 1.3, iy1 - 0.65), "towards the balloon", pos="right", size="scriptsize", color="muted")
