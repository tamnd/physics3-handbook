"""R1, Chapter 5, fig:std-order and der:std-order. The order of two pairs of events, in years and light years.

O is the departure at the origin. E = (5, 3), the explosion of ex:std-star, has s^2 = 9 - 25 = -16: it is in the
elsewhere of O. L = (3, 5) has s^2 = 25 - 9 = 16 and ct > 0: it is in the future of O. The lines ct = beta x through O
are the x' axes of frames at beta = 0.3, 0.6 and 0.8. At x = 5 they pass ct = 1.5, 3 and 4: E lies above the first,
on the second and below the third. At x = 3 they pass ct = 0.9, 1.8 and 2.4, all below L; since |beta| < 1, the line
ct = beta x passes x = 3 below ct = 3 < 5, so L lies above the x' axis of every frame.
"""

from _r1_05 import axes_st, light, ticks_st

from phb.figlib import FULL, figure, style

E, L = (5.0, 3.0), (3.0, 5.0)
BETAS = (0.3, 0.6, 0.8)
R = 6.4
assert E[1] ** 2 - E[0] ** 2 == -16 and L[1] ** 2 - L[0] ** 2 == 16
assert [b * E[0] > E[1] for b in BETAS] == [False, False, True] and abs(0.6 * E[0] - E[1]) < 1e-12
assert all(b * L[0] < L[1] for b in BETAS)

ALT = ("A spacetime diagram of the Earth, with x across from 0 to 6 light years and c t up from 0 to 6 years. A dot "
       "O at the origin, a dot E at x equal to 5 and c t equal to 3, and a dot L at x equal to 3 and c t equal to 5. "
       "A grey dashed ray of light rises from O at 45 degrees, between L above it and E below it. Three straight "
       "lines leave O to the right, labelled 0.3 c, 0.6 c and 0.8 c. The first passes below E, the second passes "
       "through E, and the third passes above E. All three pass below L.")


@figure("r1-05-order", size=(0.8 * FULL, 3.1), alt=ALT)
def order(c):
    c.view(-1.0, 8.6, -0.9, 6.9)
    axes_st(c, -0.8, R, -0.7, 6.3)
    ticks_st(c, xs=(1, 2, 3, 4, 5, 6), ys=(1, 2, 3, 4, 5, 6))
    for b in BETAS:
        c.path([(-0.8, -0.8 * b), (R, R * b)], color="accent", width=style.CURVE)
        c.label((R, R * b), f"{b:g}c", pos="right", color="accent", gap=3)
    light(c, (0.0, 0.0), (6.2, 6.2))
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.label((0.0, 0.0), "O", pos="below left", gap=4)
    c.point(E, color="ink", r=2.4)
    c.label(E, "E", pos="below right", gap=4)
    c.point(L, color="ink", r=2.4)
    c.label(L, "L", pos="above left", gap=4)
