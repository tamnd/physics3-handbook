"""M2, Chapter 8, fig:stw-nodes. The standing wave y = 2A cos(k x) cos(w t) at w t = m pi/8, m = 0..8 (t = 0 in
ink, the others grey), with the envelope +-2A cos k x dashed. x in wavelengths from 0 to 2. Nodes (open circles) at
x = 1/4, 3/4, ...; antinodes (filled circles) at x = 0, 1/2, 1, ..., drawn on the envelope."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import antinode, node, rest

K = 2 * np.pi

ALT = ("A standing wave drawn at nine times in half a period, as curves drawn over each other between two dashed "
       "curves that form a chain of loops. At the open circles every curve passes through zero: these are the "
       "nodes. At the filled circles, halfway between, the curves spread widest: these are the antinodes. Two "
       "nodes are half a wavelength apart, and a node is a quarter wavelength from the next antinode.")


@figure("m2-08-nodes", size=(FULL, 2.2), alt=ALT)
def nodes(c):
    xs = np.linspace(0, 2, 601)
    fr = ph.Frame(c, (0, 2), (-3.1, 2.6), box=(0, 0, 9, 3.6))
    rest(c, fr, 0, 2)
    for s in (1, -1):
        fr.curve((xs, s * 2 * np.abs(np.cos(K * xs))), color="muted", width=style.CTRL, dash="dashed")
    for m in range(8, -1, -1):
        y = 2 * np.cos(K * xs) * np.cos(m * np.pi / 8)
        fr.curve((xs, y), color="ink" if m == 0 else "muted", width=style.CURVE if m == 0 else style.CONSTR)
    for xn in (0.25, 0.75, 1.25, 1.75):
        node(c, fr(xn, 0))
    for xa in (0, 0.5, 1, 1.5, 2):
        antinode(c, fr(xa, 2 * abs(np.cos(K * xa))))
    ph.dimension(c, fr(0.75, -2.45), fr(0.25, -2.45), label="\\lambda/2")
    ph.dimension(c, fr(1.0, 2.45), fr(1.25, 2.45), label="\\lambda/4")
    c.arrow(fr(1.25, -2.5), fr(1.25, -0.2), color="mutedtext", width=style.CONSTR)
    c.text(fr(1.25, -2.5), "node", pos="below", size="small")
    c.text(fr(0.5, 2) + (0, 0.1), "antinode", pos="above", size="small")
