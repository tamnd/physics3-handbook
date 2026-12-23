"""A1, Chapter 10, fig:mwy-rotation-curve. The rotation curve of the Milky Way: the circular speed against the
distance from the centre, from two kinds of data, with the curve the outer disk would follow if all the mass sat
inside the orbit of the Sun.

The dots with error bars are the 38 points of Eilers et al. 2019 (eilers2019), from 5.3 to 24.8 kpc: the motions of
red giants with Gaia and APOGEE, for R_sun = 8.122 kpc. The small grey dots are the terminal velocities of the 21 cm
line of hydrogen of McClure-Griffiths and Dickey 2016 (mccluregriffiths2016), 748 lines of sight from l = 18.4 to
67.0 degrees, taken in bins of 1 degree (49 bins) and turned into a circular speed by the tangent point method
(eq:mwy-tangent): R = R0 sin l and v_c = v_t + V0 sin l, with the R0 = 8.2 kpc and V0 = 230 km/s of this chapter.
They cover 2.6 to 7.5 kpc. The dashed accent curve is v = V0 sqrt(R0 / R) beyond the Sun: the speed a Keplerian
orbit would have if the mass inside the Sun's orbit were all the mass. At 24.8 kpc it gives 132 km/s, while Eilers
et al. measure 198 km/s; the mass inside 24.8 kpc is then (198/132)^2 = 2.3 times the mass inside the Sun's orbit
(eq:mwy-mass-inside).
"""

import math
import os

import numpy as np

from _a1_10 import DATA, R0, V0, rows
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE_RC = os.path.join(DATA, "rotation-curve", "extract")
EI = rows(os.path.join(HERE_RC, "eilers2019-vc.csv"))
ER = np.array([r["R_kpc"] for r in EI])
EV = np.array([r["vc_kms"] for r in EI])
ELO = np.array([r["sigma_minus_kms"] for r in EI])
EHI = np.array([r["sigma_plus_kms"] for r in EI])
HI = rows(os.path.join(HERE_RC, "hi-terminal-velocities.csv"))
HL = np.array([r["l_deg"] for r in HI])
HV = np.array([r["vt_kms"] for r in HI])
BINS = np.floor(HL).astype(int)
KEYS = sorted(set(BINS))
BL = np.array([HL[BINS == k].mean() for k in KEYS])
BV = np.array([HV[BINS == k].mean() for k in KEYS])
HR = R0 * np.sin(np.radians(BL))
HC = BV + V0 * np.sin(np.radians(BL))
KEP_END = V0 * math.sqrt(R0 / ER[-1])
assert len(EI) == 38 and len(HI) == 748 and len(KEYS) == 49
assert abs(ER[-1] - 24.82) < 0.01 and abs(EV[-1] - 198.4) < 0.1 and abs(KEP_END - 132) < 0.5
assert abs((EV[-1] / KEP_END) ** 2 - 2.25) < 0.01
assert 2.5 < HR.min() < 2.7 and 7.4 < HR.max() < 7.6 and 205 < HC.min() and HC.max() < 250

ALT = ("A graph of the circular speed, from 0 to 300 kilometres per second, against the distance from the centre "
       "of the Galaxy, from 0 to 26 kiloparsecs. Grey dots from the 21 centimetre line of hydrogen run from 2.6 "
       "to 7.5 kiloparsecs at 205 to 250 kilometres per second. Black dots with error bars from the stars of Gaia "
       "run from 5 to 25 kiloparsecs, near 230 kilometres per second at first and falling slowly to about 200. "
       "The Sun sits at 8.2 kiloparsecs and 230 kilometres per second. A dashed curve starts at the Sun and falls "
       "to 132 kilometres per second at 25 kiloparsecs: the speed if all the mass were inside the orbit of the "
       "Sun. The measured points stay far above it.")

BOX = (0.0, 0.0, 4.6, 2.3)


@figure("a1-10-rotation-curve", size=(FULL, 2.75), aspect="auto", alt=ALT)
def rotation_curve(c):
    f = ph.Frame(c, (0, 26), (0, 300), box=BOX)
    f.axes("R", "v_c", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[0, 100, 200, 300], over=(0.2, 0.15))
    f.curve(lambda r: V0 * math.sqrt(R0 / r), R0, 25.5, color="accent", width=style.CURVE, dash="dashed")
    for r, v in zip(HR, HC):
        c.point(f(r, v), color="muted", r=1.1)
    for r, v, lo, hi in zip(ER, EV, ELO, EHI):
        c.segment(f(r, v - lo), f(r, v + hi), color="ink", width=style.CTRL)
        c.point(f(r, v), color="ink", r=1.3)
    c.point(f(R0, V0), color="ink", hollow=True, r=2.8)
    c.segment(f(R0, V0), f(R0 - 1.6, 272), color="ink", width=style.CTRL)
    c.text(f(R0 - 1.6, 272), "Sun", pos="above", gap=1)
    c.text(f(3.8, 200), "hydrogen, 21 cm", pos="below", gap=2, color="muted")
    c.text(f(14.0, 228), "stars, Gaia", pos="above", gap=2)
    c.text(f(16.5, V0 * math.sqrt(R0 / 16.5)), "all the mass inside the Sun's orbit", pos="below left", gap=3,
           color="accent")
