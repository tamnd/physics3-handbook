"""B1, Chapter 6, fig:cok-lab-speed, Section 6 (the lab). Simulated readings, not measurements: five distances
between melted spots, drawn from lambda / 2 = 6.12 cm with a gaussian error of 4 mm (seed 6) and rounded to the
millimetre, as printed in the text. v = 2 l f with f = 2.45 GHz. The mean 2.97e8 m/s, its uncertainty of 4.1 percent
(the standard error, 3.6 percent, and the band 2450 +- 50 MHz, 2.0 percent, added in squares) and the speed of light
(dashed)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

F = 2.45e9
ELL = [6.3, 5.4, 5.8, 6.1, 6.7]                       # cm, simulated
V = [2 * l / 100 * F / 1e8 for l in ELL]
assert [round(v, 2) for v in V] == [3.09, 2.65, 2.84, 2.99, 3.28]
MEAN_L = sum(ELL) / 5
SD_L = math.sqrt(sum((l - MEAN_L) ** 2 for l in ELL) / 4)
SE_L = SD_L / math.sqrt(5)
assert (round(MEAN_L, 2), round(SD_L, 2), round(SE_L, 2)) == (6.06, 0.49, 0.22)
VM = 2 * MEAN_L / 100 * F / 1e8
REL = math.hypot(3.6, 2.0) / 100
assert round(VM, 2) == 2.97 and round(100 * REL, 1) == 4.1 and round(VM * REL, 2) == 0.12
C = 2.99792458

ALT = ("A graph of simulated readings: the speed v in units of 10 to the 8 metres per second, from 2.4 to 3.4, "
       "against the number of the bar, 1 to 5. Five dots at 3.09, 2.65, 2.84, 2.99 and 3.28. A solid line at the "
       "mean 2.97 lies inside a shaded band from 2.85 to 3.09, and a dashed line at 3.00, the speed of light, lies "
       "inside the band.")


@figure("b1-06-lab-speed", size=(4.0, 2.3), aspect="auto", alt=ALT)
def lab_speed(c):
    ph.plot_frame(c, 0, 6, 2.4, 3.4, x=r"\text{bar}", y="v", yunit=r"10^{8}\,\mathrm{m/s}", xticks=[1, 2, 3, 4, 5],
                  yticks=[2.4, 2.6, 2.8, 3.0, 3.2, 3.4])
    lo, hi = VM - 0.12, VM + 0.12
    c.region([(0.4, lo), (5.6, lo), (5.6, hi), (0.4, hi)], color="accent", k=0.8)
    c.segment((0.4, VM), (5.6, VM), color="accent", width=0.8)
    c.segment((0.4, C), (5.6, C), color="ink", width=0.6, dash="dashed")
    for k, v in enumerate(V):
        c.point((k + 1, v), color="accent", r=1.9)
    c.label((5.6, VM), r"\text{mean}", pos="below right", size="footnotesize", color="accent")
    c.label((5.6, C), r"\text{light}", pos="above right", size="footnotesize")
