"""E3, Chapter 4, fig:opi-lab-record (lab:opi-two-lens-telescope). The SIMULATED readings of the lab, not a
measurement: the angular magnification |M_A| in three ways.

- bricks: the five counts of bare courses beside two telescope courses, 7.6, 8.1, 7.8, 8.0, 7.9, halved: 3.80, 4.05,
  3.90, 4.00, 3.95. Mean 7.88/2 = 3.94, standard error 0.19/sqrt(5)/2 = 0.04.
- exit pupil: 40.0/D_ep for D_ep = 10.5, 10.0, 10.0, 10.5, 10.0 mm: 3.81, 4.00, 4.00, 3.81, 4.00. Mean D_ep = 10.2
  +- 0.1 mm, so 40.0/10.2 = 3.92 +- 0.07 (D = 40.0 +- 0.5 mm, the errors added in quadrature).
- focal lengths: 101.8/25.9 = 3.93 +- 0.08 (2 per cent), also the grey band.
Each reading a small hollow dot on the left of its group, the mean a dot with its error bar (all asserted).
"""

import math

import numpy as np

from _e3_04 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

COUNTS = np.array([7.6, 8.1, 7.8, 8.0, 7.9])
BRICKS = COUNTS / 2
D_OBJ, DD_OBJ = 40.0, 0.5
D_EP = np.array([10.5, 10.0, 10.0, 10.5, 10.0])
PUPIL = D_OBJ / D_EP
FO, FE = 101.8, 25.9

M_B = COUNTS.mean() / 2
E_B = COUNTS.std(ddof=1) / math.sqrt(5) / 2
assert round(COUNTS.mean(), 2) == 7.88 and round(COUNTS.std(ddof=1), 2) == 0.19 and round(E_B * 2, 2) == 0.09
assert round(M_B, 2) == 3.94 and round(E_B, 2) == 0.04
assert [f"{v:.2f}" for v in BRICKS] == ["3.80", "4.05", "3.90", "4.00", "3.95"]
assert [f"{v:.2f}" for v in PUPIL] == ["3.81", "4.00", "4.00", "3.81", "4.00"]
DEP, E_DEP = D_EP.mean(), D_EP.std(ddof=1) / math.sqrt(5)
assert round(DEP, 1) == 10.2 and round(E_DEP, 1) == 0.1
M_P = D_OBJ / DEP
E_P = M_P * math.hypot(DD_OBJ / D_OBJ, E_DEP / DEP)
assert round(M_P, 2) == 3.92 and round(E_P, 2) == 0.07
M_F = FO / FE
E_F = 0.02 * M_F
assert round(M_F, 2) == 3.93 and round(E_F, 2) == 0.08
# the three agree within their errors
assert abs(M_B - M_F) < E_B + E_F and abs(M_P - M_F) < E_P + E_F

GROUPS = [("bricks", 1.0, BRICKS, M_B, E_B, r"3.94 \pm 0.04"),
          ("exit pupil", 2.4, PUPIL, M_P, E_P, r"3.92 \pm 0.07"),
          ("focal lengths", 3.8, None, M_F, E_F, r"3.93 \pm 0.08")]
XR, YR = (0.4, 4.7), (3.7, 4.15)

ALT = ("A graph of simulated readings of the angular magnification, from 3.7 to 4.15, in three groups. Bricks: five "
       "readings from 3.80 to 4.05, with the mean 3.94 plus or minus 0.04. Exit pupil: five readings of 3.81 and "
       "4.00, with the mean 3.92 plus or minus 0.07. Focal lengths: one value, 3.93 plus or minus 0.08. A grey band "
       "from 3.85 to 4.01 marks f o over f e, 3.93 plus or minus 0.08. All three means lie inside the band.")


@figure("e3-04-lab-record", size=(W(1.0), 2.2), alt=ALT)
def lab_record(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 4.3, 2.0))
    c.region([f(XR[0], M_F - E_F), f(XR[1], M_F - E_F), f(XR[1], M_F + E_F), f(XR[0], M_F + E_F)], color="muted",
             k=0.75)
    f.axes("", r"|M_\mathrm{A}|", "", "", xticks=[g[1] for g in GROUPS], xticklabels=["", "", ""],
           yticks=[3.7, 3.8, 3.9, 4.0, 4.1], grid=False)
    for y in (3.8, 3.9, 4.0, 4.1):
        c.path([f(XR[0], y), f(XR[1], y)], color="light", width=style.GRID, layer=0)
    for name, x, vals, m, e, text in GROUPS:
        if vals is not None:
            xs = x - 0.36 + 0.07 * np.arange(len(vals))
            f.errorbars(xs, vals, r=1.6, hollow=True)
        f.errorbars([x + 0.05], [m], yerr=e, color="accent", r=2.2)
        c.label(f(x + 0.1, m), text, pos="right")
        c.text(f(x - 0.1, YR[0]) - (0.0, 0.2), name, pos="below")
    c.label(f(XR[1], M_F + E_F), r"f_\mathrm{o}/f_\mathrm{e}", pos="above left")
    c.text(f(XR[1] - 0.05, 3.75), "simulated readings", pos="left")
