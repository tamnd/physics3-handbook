"""E3, Chapter 1, fig:lit-exr-michelson (exr:lit-michelson-data). Michelson's first 20 readings of the speed of light.

The speed of light in air in km/s, from the table of Michelson (1880) [@michelson1880], the readings of 5 to 13 June
1879 in their order, before his corrections for the temperature and for the air. The mean, 299 909 km/s, is the dashed
line; the sample standard deviation is 105 km/s (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V = np.array([299850, 299740, 299900, 300070, 299930, 299850, 299950, 299980, 299980, 299880,
              300000, 299980, 299930, 299650, 299760, 299810, 300000, 300000, 299960, 299960], float)
assert len(V) == 20 and V.mean() == 299909 and round(V.std(ddof=1)) == 105

ALT = ("A graph of the 20 readings of the speed of light in air, in kilometres per second, against the number of the "
       "reading, 1 to 20. The dots scatter between 299 650 and 300 070, most of them between 299 850 and 300 000. A "
       "dashed horizontal line marks their mean, 299 909.")


@figure("e3-01-exr-michelson", size=(FULL * 0.8, 2.1), alt=ALT)
def michelson(c):
    f = ph.Frame(c, (0.0, 21.0), (299600.0, 300100.0), box=(0.0, 0.0, 7.0, 3.0))
    f.axes("i", "v", "", "km/s", xticks=[1, 5, 10, 15, 20], yticks=[299600, 299700, 299800, 299900, 300000, 300100],
           yticklabels=[r"299\,600", r"299\,700", r"299\,800", r"299\,900", r"300\,000", r"300\,100"])
    f.curve(([0.5, 20.5], [V.mean()] * 2), color="muted", width=style.VECTOR, dash="dashed")
    for i, v in enumerate(V, 1):
        f.point(i, v, None, color="accent")
    c.label(f(20.5, V.mean()), r"\bar{v}", pos="right", color="muted")
