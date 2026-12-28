"""Q2, Chapter 4, fig:qho-costs. The two parts of the energy of a wave of the width s in the oscillator, by
eq:qho-floor: motion (dashed) and spring (dotted), and their sum (solid).
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph


def motion(s):
    return 1 / (8 * s * s)


def spring(s):
    return s * s / 2


BEST = 2 ** -0.5
assert abs(motion(BEST) - 0.25) < 1e-12 and abs(spring(BEST) - 0.25) < 1e-12
assert all(motion(s / 100) + spring(s / 100) >= 0.5 for s in range(5, 300))
ALT = ("Three curves against the width s from 0 to 2 lengths x 0, with the energy from 0 to 2 in units of h bar "
       "omega. The dashed curve, motion, falls steeply from the upper left towards zero. The dotted curve, the "
       "spring, rises from zero as a parabola to 2 at the right. The solid sum has a round valley with its lowest "
       "point, marked by a dot, at 0.71 and 0.5. There the other two curves cross at 0.25.")


@figure("q2-04-costs", size=(WIDE, 2.4), alt=ALT)
def costs(c):
    g = ph.Frame(c, (0, 2), (0, 2), box=(0, 0, 8.0, 3.7))
    g.axes("s/x_0", r"E/\hbar\omega", "", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1, 1.5, 2],
           over=(0.15, 0.12))
    for f, look in ((motion, {"color": "ink", "dash": "dashed"}), (spring, {"color": "ink", "dash": "dotted"}),
                    (lambda s: motion(s) + spring(s), {"color": "accent"})):
        xs = [i / 200 for i in range(1, 401) if f(i / 200) <= 2]
        g.curve((xs, [f(x) for x in xs]), **look)
    c.point(g(BEST, 0.5), color="accent", r=2.8)
