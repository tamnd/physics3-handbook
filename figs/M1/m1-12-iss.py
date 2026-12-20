"""M1, Chapter 12, fig:iss. The orbit of the International Space Station to scale.

The Earth (R_E = 6378 km, IAU 2015) and the orbit of the station from its mean motion in the CelesTrak elements of
16 December 2026 (15.49898308 turns a day): the period 92.91 min and Kepler's third law with G M_E (IAU 2015) give
a = 6795 km, a height of about 417 km. On the scale of the Earth the orbit is a thin ring close above the ground.
Panel (b) shows a strip 600 km long near the ground, with the orbit 417 km up. The program computes a from the data.
"""

import math

import numpy as np
from _m1_12 import DAY, GM_E, R_E
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style, tint

N = float(DATA["iss"]["mean_motion_rev_per_day"])
T = DAY / N
A = (GM_E * T * T / (4 * math.pi ** 2)) ** (1 / 3)
assert abs(T / 60 - 92.91) < 0.01 and abs((A - R_E) / 1e3 - 417) < 1

ALT = ("Two panels. Left: a large circle for the Earth with a thin coloured ring a little outside it, the orbit of the "
       "station. Right: a small piece of the same drawing, enlarged, with the ground, the orbit 417 km above it, and "
       "a bar for 100 km.")


@figure("m1-12-iss", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def iss(pa, pb):
    re, a = R_E / 1e6, A / 1e6
    pa.circle((0, 0), re, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    pa.circle((0, 0), a, color="accent", width=style.CURVE)
    pa.text((0, 0), "Earth", size="footnotesize")
    pa.rounded_rect(-0.31, re - 0.17, 0.33, re + 0.64, 0.04, color="muted", width=style.CONSTR, dash="dashed")
    pa.caption = "to scale"
    # (b): x along the ground in km, y the height in km
    pb.view(-310, 330, -170, 640)
    pb.region([(-300, -150), (300, -150), (300, 0), (-300, 0)], color="muted", k=0.8)
    pb.segment((-300, 0), (300, 0), width=style.VECTOR)
    h = (A - R_E) / 1e3
    pb.segment((-300, h), (300, h), color="accent", width=style.CURVE)
    pb.text((0, -75), "ground", size="footnotesize")
    pb.label((-300, h), r"417\ \mathrm{km}", pos="above right", size="footnotesize", color="accent")
    pb.arrow((200, 0), (200, h), both=True, width=style.CTRL)
    pb.segment((-280, 560), (-180, 560), width=style.AXIS)
    pb.label((-230, 560), r"100\ \mathrm{km}", pos="above", size="scriptsize")
    pb.caption = "near the ground"
