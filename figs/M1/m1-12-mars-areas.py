"""M1, Chapter 12, fig:mars-areas. The law of areas in the data lab lab:mars-orbit.

The data set horizons-mars (data/M1/horizons-mars): 439 positions and velocities of Mars from the centre of the Sun,
every 5 days from 2019-01-01 to 2025-01-01, from JPL Horizons (DE441). For each step of 5 days the area of the
triangle between two positions is |r_i x r_(i+1)| / 2, as step 4 of the lab computes it. (a) The speed |v| of each row
and the area of each step, each divided by its mean, against the date: the speed swings by 21 percent between
aphelion and perihelion, and the area stays at 1. (b) The area of each step minus the mean, over the mean, in units
of 1e-5: the standard deviation is 7 parts in 100 000. These small waves come from the method: a triangle leaves
out the thin slice between its side r_i r_(i+1) and the orbit, a share of about dtheta^2 / 6 of the area for a step
through the angle dtheta. Mars turns through the largest angle near perihelion, so the triangles are smallest there.
The program checks the two numbers that the text gives, and that the areas are below the mean near perihelion and
above it near aphelion.
"""

import csv

import numpy as np
from _m1_12_mars import MARS_FILE, mars

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, X = mars()
with open(MARS_FILE) as f:
    V = np.array([[float(r[k]) for k in ("vx_au_d", "vy_au_d", "vz_au_d")] for r in csv.DictReader(f)])
SPEED = np.linalg.norm(V, axis=1)
AREA = 0.5 * np.linalg.norm(np.cross(X[:-1], X[1:]), axis=1)
assert len(T) == 439 and len(AREA) == 438
assert abs(SPEED.max() / SPEED.min() - 1 - 0.21) < 0.005               # the speed changes by 21 percent
DEV = (AREA / AREA.mean() - 1) * 1e5
assert abs(DEV.std() - 7) < 0.5                                         # 7 parts in 100 000
YEAR = 2019 + (T - T[0]) / 365.25          # 2019-01-01 is T[0]; good to a day for the axis
YMID = (YEAR[:-1] + YEAR[1:]) / 2          # the middle of each step
RMID = np.linalg.norm(X[:-1] + X[1:], axis=1) / 2
assert DEV[RMID < np.quantile(RMID, 0.1)].mean() < -8 and DEV[RMID > np.quantile(RMID, 0.9)].mean() > 5

ALT = ("Two graphs against the year from 2019 to 2025. Left: the speed of Mars and the area swept in each 5 days, "
       "each divided by its mean. The speed rises and falls three times between about 0.91 and 1.10; the area is "
       "a flat line at 1. Right: the small changes of the area, in parts in 100 000. The dots follow smooth waves "
       "between about minus 12 and plus 11, lowest once in each orbit.")


@figure("m1-12-mars-areas", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def mars_areas(pa, pb):
    fa = ph.Frame(pa, (2019, 2025), (0.85, 1.15))
    fa.axes(r"\text{year}", r"\text{value}/\text{mean}", xticks=(2019, 2021, 2023, 2025),
            xticklabels=["2019", "2021", "2023", "2025"], yticks=(0.9, 1.0, 1.1),
            yticklabels=["0.9", "1.0", "1.1"], over=(0.25, 0.01))
    fa.curve((YEAR, SPEED / SPEED.mean()), color="ink", width=style.CTRL)
    fa.curve((YMID, AREA / AREA.mean()), color="accent", width=style.CURVE)
    pa.label(fa(2019.9, 1.12), r"\lvert\mathbf{v}\rvert", pos="right")
    pa.label(fa(2023.3, 1.0), r"\Delta A", pos="above", color="accent")
    pa.caption = "speed and area"

    fb = ph.Frame(pb, (2019, 2025), (-15, 15))
    fb.axes(r"\text{year}", r"\Delta A/\overline{\Delta A}-1\ (10^{-5})", xticks=(2019, 2021, 2023, 2025),
            xticklabels=["2019", "2021", "2023", "2025"], yticks=(-15, -10, -5, 0, 5, 10, 15), xat=-15,
            over=(0.25, 0.6))
    fb.curve(lambda x: 0.0, 2019, 2025, color="muted", width=style.CONSTR, dash="dashed")
    for x, y in zip(YMID, DEV):
        fb.point(x, y, r=0.8, color="accent")
    pb.caption = "the area, enlarged"
