"""A1, Chapter 1, fig:sky-exr-lab-hcmc. The ten readings of the reader in Ho Chi Minh City of exr:sky-lab-hcmc, in
order, with their mean.

The readings are those of the exercise: 11.4, 11.9, 11.2, 11.6, 12.1, 11.5, 11.8, 11.3, 11.7 and 11.6 degrees. The
program checks the numbers of the solution: the sum 116.1, the mean 11.61 and the standard deviation 0.28.
"""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

H = [11.4, 11.9, 11.2, 11.6, 12.1, 11.5, 11.8, 11.3, 11.7, 11.6]
MEAN = sum(H) / len(H)
S = math.sqrt(sum((h - MEAN) ** 2 for h in H) / (len(H) - 1))
assert abs(sum(H) - 116.1) < 1e-9 and abs(MEAN - 11.61) < 1e-9 and abs(S - 0.28) < 0.005

ALT = ("A graph of the ten readings of the altitude of Polaris made in Ho Chi Minh City, in degrees, against the "
       "number of the reading from 1 to 10: 11.4, 11.9, 11.2, 11.6, 12.1, 11.5, 11.8, 11.3, 11.7 and 11.6. A "
       "horizontal line marks their mean, 11.61 degrees.")


@figure("a1-01-exr-lab-hcmc", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def lab_hcmc(c):
    ph.plot_frame(c, 0, 11, 11.0, 12.3, x="", y="h", yunit=r"^\circ", xticks=list(range(1, 11)),
                  yticks=[11.0, 11.5, 12.0], yticklabels=["11.0", "11.5", "12.0"])
    c.text((11.5, 11.0), "reading", pos="right", gap=2)
    c.path([(0.4, MEAN), (10.6, MEAN)], color="accent", width=1.0)
    c.label((10.6, MEAN), r"\bar{h} = 11.61^\circ", pos="right", color="accent", gap=2)
    ph.errorbars(c, list(range(1, 11)), H, r=2.0)
