"""E3, Chapter 1, fig:lit-vlambda. The luminous efficiency function V(lambda) of the eye in bright light.

The CIE photopic luminous efficiency function [cie2019], 360 to 830 nm in steps of 1 nm, from
data/E3/cie-vlambda/extract/CIE_sle_photopic.csv (CC BY-SA 4.0; this figure is an adaptation under the same licence).
The points: a red pointer (650 nm, V = 0.107), sodium yellow (589 nm, 0.769), a green pointer (532 nm, 0.885) and the
peak (555 nm, 1). Each label gives the luminous efficacy K_cd V of light of that one wavelength, with K_cd = 683 lm/W:
73, 525, 604 and 683 lm/W (asserted).
"""

import csv
import os

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

_HERE = os.path.dirname(os.path.abspath(__file__))
V_FILE = os.path.join(_HERE, "..", "..", "data", "E3", "cie-vlambda", "extract", "CIE_sle_photopic.csv")
K_CD = 683.0


def table():
    with open(V_FILE, newline="", encoding="utf-8") as fh:
        return {int(a): float(b) for a, b in csv.reader(fh)}


V = table()
assert len(V) == 471 and min(V) == 360 and max(V) == 830 and V[555] == 1.0
MARKS = [(650, "above right"), (589, "right"), (532, "left"), (555, "above")]
assert [round(K_CD * V[w]) for w, _ in MARKS] == [73, 525, 604, 683]

ALT = ("A graph of the luminous efficiency of the eye against the wavelength from 360 to 830 nanometres. The curve is "
       "a single hump: near zero below 400, rising to 1 at 555 nanometres, and falling to near zero beyond 700. Four "
       "points on it: 532 nanometres at 0.885, 604 lumens per watt; the peak at 555 nanometres, 683 lumens per watt; "
       "589 nanometres at 0.769, 525 lumens per watt; and 650 nanometres at 0.107, 73 lumens per watt.")


@figure("e3-01-vlambda", size=(FULL * 0.9, 2.4), alt=ALT)
def vlambda(c):
    f = ph.Frame(c, (360.0, 830.0), (0.0, 1.1), box=(0.0, 0.0, 8.0, 3.6))
    f.axes(r"\lambda", "V", "nm", "", xticks=[400, 500, 600, 700, 800], yticks=[0, 0.5, 1])
    ws = sorted(V)
    f.curve((ws, [V[w] for w in ws]))
    for w, pos in MARKS:
        f.point(w, V[w], rf"{w}\ \mathrm{{nm}},\ {round(K_CD * V[w])}\ \mathrm{{lm/W}}", pos=pos, color="ink")
