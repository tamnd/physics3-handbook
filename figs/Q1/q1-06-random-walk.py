"""Q1, Chapter 6, fig:rth-random-walk. A simulation, seeded so that it is the same at every render: eight alpha
particles of 7.7 MeV cross a gold foil of 0.4 micrometres made of Thomson atoms, N = 1883 atoms
(eq:rth-atoms-crossed). Each atom turns a particle by eq:rth-thomson-deflection with u = b^2/R^2 even on [0, 1] and a
random direction around the beam; the plot shows one component of the angle. The dashed curves are
+-theta_0/sqrt(2) sqrt(n/N), with theta_0 of eq:rth-thomson-width."""

import math
import random
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import N_CROSS, theta_max  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the angle of the alpha particle in degrees, from minus 0.4 to 0.4, against the number of atoms "
       "crossed, from 0 to 1883. Eight jagged paths start at zero on the left and wander up and down; at the right "
       "end they are spread between about minus 0.2 and 0.2 degrees. Two dashed curves, symmetric about zero, start "
       "at zero and widen as the square root of the number of atoms, reaching plus and minus 0.13 degrees at the "
       "right end.")

N = round(N_CROSS)
TM = math.degrees(theta_max(7.7))
RMS = math.sqrt(2 / 3 * N) * TM / math.sqrt(2)          # degrees, one component after N atoms


def walks(seed: int = 3, k: int = 8) -> list:
    rnd, out = random.Random(seed), []
    for _ in range(k):
        a, w = 0.0, [0.0]
        for _ in range(N):
            u, phi = rnd.random(), rnd.uniform(0, 2 * math.pi)
            a += 2 * TM * math.sqrt(u * (1 - u)) * math.cos(phi)
            w.append(a)
        out.append(w)
    return out


W = walks()
assert N == 1883 and f"{RMS:.3f}" == "0.133"
assert max(abs(x) for w in W for x in w) < 0.4 and -0.21 < min(w[-1] for w in W) and max(w[-1] for w in W) < 0.24


@figure("q1-06-random-walk", size=(FULL, 2.6), alt=ALT)
def random_walk(c):
    g = ph.Frame(c, (0, N), (-0.4, 0.4), box=(0, 0, 6.4, 3.0))
    g.axes("N", r"\mathrm{angle}\;(^\circ)", xticks=[0, 500, 1000, 1500, N], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
           xticklabels=["0", "500", "1000", "1500", "1883"], xat=-0.4)
    for w in W:
        g.curve((list(range(0, N + 1, 3)), w[::3]), color="accent", width=0.5)
    for s in (-1, 1):
        g.curve(lambda n, s=s: s * RMS * math.sqrt(n / N), 0, N, color="ink", width=style.VECTOR, dash="dashed")
