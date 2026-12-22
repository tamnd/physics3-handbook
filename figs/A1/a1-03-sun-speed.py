"""A1, Chapter 3, fig:kep-sun-speed. The daily motion of the Sun along the ecliptic through 2025, in degrees a day:
the change of its geometric longitude from 12:00 UT of one day to 12:00 UT of the next, from the formula of the
helper _a1_03 (Meeus, chapter 25), measured from the equinox of date. The motion is greatest in early January, when
the Earth is at its perihelion, and least in early July, at its aphelion; the ratio is ((1 + e)/(1 - e))^2 = 1.069
for e = 0.0167, as the second law says. The shaded part runs from the March equinox to the September equinox of
2025, 186.4 days; the other half of the year, to the March equinox of 2026, takes 178.8 days.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T0 = p3.jd_of(p3.date(2025, 1, 1))


def lam(t):
    """The geometric longitude of the Sun, from the equinox of date (degrees)."""
    return (p3.sun_longitude(t) + 1.396971 * (t - p3.k.J2000) / 36525) % 360


def crossing(t, target):
    """The time near t when lam passes the longitude target (degrees), by bisection over a window of 10 days."""
    a, b = t - 5, t + 5
    f = lambda x: (lam(x) - target + 180) % 360 - 180
    assert f(a) < 0 < f(b)
    for _ in range(60):
        m = 0.5 * (a + b)
        a, b = (m, b) if f(m) < 0 else (a, m)
    return 0.5 * (a + b)


DAYS = np.arange(0, 365)
RATE = np.array([(lam(T0 + d + 1) - lam(T0 + d)) % 360 for d in DAYS])
MAR = crossing(p3.jd_of(p3.date(2025, 3, 20)), 0.0)
SEP = crossing(p3.jd_of(p3.date(2025, 9, 22)), 180.0)
MAR2 = crossing(p3.jd_of(p3.date(2026, 3, 20)), 0.0)
# the numbers of the text
assert abs(RATE[2] - 1.019) < 0.0005 and abs(RATE[185] - 0.953) < 0.0005   # 3 January and 5 July 2025
assert RATE.argmax() in (1, 2, 3) and RATE.argmin() in (184, 185)
assert abs(RATE.max() / RATE.min() - 1.069) < 0.001 and abs((1.0167 / 0.9833) ** 2 - 1.069) < 0.0005
assert abs(SEP - MAR - 186.4) < 0.05 and abs(MAR2 - SEP - 178.8) < 0.05
MEAN = 360 / 365.2422

ALT = ("A graph of the daily motion of the Sun along the ecliptic, in degrees a day, through the months of 2025. The "
       "curve is highest at the start of January, near 1.019 degrees, falls to its lowest at the start of July, near "
       "0.953 degrees, and rises again to the end of the year. A dashed line marks the mean, 0.986 degrees a day. "
       "The part of the year from the March equinox to the September equinox is shaded; it holds the low part of "
       "the curve and is the longer part of the year.")


@figure("a1-03-sun-speed", size=(FULL, 2.1), aspect="auto", alt=ALT)
def sun_speed(c):
    f = ph.Frame(c, (0, 365), (0.94, 1.04), box=(0, 0, 4.8, 1.6))
    ticks = [0, 90, 181, 273, 365]
    f.axes("", r"\Delta\lambda", "", r"^\circ/\mathrm{d}", xticks=ticks, xticklabels=[""] * 5,
           yticks=[0.95, 0.97, 0.99, 1.01, 1.03])
    for d, name in zip(ticks, ["Jan", "Apr", "Jul", "Oct", "Jan"]):
        c.text(f(d, 0.94), name, pos="below", gap=3, color="mutedtext")
    m, s = MAR - T0, SEP - T0
    c.path([f(m, 0.94), f(s, 0.94), f(s, 1.04), f(m, 1.04)], color="light", width=0.0, closed=True, fill="light",
           layer=0)
    c.path([f(0, MEAN), f(365, MEAN)], color="accent", width=0.6, dash="dashed")
    c.text(f(20, MEAN), "mean", pos="below right", gap=2, color="accent")
    c.path([f(d, r) for d, r in zip(DAYS, RATE)], color="ink", width=1.0)
    c.text(f(2, RATE[2]), "perihelion", pos="above right", gap=2)
    c.text(f(185, RATE[185]), "aphelion", pos="above", gap=4)
    c.text(f(0.5 * (m + s), 1.031), "186.4 d", pos="center")
    c.text(f(0.5 * (s + 365), 1.031), "178.8 d", pos="center")
