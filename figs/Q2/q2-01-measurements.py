"""Q2, Chapter 1, fig:wfn-measurements. 200 simulated places of a particle in the lowest state of a box 1 nm wide, in 20
bars, with the expected count of each bar and the range from the mean minus to the mean plus one standard deviation.

The places come from the generator lot of _q2_01 with the seed 2013, by rejection; they are not measured data.
Asserted: the mean 0.496 nm and the standard deviation 0.179 nm of the text, and 0.181 nm of the theory.
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import SEED, lot  # noqa: E402

ALT = ("A bar chart of 200 simulated places between 0 and 1 nanometre, in 20 bars. The bars are low at both ends and "
       "highest in the middle, with up to about 20 counts, and scatter around a smooth hill, the expected count. A "
       "dashed line marks the mean, close to 0.5. Below the axis a double arrow reaches from 0.32 to 0.68.")
DRAW, PLACES = lot(SEED), []
for _ in range(5):
    DRAW()
while len(PLACES) < 200:
    x = DRAW()
    if DRAW() < math.sin(math.pi * x) ** 2:
        PLACES.append(x)
MEAN = sum(PLACES) / 200
SD = math.sqrt(sum((x - MEAN) ** 2 for x in PLACES) / 200)
DX = math.sqrt(1 / 12 - 1 / (2 * math.pi ** 2))
assert (f"{MEAN:.3f}", f"{SD:.3f}", f"{DX:.3f}", f"{PLACES[3]:.2f}") == ("0.496", "0.179", "0.181", "0.29")
COUNT = [sum(int(20 * x) == k for x in PLACES) for k in range(20)]


@figure("q2-01-measurements", size=(FULL, 2.6), alt=ALT)
def measurements(c):
    g = ph.Frame(c, (0, 1), (0, 25), box=(0, 0, 9.6, 3.4))
    for k, n in enumerate(COUNT):
        if n:
            c.polygon([g(k / 20, 0), g(k / 20, n), g((k + 1) / 20, n), g((k + 1) / 20, 0)], fill="series1!30",
                      color="white", width=style.CONSTR)
    g.curve(lambda x: 200 / 20 * 2 * math.sin(math.pi * x) ** 2, n=201, color="series2", width=style.VECTOR)
    c.segment(g(MEAN, 0), g(MEAN, 24.5), color="ink", dash="dashed")
    c.text(g(MEAN, 24), "mean of the 200 results", pos="right", size="footnotesize", gap=4)
    g.axes("x", "n", "nm", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 5, 10, 15, 20], over=(0.05, 0.1))
    y = -1.35
    p, q = (g(0.5 - DX, 0)[0], y), (g(0.5 + DX, 0)[0], y)
    c.arrow((g(0.5, 0)[0], y), p, color="accent")
    c.arrow((g(0.5, 0)[0], y), q, color="accent")
    c.label(q, r"\langle x \rangle \pm \Delta x", pos="right", color="accent", gap=4)
