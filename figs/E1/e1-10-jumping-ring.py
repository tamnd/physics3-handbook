"""E1, Chapter 10, fig:far-jumping-ring. The jumping ring (Elihu Thomson's demonstration), not to scale.

A coil sits at the foot of a long upright iron core and joins an AC supply through a switch. (a) When the switch
closes, the field of the coil through an aluminium ring on the core grows; the induced current in the ring flows
against the current in the coil (the arrows on the near halves point opposite ways), and opposite currents repel, so
the ring jumps up (the dashed outline is where it sat). (b) A ring with a cut carries no current round, and it stays
on the coil.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph
from _e1_10 import ring_points

CW = 0.17                   # the half width of the iron core
CORE = (0.0, 2.75)          # its foot and its top
RC, TILT = 0.48, 0.28       # the radius of the turns of the coil
TURNS = [0.3 + 0.12 * k for k in range(6)]      # the heights of the turns
RR = 0.3                    # the radius of the ring
REST = TURNS[-1] + 0.2      # the height of the ring at rest on the coil
JUMP = 2.05                 # its height in the jump
SX = 1.35                   # the vertical wire of the supply

ALT = ("Two panels. In each, a tall iron core stands upright with a coil round its foot. The coil joins an AC supply "
       "through a closed switch. In the first panel an aluminium ring has jumped up the core from its place on the "
       "coil, and an arrow points up. Current arrows show the current in the ring going round the opposite way to "
       "the current in the coil. In the second panel a ring with a cut sits on the coil and stays there.")


def turn(c, y, r, color="ink", width=style.CURVE, gap=None, hide=CW):
    """One loop round the core at the height y: the near half solid, the far half thin where the core does not
    hide it. gap is a half width (in the parameter t) of a cut at the front."""
    t, pts, depth = ring_points((0, y), r, "y", TILT)
    near = depth >= 0
    if gap:
        cut = np.abs(t - 0.5 * math.pi) < gap
        for piece in (near & ~cut & (t < 0.5 * math.pi), near & ~cut & (t > 0.5 * math.pi)):
            c.path(pts[piece], color=color, width=width)
    else:
        c.path(pts[near], color=color, width=width)
    for side in (1, -1):
        far = (~near) & (side * pts[:, 0] > hide)
        c.path(pts[far], color="muted", width=style.CONSTR)


def current_on(c, y, r, sense, label, at, pos, where=None, gap=3):
    """The arrow of a current on the near half of a loop round the core: sense +1 goes round counterclockwise seen
    from above, so on the near half it points to the right. The label goes at `where`, or at the arrow."""
    t, pts, _ = ring_points((0, y), r, "y", TILT)
    i = int(np.argmin(np.abs(t - at)))
    seg = pts[i - 7:i + 8]                   # x = r cos t falls as t grows: this piece points to the left
    if sense > 0:
        seg = seg[::-1]                      # counterclockwise from above: x grows on the near half
    c.path(seg, color="ink", width=style.VECTOR, arrow="->")
    c.label(seg[len(seg) // 2] if where is None else where, label, pos=pos, color="ink", gap=gap)


def ac_source(c, p, q, size=0.22):
    """An AC supply from p to q: a circle with one period of a sine wave in it."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = 0.5 * (p + q)
    u = (q - p) / np.linalg.norm(q - p)
    c.path([p, m - size * u], color="ink", width=style.VECTOR)
    c.path([m + size * u, q], color="ink", width=style.VECTOR)
    c.circle(m, size, color="ink", width=style.VECTOR, fill="white")
    s = np.linspace(-1, 1, 40)
    c.path(np.stack([m[0] + 0.6 * size * s, m[1] + 0.35 * size * np.sin(math.pi * s)], axis=1), color="ink",
           width=style.VECTOR)


def setup(c, closed=True):
    """The core, the coil and the circuit of the supply."""
    c.path([(-CW, CORE[0]), (CW, CORE[0]), (CW, CORE[1]), (-CW, CORE[1])], color="ink", width=style.VECTOR,
           closed=True, fill=tint("muted", 0.75))
    for y in TURNS:
        turn(c, y, RC)
    ylo, yhi = TURNS[0], TURNS[-1]
    ph.wire(c, [(RC, yhi), (SX, yhi), (SX, 0.75)])
    ph.switch(c, (SX, 0.75), (SX, 0.2), closed=closed, size=0.4)
    ph.wire(c, [(SX, 0.2), (SX, -0.2)])
    ph.wire(c, [(RC, ylo), (RC + 0.2, ylo), (RC + 0.2, -0.2)])
    ac_source(c, (RC + 0.2, -0.2), (SX, -0.2))


@figure("e1-10-jumping-ring", size=(WIDE, 2.9), panels=2, alt=ALT)
def jumping_ring(a, b):
    setup(a)
    current_on(a, TURNS[0], RC, +1, "I", 0.5 * math.pi - 0.5, "below", gap=4)
    t, pts, _ = ring_points((0, REST), RR, "y", TILT)
    a.path(pts, color="muted", width=style.CONSTR, dash="dashed")
    turn(a, JUMP, RR, width=1.6)
    current_on(a, JUMP, RR, -1, r"I_\mathrm{ring}", 0.5 * math.pi, "right", where=(RR, JUMP))
    a.arrow((-0.55, JUMP - 0.3), (-0.55, JUMP + 0.4), color="ink", width=style.VECTOR)
    a.text((CW, CORE[1] - 0.15), "iron core", pos="right", gap=4)
    a.text((-RC, TURNS[3]), "coil", pos="left", gap=4)
    a.caption = "aluminium ring"

    setup(b)
    turn(b, REST, RR, width=1.6, gap=0.12)
    b.caption = "cut ring"
