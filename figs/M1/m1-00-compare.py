"""M1, front matter, fig:m1-compare. How a lab result is compared with an accepted value.

Three example results of g from a phone pendulum in Hanoi, each with its standard uncertainty u, against the
normal gravity at the latitude of Hanoi (21.03 degrees, the WGS 84 formula of fig:m1-g-latitude). The program
computes the distance of each result from the accepted value in units of its u.
"""

import math

from phb.figlib import FULL, figure, tint

GE, K, E2 = 9.7803253359, 0.00193185265241, 0.00669437999013
s2 = math.sin(math.radians(21.03)) ** 2
G_HANOI = GE * (1 + K * s2) / math.sqrt(1 - E2 * s2)
assert abs(G_HANOI - 9.7870) < 1e-4

RESULTS = [("A", 9.79, 0.02), ("B", 9.812, 0.004), ("C", 9.7, 0.2)]
Z = [abs(v - G_HANOI) / u for _, v, u in RESULTS]
assert Z[0] < 1 and 6 < Z[1] < 7 and Z[2] < 1
WORDS = ["A: 9.79(2), within 1 u: agrees", "B: 9.812(4), 6 u away: look for an error",
         "C: 9.7(2), agrees, but tells little"]

ALT = ("Three horizontal error bars against a vertical line at 9.787 metres per second squared, the accepted value "
       "for Hanoi. Bar A, 9.79 plus or minus 0.02, crosses the line. Bar B, 9.812 plus or minus 0.004, is short and "
       "lies to the right of the line, six of its uncertainties away. Bar C, 9.7 plus or minus 0.2, is long and "
       "crosses the line.")

SX, X0 = 40.0, 9.45   # canvas units: 0.025 m/s² is 1


@figure("m1-00-compare", size=(FULL, 1.9), aspect="auto", alt=ALT)
def compare(c):
    X = lambda v: (v - X0) * SX
    c.arrow((X(9.45), 0), (X(9.97), 0), width=0.6)
    c.label((X(9.97), 0), r"g / (\mathrm{m/s^2})", pos="right")
    for v in (9.5, 9.6, 9.7, 9.8, 9.9):
        c.tick((X(v), 0), length=3.0)
        c.label((X(v), 0), f"{v:.1f}", pos="below", math=False, size="small")
    c.segment((X(G_HANOI), 0), (X(G_HANOI), 3.6), color="accent", width=0.9)
    c.text((X(G_HANOI), 3.6), "accepted value for Hanoi", pos="above", color="accent", size="small")
    for i, ((_, v, u), words) in enumerate(zip(RESULTS, WORDS)):
        y = 2.8 - i
        c.segment((X(v - u), y), (X(v + u), y), color="ink", width=0.8)
        c.tick((X(v - u), y), length=4.0)
        c.tick((X(v + u), y), length=4.0)
        c.point((X(v), y), color="ink", r=2.0)
        c.text((X(9.955), y), words, pos="right", size="small")
    c.view(X(9.45), X(9.95) + 9.5, -0.9, 4.2)
