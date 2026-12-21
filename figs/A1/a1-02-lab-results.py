"""A1, Chapter 2, fig:ems-lab-results. Simulated results of lab:ems-shadows: the circumference of the Earth from ten
readers in ten cities of Vietnam, from Hà Giang to Cần Thơ, on 15 October 2027, each with the bar of its uncertainty,
against the circumference through the poles (solid) and the mean of what the method gives without error (dashed).

The results are made as in the calculation script lab.py, from its fixed seed 20271015 (after the draws of the
shadow readings and of four pinhole readings): each reader finds the angle z = phi - delta of the noon Sun, with
delta = -8.4209 degrees, plus a normal error of 0.15 degrees, and C = 360 / z times the meridian arc from the city to
the parallel delta on the GRS80 ellipsoid; the uncertainty is C 0.15 / z. Without error the method gives 39 810 to
39 822 km for these cities, 39 815 km on average; the circumference through the poles is 40 008 km.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure

DEC = -8.4209                                          # the declination of the Sun at noon, degrees
ERR = 0.15                                             # the error of each reader in z, degrees
POLES = 40008.0                                        # the circumference through the poles, km
CITIES = [("Hà Giang", 22.8233), ("Hanoi", 21.0285), ("Hải Phòng", 20.8449), ("Vinh", 18.6796), ("Huế", 16.4637),
          ("Đà Nẵng", 16.0544), ("Nha Trang", 12.2388), ("Đà Lạt", 11.9404), ("Ho Chi Minh City", 10.8231),
          ("Cần Thơ", 10.0452)]


def arc(lat: float) -> float:
    """The meridian arc from the equator to the latitude lat (degrees) on the GRS80 ellipsoid, km."""
    a, f = 6378.137, 1 / 298.257222101
    e2 = f * (2 - f)
    ls = np.linspace(0, math.radians(lat), 20001)
    M = a * (1 - e2) / (1 - e2 * np.sin(ls) ** 2) ** 1.5
    return float(np.sum((M[1:] + M[:-1]) / 2 * np.diff(ls)))


RNG = np.random.default_rng(20271015)
RNG.normal(0, 0.003, 10)                               # the ten shadow readings of the sample record
RNG.normal(0, 0.3, 4)                                  # the four pinhole readings that lab.py draws next
RES = []                                               # (name, C without error, C of the reader, its uncertainty)
for name, lat in CITIES:
    z, s = lat - DEC, arc(lat) - arc(DEC)
    zr = z + RNG.normal(0, ERR)
    RES.append((name, 360 / z * s, 360 / zr * s, 360 / zr * s * ERR / zr))
TRUE = [r[1] for r in RES]
assert round(min(TRUE)) == 39810 and round(max(TRUE)) == 39822 and round(sum(TRUE) / len(TRUE)) == 39815
assert round(RES[0][2]) == 39847 and round(RES[-1][2]) == 40074 and round(RES[-1][3]) == 328
assert all(RES[i][3] < RES[i + 1][3] for i in range(len(RES) - 1))     # the bars grow to the south
assert round(RES[1][1], -1) == 39820                                 # Hanoi without error, as in the lab text
MEAN_TRUE = round(sum(TRUE) / len(TRUE))

ALT = ("A chart of simulated results, not measurements: the circumference of the Earth found by ten readers in ten "
       "cities of Vietnam on 15 October 2027, one row for each city from Hà Giang in the north to Cần Thơ in the "
       "south. Each result is a dot with a horizontal error bar; the results lie between about 39 460 and 40 070 "
       "kilometres, and the bars grow from about 190 kilometres in Hà Giang to about 330 kilometres in Cần Thơ. A "
       "solid vertical line marks the circumference through the poles, 40 008 kilometres, and a dashed one 39 815 "
       "kilometres, the mean of what the method gives without error, which is 39 810 to 39 822 kilometres for these "
       "cities because the Earth is flattened.")


@figure("a1-02-lab-results", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def lab_results(c):
    x0, x1 = 39150.0, 40500.0
    n = len(RES)
    y0, y1 = -0.9, n - 0.2
    yrow = [n - 1 - i for i in range(n)]               # the north on top
    ticks = [39200, 39400, 39600, 39800, 40000, 40200, 40400]
    c.path([(x0, y0), (x1, y0)], color="ink", width=0.6, arrow="->")
    for t in ticks:
        c.tick((t, y0), (0, 1))
        c.label((t, y0), f"{t // 1000}\\,{t % 1000:03d}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((x1, y0), r"C\;(\mathrm{km})", pos="right", gap=3)
    c.path([(POLES, y0), (POLES, y1)], color="ink", width=0.8)
    c.path([(MEAN_TRUE, y0), (MEAN_TRUE, y1)], color="ink", width=0.7, dash="dashed")
    c.label((POLES, y1), r"40\,008", pos="above right", gap=1, size="footnotesize")
    c.label((MEAN_TRUE, y1), r"39\,815", pos="above left", gap=1, size="footnotesize")
    for (name, _, C, u), y in zip(RES, yrow):
        c.path([(C - u, y), (C + u, y)], color="ink", width=0.6)
        for e in (C - u, C + u):
            c.tick((e, y), (0, 1), length=3.0, width=0.6)
        c.point((C, y), r=1.9)
        c.text((x0, y), name, pos="left", gap=3)
