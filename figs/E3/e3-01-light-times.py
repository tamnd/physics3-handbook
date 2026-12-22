"""E3, Chapter 1, fig:lit-light-times. Distances and the time light takes to cross them, on a scale of powers of ten.

d/c for: 1 m (the sensor of a phone, 3.3 ns), 8633 m (Fizeau's path, 28.8 us), the Earth's circumference (40 075 km,
0.134 s), the Moon (384 400 km, 1.28 s), the Sun (1 au, 499 s = 8.3 min), and Jupiter (4.2 to 6.2 au, 35 to 52 min).
All asserted.
"""

import math

from _e3_01 import AU, C
from phb.figlib import FULL, figure, style

ITEMS = [(1.0, "phone sensor", r"3.3\ \mathrm{ns}"),
         (8633.0, "Fizeau's path", r"28.8\ \mu\mathrm{s}"),
         (40075e3, "round the Earth", r"0.134\ \mathrm{s}"),
         (384400e3, "Moon", r"1.28\ \mathrm{s}"),
         (AU, "Sun", r"8.3\ \mathrm{min}")]
assert round(1 / C * 1e9, 1) == 3.3 and round(8633 / C * 1e6, 1) == 28.8 and round(40075e3 / C, 3) == 0.134
assert round(384400e3 / C, 2) == 1.28 and round(AU / C / 60, 1) == 8.3
J0, J1 = 4.203 * AU, 6.203 * AU
assert round(J0 / C / 60) == 35 and round(J1 / C / 60) == 52

ALT = ("A horizontal scale of distance in metres, in powers of ten from 1 to 10 to the 12. Marks along it: a phone "
       "sensor at 1 metre, 3.3 nanoseconds; Fizeau's path at 8.6 kilometres, 28.8 microseconds; once round the Earth, "
       "0.134 seconds; the Moon, 1.28 seconds; the Sun, 8.3 minutes; and Jupiter, a bar from 4.2 to 6.2 au, 35 to 52 "
       "minutes. Above each mark are its name and its light time.")


@figure("e3-01-light-times", size=(FULL, 1.6), alt=ALT)
def light_times(c):
    k = 0.6
    c.view(-0.6, 8.2, -0.6, 1.95)
    c.arrow((0.0, 0.0), (12.6 * k, 0.0), color="ink", width=style.AXIS)
    for e in range(0, 13, 2):
        c.tick((e * k, 0.0), (0, 1))
        c.label((e * k, 0.0), rf"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.label((12.6 * k, 0.0), r"d\;(\mathrm{m})", pos="right")
    x0, x1 = math.log10(J0) * k, math.log10(J1) * k
    rows = ITEMS + [(math.sqrt(J0 * J1), "Jupiter", r"35\text{ to }52\ \mathrm{min}")]
    shift = [0.25, 0.0, -0.5, 0.1, -0.5, 0.2]       # move the labels sideways so that no two meet
    for i, (d, name, t) in enumerate(rows):
        x = math.log10(d) * k
        up = 0.3 if i % 2 == 0 else 0.95
        xl = x + shift[i]
        c.segment((x, 0.08), (xl, up), color="muted", width=style.CONSTR)
        if name != "Jupiter":
            c.point((x, 0.0), r=2.0, color="accent")
        c.label((xl, up), t, pos="above", color="accent")
        c.text((xl, up + 0.38), name, pos="above")
    c.segment((x0, 0.0), (x1, 0.0), color="accent", width=3.0)
