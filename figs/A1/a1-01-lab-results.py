"""A1, Chapter 1, fig:sky-lab-results. Simulated results of the lab: the sample record at Hanoi and ten reports.

(a) The ten readings of the sample record of the lab, their mean 21.80 degrees with its uncertainty 0.11 (s = 0.36,
s / sqrt 10), and the steps to the latitude: the offset of the phone 0.30 (half the sum of the check, 0.4 and 0.2), the
refraction 0.04 (Bennett's formula at 21.8 degrees) and the correction for Polaris 0.62 (fig:sky-polaris-correction).
The result 20.84(11) is less than two uncertainties from 21.03, the latitude of Hanoi; without the correction for
Polaris it would be 21.46. (b) Ten simulated reports: the latitude of the map plus a normal error of the stated
uncertainty, from a fixed seed (each error under 1.3 uncertainties); Hanoi is the sample record of (a). The reports from
Polaris have uncertainties of 0.09 to 0.15 degrees, too small to see; those from Crux, 2.5 and 3.0 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

READ = [22.0, 22.0, 21.7, 21.1, 22.5, 21.8, 21.9, 21.6, 21.8, 21.6]
MEAN = sum(READ) / len(READ)
S = math.sqrt(sum((r - MEAN) ** 2 for r in READ) / (len(READ) - 1))
SEM = S / math.sqrt(len(READ))
OFFSET = (0.4 + 0.2) / 2
REFR = 1 / math.tan(math.radians(MEAN + 7.31 / (MEAN + 4.4))) / 60       # Bennett, arcminutes to degrees
POLARIS = 0.62
PHI = MEAN - OFFSET - round(REFR, 2) - POLARIS
HANOI = 21.03
assert round(MEAN, 2) == 21.80 and round(S, 2) == 0.36 and round(SEM, 2) == 0.11
assert round(OFFSET, 2) == 0.30 and round(REFR, 2) == 0.04
assert round(PHI, 2) == 20.84 and round(PHI + POLARIS, 2) == 21.46
assert HANOI - PHI < 2 * round(SEM, 2)

# (b): place, latitude of the map, uncertainty, star (True: Polaris, False: Crux)
PLACES = [("Cà Mau", 9.18, 0.12, True), ("Ho Chi Minh City", 10.82, 0.09, True), ("Da Nang", 16.05, 0.10, True),
          ("Hanoi", HANOI, round(SEM, 2), True), ("Hà Giang", 22.82, 0.13, True), ("Tokyo", 35.68, 0.10, True),
          ("Paris", 48.86, 0.12, True), ("Helsinki", 60.17, 0.15, True), ("Johannesburg", -26.20, 2.5, False),
          ("Sydney", -33.87, 3.0, False)]
Z = np.random.default_rng(27).standard_normal(len(PLACES))
assert max(abs(Z)) < 1.3
MEAS = [PHI if name == "Hanoi" else lat + err * z for (name, lat, err, _), z in zip(PLACES, Z)]

ALT = ("Two graphs of simulated results. (a) The ten readings of the sample record at Hanoi, between 21.1 and 22.5 "
       "degrees, with their mean, 21.80 degrees, and its uncertainty of 0.11 degrees as a band. Three downward steps "
       "follow: the offset of the phone, 0.30 degrees, the refraction, 0.04 degrees, and the correction for Polaris, "
       "0.62 degrees. They end at the result, 20.84 degrees with its uncertainty, below a dashed line at 21.03 "
       "degrees, the latitude of Hanoi. (b) Ten simulated reports, the measured latitude against the latitude of the "
       "map, from Cà Mau to Helsinki and Sydney. They lie close to a line of slope 1 through zero. The two southern "
       "reports, from Crux at Johannesburg and Sydney, have error bars of about 3 degrees; the others are too small "
       "to see.")

X0, X1, Y0, Y1 = 0.0, 22.8, 20.4, 22.7
STEPS = [(12.0, OFFSET, "offset"), (16.0, round(REFR, 2), "refraction"), (19.0, POLARIS, "Polaris")]
XR = 21.5                                   # the result


def sample(c):
    ph.plot_frame(c, X0, X1, Y0, Y1, x="", y=r"h,\ \phi", yunit=r"^\circ", xticks=[1, 5, 10],
                  yticks=[20.5, 21.0, 21.5, 22.0, 22.5], yticklabels=["20.5", "21.0", "21.5", "22.0", "22.5"])
    c.text((5.5, Y0), "reading", pos="below", gap=11)
    # the latitude of the map
    c.path([(X0 + 0.2, HANOI), (X1, HANOI)], color="ink", width=0.6, dash="dashed")
    c.text((X0 + 0.3, HANOI), "latitude of Hanoi", pos="below right", gap=2, halo=True)
    # the mean with its uncertainty
    c.region([(0.5, MEAN - SEM), (STEPS[0][0], MEAN - SEM), (STEPS[0][0], MEAN + SEM), (0.5, MEAN + SEM)],
             color="accent", k=0.8)
    c.path([(0.5, MEAN), (STEPS[0][0], MEAN)], color="accent", width=1.0)
    c.label((STEPS[0][0], MEAN + SEM), r"21.80^\circ", pos="above", gap=2, color="accent", halo=True)
    ph.errorbars(c, list(range(1, 11)), READ, r=2.0)
    # the steps down to the latitude
    y = MEAN
    for i, (x, d, name) in enumerate(STEPS):
        if d > 0.1:
            c.arrow((x, y), (x, y - d), color="ink", width=0.8)
        else:
            c.path([(x, y), (x, y - d)], color="ink", width=0.8)
        if name == "offset":
            c.text((x, y - d), name, pos="below right", gap=2, halo=True)
        elif name == "refraction":
            c.text((x, y), name, pos="above right", gap=1.5, halo=True)
        else:
            c.text((x, y - 0.27), name, pos="left", gap=2, halo=True)
        nxt = STEPS[i + 1][0] if i + 1 < len(STEPS) else XR
        c.path([(x, y - d), (nxt, y - d)], color="muted", width=0.4, dash="dotted")
        y -= d
    assert abs(y - PHI) < 1e-9
    ph.errorbars(c, [XR], [PHI], yerr=SEM, r=2.2, color="accent")
    c.label((XR, PHI - SEM), r"20.84^\circ", pos="below", gap=2, color="accent", halo=True)
    c.caption = "the sample record at Hanoi"


def reports(c):
    lo, hi = -45, 70
    ph.plot_frame(c, lo, hi, lo, hi, x="", y=r"\phi", yunit=r"^\circ", xticks=[-30, 0, 30, 60],
                  yticks=[-30, 0, 30, 60])
    c.text(((lo + hi) / 2, lo), "latitude of the map (°)", pos="below", gap=11)
    c.path([(lo, lo), (hi, hi)], color="muted", width=0.6)
    for (name, lat, err, north), m in zip(PLACES, MEAS):
        ph.errorbars(c, [lat], [m], yerr=err, r=1.8, hollow=not north)
    where = {"Helsinki": "left", "Paris": "left", "Tokyo": "left", "Sydney": "right", "Johannesburg": "right"}
    for (name, lat, _, _), m in zip(PLACES, MEAS):
        if name in where:
            c.text((lat, m), name, pos=where[name], gap=4, halo=True)
    c.text((16.0, 16.0), "Vietnam", pos="below right", gap=4, halo=True)
    for y, hollow, name in ((-6, False, "Polaris"), (-16, True, "Crux")):
        c.point((34, y), r=1.8, hollow=hollow)
        c.text((34, y), name, pos="right", gap=4)
    c.caption = "ten reports"


@figure("a1-01-lab-results", size=(WIDE, 2.5), panels=2, share=False, aspect="auto", ratios=(1.7, 1), alt=ALT)
def lab_results(a, b):
    sample(a)
    reports(b)
