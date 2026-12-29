"""E3, Chapter 13, fig:lim-sellmeier. The Sellmeier equation for N-BK7, fused silica and water (_e3_13, _e3_13b).

(a) n against lambda from 0.3 to 1.6 um, from eq:lim-sellmeier with the coefficients of the data set
refractive-index: N-BK7 (SCHOTT, accent), fused silica (Malitson, dashed), water at 20 C (Daimon and Masumura,
dotted, which stops at 1.129 um, the end of its fit). The dots are the rounded indices of extract/indices.csv at its
14 wavelengths, from 404.7 to 1550 nm (water at 12; the file has no water at 1310 and 1550 nm). Asserted: each dot
lies within 5e-6 of its curve (in _e3_13b), n of N-BK7 is 1.5528 at 300 nm.
(b) The three terms of N-BK7, B_i lambda^2/(lambda^2 - C_i), from 0.3 to 2.5 um, the range of the SCHOTT fit, with
their values at long wavelengths B_1 and B_2 as dashed grey lines. Asserted: at 1550 nm the third term is -0.0240
and lowers n by 0.0080 (n = sqrt(n^2) against sqrt(n^2 - term)); term 1 falls from 1.114 at 0.3 um to 1.041 at
2.5 um, towards B_1 = 1.0396; term 2 from 0.298 to 0.233; term 3 is -0.0649 at 2.5 um.
"""

import csv
import math

import numpy as np

from _e3_13 import BK7_B, BK7_C, W, n_bk7
from _e3_13b import DATA, n_silica, n_water
from phb.figlib import figure, style
from phb.figlib import physics as ph

LA = np.linspace(0.3, 1.6, 1301)
LW = LA[LA <= 1.129]
DOTS = {"n_bk7": [], "fused_silica": [], "water_20C": []}
with open(DATA / "indices.csv", encoding="ascii") as _f:
    for _r in csv.DictReader(_f):
        for _k in DOTS:
            if _r[_k]:
                DOTS[_k].append((float(_r["wavelength_nm"]) / 1000, float(_r[_k])))
assert [len(DOTS[k]) for k in DOTS] == [14, 14, 12]
assert round(float(n_bk7(300)), 4) == 1.5528


def term(i, um):
    L2 = np.asarray(um, float) ** 2
    return BK7_B[i] * L2 / (L2 - BK7_C[i])


LB = np.linspace(0.3, 2.5, 2201)
T3 = float(term(2, 1.55))
N1550 = float(n_bk7(1550))
assert round(T3, 4) == -0.0240 and round(N1550 - math.sqrt(N1550 ** 2 - T3), 4) == -0.0080
assert [round(float(term(0, x)), 3) for x in (0.3, 2.5)] == [1.114, 1.041]
assert [round(float(term(1, x)), 3) for x in (0.3, 2.5)] == [0.298, 0.233]
assert round(float(term(2, 2.5)), 4) == -0.0649
BOX = (0.0, 0.0, 2.2, 1.65)
Y0, Y1 = -0.3, 1.2

ALT = ("Two graphs. (a) The index against the wavelength from 0.3 to 1.6 micrometres for three materials: N-BK7 "
       "highest, from 1.553 down to 1.50; fused silica in the middle, from 1.49 to 1.44; water lowest, from 1.35 to "
       "1.325, ending at 1.13 micrometres. Each falls steeply in the ultraviolet and slowly in the infrared, and "
       "dots for the tabulated indices lie on the curves. (b) The three terms of the Sellmeier formula of N-BK7 "
       "against the wavelength from 0.3 to 2.5 micrometres. The first, near 1.1, and the second, near 0.3, fall "
       "slowly towards their long-wave values B1 and B2, drawn as dashed lines. The third is a little below zero and "
       "grows more negative with the wavelength; at 1550 nanometres, marked, it is minus 0.024.")


@figure("e3-13-sellmeier", size=(W(1.0), 2.1), panels=2, share=False, alt=ALT)
def sellmeier(a, b):
    f = ph.Frame(a, (0.3, 1.6), (1.31, 1.56), box=BOX)
    f.axes(r"\lambda\;(\mu\mathrm{m})", "n", xticks=[0.4, 0.8, 1.2, 1.6], yticks=[1.35, 1.40, 1.45, 1.50, 1.55],
           yticklabels=["1.35", "1.40", "1.45", "1.50", "1.55"], grid=False, over=(0.15, 0.1))
    f.curve((LW, n_water(1000 * LW)), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((LA, n_silica(1000 * LA)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LA, n_bk7(1000 * LA)), color="accent", width=style.CURVE)
    for k in DOTS:
        for x, y in DOTS[k]:
            f.point(x, y, r=1.4, color="accent" if k == "n_bk7" else "ink")
    a.text(f(1.0, float(n_bk7(1000))), "N-BK7", pos="above right", gap=3)
    a.text(f(1.0, float(n_silica(1000))), "fused silica", pos="above right", gap=3)
    a.text(f(0.75, float(n_water(750))), "water", pos="above right", gap=3)

    g = ph.Frame(b, (0.3, 2.5), (Y0, Y1), box=BOX)
    g.axes(r"\lambda\;(\mu\mathrm{m})", r"B_i\lambda^2/(\lambda^2 - C_i)", xticks=[0.5, 1.0, 1.5, 2.0, 2.5],
           yticks=[0, 0.5, 1.0], grid=False, over=(0.15, 0.1), xat=Y0)
    b.segment(g(0.3, 0), g(2.5, 0), color="muted", width=style.CONSTR)
    for i in (0, 1):
        b.segment(g(0.3, BK7_B[i]), g(2.5, BK7_B[i]), color="muted", width=style.CTRL, dash="dashed")
    for i, pos in enumerate(("above", "above", "below")):
        g.curve((LB, term(i, LB)), color="accent", width=style.CURVE)
        x = 1.3 if i < 2 else 2.2
        b.label(g(x, float(term(i, x))), f"i = {i + 1}", pos=pos, gap=3)
    b.label(g(2.5, BK7_B[0]), "B_1", pos="right", gap=2)
    b.label(g(2.5, BK7_B[1]), "B_2", pos="right", gap=2)
    g.point(1.55, T3, r=1.8)
    b.label(g(1.55, T3), "-0.024", pos="below left", gap=3)
