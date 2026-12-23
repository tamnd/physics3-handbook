"""B1, Chapter 7, fig:bol-exr-trip, exr:bol-trip. Simulated readings of a phone barometer on a bus from the coast up
to Đà Lạt, at seven heights read from a map, against the pressure of the US Standard Atmosphere 1976
(eq:bol-standard, _b1_07). The readings are not measured: they are the standard pressure times 0.992, for a day of
low pressure, plus a noise of 0.03 kPa from a fixed seed, rounded to 0.01 kPa. The asserts check the readings
printed in the problem and the scale heights of its solution."""

import math
import random

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import standard

Z = [0, 250, 500, 750, 1000, 1250, 1500]
_rng = random.Random(2026)
READ = [round(standard(z) * 0.992 + _rng.gauss(0, 0.03), 2) for z in Z]
assert READ == [100.54, 97.59, 94.64, 91.89, 89.17, 86.5, 83.85]
assert round(1500 / math.log(READ[0] / READ[-1])) == 8263
assert round(1500 / math.log(standard(0) / standard(1500))) == 8293
assert all(abs(r / standard(z) - 0.992) < 0.001 for r, z in zip(READ, Z))

ALT = ("A graph of the pressure in kilopascals, from 82 to 102, against the height in metres, from 0 to 1500. A "
       "solid curve falls from 101.3 kPa at 0 m to 84.6 kPa at 1500 m. Seven dots, the simulated readings, lie on "
       "a curve of the same shape about 0.7 to 0.8 kPa below it, from 100.54 kPa at 0 m to 83.85 kPa at 1500 m.")


@figure("b1-07-exr-trip", size=(4.0, 2.4), aspect="auto", alt=ALT)
def trip(c):
    ph.plot_frame(c, 0, 1500, 82, 102, x="z", xunit="m", y="p", yunit="kPa",
                  xticks=[0, 250, 500, 750, 1000, 1250, 1500], yticks=[82, 86, 90, 94, 98, 102])
    c.curve([(z, standard(z)) for z in range(0, 1501, 25)], color="accent", width=1.2)
    for z, p in zip(Z, READ):
        c.point((z, p), color="accent", r=2.0, hollow=True)
    c.text((250, standard(250)), "standard", pos="above right")
    c.text((1500, READ[6]), "simulated readings", pos="left")
