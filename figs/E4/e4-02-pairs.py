"""E4, Chapter 2, fig:mpl-pairs. Four arrangements of two equal dipoles at the distance r.

The energy of eq:mpl-two-dipoles, U = (p1 . p2 - 3 (p1 . rhat)(p2 . rhat)) / r^3 in units of p^2 / 4 pi eps0 r^3,
computed from the two unit vectors and rhat along x: (a) in line, head to tail, -2; (b) in line, head to head, +2;
(c) side by side, the same way, +1; (d) side by side, opposite ways, -1. The force along the line, -dU/dr with the
directions held, is 3U/r: it pulls the two together when U < 0 and pushes them apart when U > 0. The dipoles are
accent arrows 1 unit long with their centres r = 2 units apart; the grey arrows on them are the forces, of length
0.3 |U| units, toward each other or apart. Asserted: the four energies, and the sign of each force.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

R = 2.0
CASES = [((1, 0), (1, 0), -2, "head to tail"), ((1, 0), (-1, 0), 2, "head to head"),
         ((0, 1), (0, 1), 1, "side by side, the same way"), ((0, 1), (0, -1), -1, "side by side, opposite ways")]


def energy(p1, p2):
    p1, p2, rh = np.array(p1, float), np.array(p2, float), np.array([1.0, 0.0])
    return p1 @ p2 - 3 * (p1 @ rh) * (p2 @ rh)


for p1, p2, u, _ in CASES:
    assert abs(energy(p1, p2) - u) < 1e-12
# force on the right dipole along +x: F = -dU/dr = 3U/r > 0 pushes it away
assert [3 * u / R > 0 for *_, u, _ in CASES] == [False, True, True, False]

ALT = ("Four small drawings in two rows, each with two accent arrows, the dipoles, whose centres are a distance r "
       "apart, and a number for their energy. (a) The two arrows point the same way along the line that joins "
       "them, head to tail: minus 2, with grey arrows pulling them together. (b) They point at each other along "
       "the line, head to head: plus 2, with grey arrows pushing them apart. (c) Side by side, both pointing up: "
       "plus 1, pushed apart. (d) Side by side, one up and one down: minus 1, pulled together.")


@figure("e4-02-pairs", size=(WIDE, 2.55), panels=4, cols=2, alt=ALT)
def pairs(*cs):
    for c, (p1, p2, u, name) in zip(cs, CASES):
        c.view(-0.85, R + 0.85, -1.1, 0.95)
        for x0, p in ((0.0, p1), (R, p2)):
            v = 0.5 * np.array(p, float)
            c.arrow(np.array([x0, 0.0]) - v, np.array([x0, 0.0]) + v, color="accent", width=style.CURVE * 1.5)
        inline = p1[1] == 0
        y = 0.3 if inline else 0.0
        for x0, side in ((0.0, -1), (R, 1)):
            d = side * (1 if u > 0 else -1)          # +1: away from the other dipole along x
            x1 = x0 + (0.0 if inline else 0.1 * d)
            c.arrow((x1, y), (x1 + 0.3 * abs(u) * d, y), color="muted", width=style.VECTOR)
        c.segment((0, -0.8), (R, -0.8), color="ink", width=style.CTRL, arrow="<->")
        c.label((R / 2, -0.8), "r", pos="below", size="footnotesize")
        c.label((R / 2, 0.55), f"U = {'+' if u > 0 else '-'}{abs(u)}", pos="above",
                size="footnotesize")
        c.caption = name
