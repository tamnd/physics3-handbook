"""M3, Chapter 8, fig:gyr-nod. The nodding of the axis of the Earth, from the model and from the measurement.
(a) The pole in the sky, X_nut against Y_nut in arcseconds, every fifth day from 2000.0 to 2018.6: the sum of the
luni-solar terms of the IAU 2006/2000A series (refs/petit2010.yaml, Chapter 5, Tables 5.2a and 5.2b; data/M3/
iau-precession, which fetch.py writes). It runs once round an ellipse of semi-axes 6.84" in X and 9.21" in Y (the
terms in the node of the Moon, -6.844318" sin Om and 9.205236" cos Om), in 18.6 years, with a small loop every half year
(0.52" in X and 0.57" in Y, the term 2F - 2D + 2 Om) on it; the dashed ellipse is the Om terms alone, and the dots mark 2000, 2005,
2010 and 2015. (b) What the model leaves: the celestial pole offsets dX and dY of the IERS series EOP 20 C04
(refs/iers-eop20c04.yaml, data/M3/iers-eop, celestial_5day.csv), every fifth day from 2000 to 2026, in
milliseconds of arc: about 0.2 mas rms, at most 1.3 mas, a ten-thousandth of the ellipse. The numbers of the text
are asserted."""

import csv
import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M3")
IAU = os.path.join(ROOT, "iau-precession", "extract")
EOP = os.path.join(ROOT, "iers-eop", "extract")
with open(os.path.join(IAU, "nutation_5day.csv")) as f:
    NUT = np.array([(float(r["year"]), float(r["x_nut_arcsec"]), float(r["y_nut_arcsec"]))
                    for r in csv.DictReader(f)])
with open(os.path.join(EOP, "celestial_5day.csv")) as f:
    CEL = np.array([(float(r["year"]), float(r["dX_mas"]), float(r["dY_mas"])) for r in csv.DictReader(f)])
FIT = json.load(open(os.path.join(IAU, "fit.json")))
CJ = json.load(open(os.path.join(EOP, "celestial.json")))

AX, AY = FIT["top_x"][0], FIT["top_y"][0]
assert AX["arg"] == "Om" and AX["sin_uas"] == -6844318.44 and AY["arg"] == "Om" and AY["cos_uas"] == 9205236.26
EX, EY = -AX["sin_uas"] * 1e-6, AY["cos_uas"] * 1e-6
assert round(EX, 2) == 6.84 and round(EY, 2) == 9.21
assert round(FIT["node_period_yr"], 1) == 18.6
H = FIT["half_year"]
assert round(H["x"]["amp_arcsec"], 2) == 0.52 and round(H["y"]["amp_arcsec"], 2) == 0.57
assert round(H["x"]["period_d"]) == 183
assert round(FIT["precession_longitude_arcsec_yr"], 2) == 50.38

ARC = NUT[NUT[:, 0] <= 2000 + FIT["node_period_yr"] + 1e-6]
assert abs(ARC[-1, 0] - 2018.6) < 0.02 and np.max(np.abs(ARC[:, 1])) < 7.6 and np.max(np.abs(ARC[:, 2])) < 10.0
assert np.sum(ARC[:-1, 1] * ARC[1:, 2] - ARC[1:, 1] * ARC[:-1, 2]) < 0  # clockwise, X across and Y up
YEARS = (2000, 2005, 2010, 2015)
MARKS = [ARC[np.argmin(np.abs(ARC[:, 0] - y))] for y in YEARS]

C = CEL[(CEL[:, 0] >= 2000) & (CEL[:, 0] < 2027)]
S = CJ["2000-2026"]
assert S["rms_dX_mas"] < 0.25 and S["rms_dY_mas"] < 0.25 and max(S["max_dX_mas"], S["max_dY_mas"]) < 1.3
assert np.max(np.abs(C[:, 1:])) < 1.3
assert EX * 1e3 / max(S["max_dX_mas"], S["max_dY_mas"]) > 5000

ALT = ("(a) The path of the pole of the Earth in the sky from 2000 to 2018.6, with X across and Y up in arcseconds: "
       "an upright ellipse about 6.8 arcseconds across in X and 9.2 in Y, about a dashed ellipse of the same size, "
       "with a small loop on it twice a year. Dots mark 2000, 2005, 2010 and 2015, going round clockwise. (b) A graph "
       "against the years 2000 to 2026 of dX and dY, the offsets of the measured pole from the model, in "
       "milliseconds of arc: two noisy lines about zero, mostly within 0.5 and never past 1.3.")


@figure("m3-08-nod", size=(FULL, 3.0), panels=2, share=False, ratios=(1.1, 1.25), alt=ALT)
def nod(a, b):
    f = ph.Frame(a, (-10, 10), (-11.5, 11.5), box=(0, 0, 2.0, 2.3))
    f.axes("X", "Y", "arcsec", "arcsec", xticks=[-5, 0, 5], yticks=[-5, 0, 5], xat=-11.5, yat=-10)
    w = np.linspace(0, 2 * math.pi, 241)
    f.curve((EX * np.cos(w), EY * np.sin(w)), color="muted", width=style.CTRL, dash="dashed")
    f.curve((ARC[:, 1], ARC[:, 2]), color="series1", width=style.CTRL)
    for (yr, x, y), name in zip(MARKS, YEARS):
        f.point(x, y, color="ink")
        ang = math.degrees(math.atan2(y / EY, x / EX))
        a.label(f(x, y), str(name), pos=ang + 180, size="small", gap=8)
    a.caption = "the model, 2000 to 2018.6"

    g = ph.Frame(b, (2000, 2027), (-1.5, 1.5), box=(0, 0, 3.1, 2.3))
    g.axes("t", "", "yr", "", xticks=[2000, 2010, 2020], yticks=[-1, 0, 1])
    b.label(g(2000, 1.5) + (0, 0.25), r"\text{offset (mas)}", pos="right", gap=4)
    g.curve((C[:, 0], C[:, 1]), color="series1", width=style.CONSTR)
    g.curve((C[:, 0], C[:, 2]), color="series2", width=style.CONSTR)
    b.label(g(2027, 1.25), r"dX", pos="left", color="series1", size="small", gap=1)
    b.label(g(2027, -1.25), r"dY", pos="left", color="series2", size="small", gap=1)
    b.caption = "the measured pole less the model"
