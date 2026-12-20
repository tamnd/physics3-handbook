"""E1, Chapter 11, fig:lac-transformer. An ideal transformer: a closed iron core, a primary coil of N_1 turns on the
left leg, joined to a source of alternating voltage V_1, and a secondary coil of N_2 turns on the right leg, joined to a
load. The core guides the flux Phi_1 of the primary round its loop, so the same flux passes through each turn of both
coils."""

import math

from _e1_11 import core

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

W, H, T = 3.6, 2.4, 0.5

ALT = ("A square iron core with a window in the middle. A coil of N 1 turns is wound on the left leg and joined to a "
       "source of alternating voltage V 1. A coil of N 2 turns is wound on the right leg and joined to a load "
       "resistor, with the voltage V 2. A dashed loop with an arrow inside the core shows the flux.")


def winding(c, x0, x1, y0, y1, n):
    """n turns across a leg from x0 to x1, from y0 up to y1: the front half of each turn as a slanted line."""
    for k in range(n):
        y = y0 + (y1 - y0) * (k + 0.5) / n
        c.segment((x0 - 0.08, y - 0.05), (x1 + 0.08, y + 0.05), color="ink", width=style.VECTOR)


@figure("e1-11-transformer", size=(WIDE, 2.3), alt=ALT)
def transformer(c):
    core(c, 0, 0, W, H)
    c.region([(T, T), (W - T, T), (W - T, H - T), (T, H - T)], color="white", k=0.0, edge="muted",
             width=style.CONSTR)
    m = T / 2
    c.path([(m, m), (W - m, m), (W - m, H - m), (m, H - m)], color="accent", width=style.VECTOR, dash="dashed",
           closed=True)
    c.arrow((W / 2 - 0.1, H - m), (W / 2 + 0.1, H - m), color="accent")
    c.label((W / 2, H - m), r"\Phi_1", pos="above", color="accent")
    winding(c, 0, T, 0.55, 1.85, 6)
    winding(c, W - T, W, 0.45, 1.95, 9)
    # the source on the left
    ph.wire(c, [(-0.08, 0.6), (-0.9, 0.6)])
    ph.wire(c, [(-0.08, 1.8), (-0.9, 1.8)])
    ph.wire(c, [(-0.9, 1.8), (-0.9, 1.45)])
    ph.wire(c, [(-0.9, 0.95), (-0.9, 0.6)])
    c.circle((-0.9, 1.2), 0.25, color="ink", width=style.VECTOR)
    c.path([(-1.05 + 0.3 * t / 40, 1.2 + 0.1 * math.sin(2 * math.pi * t / 40)) for t in range(41)], color="ink",
           width=style.CTRL)
    c.label((-1.15, 1.2), "V_1", pos="left")
    c.label((-0.45, 1.8), "N_1", pos="above")
    # the load on the right
    ph.wire(c, [(W + 0.08, 0.5), (W + 0.9, 0.5)])
    ph.wire(c, [(W + 0.08, 1.9), (W + 0.9, 1.9)])
    ph.resistor(c, (W + 0.9, 1.9), (W + 0.9, 0.5), None, size=0.7)
    c.label((W + 1.1, 1.2), "V_2", pos="right")
    c.label((W + 0.45, 1.9), "N_2", pos="above")
