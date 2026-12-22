"""F3, Chapter 11, fig:eig-co2-data. The vibrations of CO2, measured and modelled.

Top row: the measured fundamentals from data/F3/co2-vibrations/extract/co2-modes.csv (the CCCBDB, values of Herzberg
1945): the bend at 667, the symmetric stretch at 1333 and the antisymmetric stretch at 2349 cm^-1. Middle row: the
model on the line with k' = 0 and k fitted to the antisymmetric stretch: the ratio of the two stretches is
sqrt(mC/(mC + 2 mO)) = 0.5223 with mO = 15.995 u and mC = 12.000 u, which puts the symmetric stretch at 1227 cm^-1
(asserted). Bottom row: the model of ex:eig-co2 with k' = 0.090 k (k'/k = ((1333/1227)^2 - 1)/2, asserted 0.090),
which fits both stretches; the bend is missing from both models. Each model has its zero mode at 0 (hollow dot).
Sticks for the measured bend and the stretches; the model sticks are accent.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data", "F3", "co2-vibrations", "extract", "co2-modes.csv"), newline="",
          encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
MEAS = {r["description"]: float(r["fundamental_cm1"]) for r in ROWS}
NU_S, NU_A, NU_B = MEAS["CO2 s-stretch"], MEAS["CO2 a-stretch"], MEAS["bend"]
assert (NU_B, NU_S, NU_A) == (667, 1333, 2349)
MO, MC = 15.995, 12.000
RATIO = math.sqrt(MC / (MC + 2 * MO))
S0 = NU_A * RATIO
KP = ((NU_S / S0) ** 2 - 1) / 2
assert round(RATIO, 4) == 0.5223 and round(S0) == 1227 and round(KP, 3) == 0.090
S1 = S0 * math.sqrt(1 + 2 * KP)
assert abs(S1 - NU_S) < 1e-9

ROWS_Y = (2.0, 1.0, 0.0)

ALT = ("Three rows of sticks on one scale of wave number from 0 to 2600 per centimetre. Top row, measured: sticks at "
       "667, the bend, 1333 and 2349. Middle row, the model with k prime equal to 0: a dot at 0 for the zero mode and "
       "accent sticks at 1227 and 2349, the first too low. Bottom row, the model with k prime equal to 0.090 k: a dot "
       "at 0 and accent sticks at 1333 and 2349, both on the measured values; neither model has the bend.")


@figure("f3-11-co2-data", size=(FULL, 2.2), alt=ALT)
def co2_data(c):
    f = ph.Frame(c, (0, 2600), (-0.6, 2.8), box=(0, 0, 8.0, 3.4))
    f.axes(r"\tilde\nu", "", r"cm^{-1}", "", xticks=[0, 500, 1000, 1500, 2000, 2500], yticks=[], grid=False,
           over=0.3, xat=-0.6)
    for x in (NU_B, NU_S, NU_A):
        c.path([f(x, -0.6), f(x, 2.75)], color="light", width=style.GRID)
    sticks = [((NU_B, NU_S, NU_A), "ink"), ((S0, NU_A), "accent"), ((NU_S, NU_A), "accent")]
    for (xs, col), y in zip(sticks, ROWS_Y):
        c.path([f(0, y), f(2600, y)], color="muted", width=style.CONSTR)
        for x in xs:
            c.path([f(x, y), f(x, y + 0.7)], color=col, width=style.CURVE)
            c.label(f(x, y + 0.7), f"{x:.0f}", pos="above", size="footnotesize", gap=1.5, color=col)
        if y < 2:
            f.point(0, y, hollow=True, r=2.2)
    c.text(f(2600, 2.25), "measured", pos="right", gap=4)
    c.label(f(2600, 1.25), "k' = 0", pos="right", gap=4)
    c.label(f(2600, 0.25), r"k' = 0.090\,k", pos="right", gap=4)
