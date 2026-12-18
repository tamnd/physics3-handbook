"""E1, Chapter 1, fig:chg-conductor-insulator. A metal and an insulator at the scale of atoms.

(a) A metal: a grid of fixed positive ions with free electrons among them. Three extra electrons, put on the left end,
spread over the whole surface (they end at the edges, far from each other). (b) An insulator: a grid of neutral
molecules, each with its electron cloud bound to it. Three extra electrons put on the left end stay there.
"""

import math
import random

from _e1_01 import NEG, POS, sign

from phb.figlib import FULL, figure, style, tint

COLS, ROWS = 6, 3
DX = 0.8
W, H = COLS * DX, ROWS * DX
EXTRA_METAL = [(0.0, H / 2), (W * 0.62, H), (W * 0.62, 0.0)]


def _electrons():
    rnd = random.Random(7)
    ions = [((i + 0.5) * DX, (j + 0.5) * DX) for i in range(COLS) for j in range(ROWS)]
    out = []
    while len(out) < len(ions):
        p = (rnd.uniform(0.15, W - 0.15), rnd.uniform(0.15, H - 0.15))
        if all(math.dist(p, q) > 0.32 for q in ions) and all(math.dist(p, q) > 0.3 for q in out) and \
                all(math.dist(p, q) > 0.4 for q in EXTRA_METAL):
            out.append(p)
    return out


ELECTRONS = _electrons()
assert len(ELECTRONS) == COLS * ROWS      # a neutral metal: one free electron for each ion of charge +e


def slab(c):
    c.rounded_rect(0, 0, W, H, 0.12, color="ink", width=style.VECTOR, fill=tint("muted", 0.93))


def extra(c, pts):
    """The extra electrons: minus signs in a ring, larger than the free electrons."""
    for p in pts:
        c.circle(p, 0.15, color=NEG, width=style.VECTOR, fill="white")
        sign(c, p, -1, size="scriptsize")


def metal(c):
    slab(c)
    for i in range(COLS):
        for j in range(ROWS):
            p = ((i + 0.5) * DX, (j + 0.5) * DX)
            c.circle(p, 0.17, color=POS, width=style.CTRL, fill=tint(POS, 0.75))
            sign(c, p, 1, size="scriptsize")
    # the free electrons, one for each ion, at random places away from the ions and from each other
    for p in ELECTRONS:
        c.point(p, color=NEG, r=1.5)
    ion = ((COLS - 0.5) * DX, (ROWS - 0.5) * DX)
    c.segment((ion[0], H + 0.42), (ion[0], ion[1] + 0.2), color="muted", width=style.CONSTR)
    c.text((ion[0], H + 0.4), "ion", pos="above", size="footnotesize")
    e = min(ELECTRONS, key=lambda q: abs(q[0] - W * 0.8) + q[1])
    c.segment((e[0], -0.42), e, color="muted", width=style.CONSTR)
    c.text((e[0], -0.4), "free electron", pos="below", size="footnotesize")
    # the three extra electrons on the surface, spread far apart
    extra(c, EXTRA_METAL)
    c.text((-0.25, H + 0.55), "extra electrons spread out", pos="right", size="footnotesize")


def insulator(c):
    slab(c)
    for i in range(COLS):
        for j in range(ROWS):
            p = ((i + 0.5) * DX, (j + 0.5) * DX)
            c.circle(p, 0.31, color="muted", width=style.CTRL, fill=tint(NEG, 0.85))
            c.circle(p, 0.1, color=POS, width=style.CTRL, fill=tint(POS, 0.6))
    extra(c, [(0.0, H / 2), (0.0, H / 2 + 0.55), (0.0, H / 2 - 0.55)])
    m = ((COLS - 0.5) * DX, (ROWS - 0.5) * DX)
    c.segment((m[0], H + 0.42), (m[0], m[1] + 0.33), color="muted", width=style.CONSTR)
    c.text((m[0], H + 0.4), "molecule", pos="above", size="footnotesize")
    c.path([(0, -0.9), (0, -0.9)], color=None)
    c.text((-0.25, H + 0.55), "extra electrons stay", pos="right", size="footnotesize")


ALT = ("Two panels at the scale of atoms. In the first, a metal: a square grid of positive ions with free electrons "
       "spread among them, and three extra electrons added on the left end that spread to the whole surface. In the "
       "second, an insulator: a grid of neutral molecules, each with its electrons bound to it, and three extra "
       "electrons added on the left end that stay there.")


@figure("e1-01-conductor-insulator", size=(FULL, 2.1), panels=2, alt=ALT)
def conductor_insulator(a, b):
    metal(a)
    a.caption = "metal"
    insulator(b)
    b.caption = "insulator"
