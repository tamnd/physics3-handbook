"""Q1, Chapter 8, fig:bhr-lab-calibration. The calibration of the sample record of lab:bhr-sun-and-flame, from
simulated readings: the five mercury lines of Chapter 1 (HG_LAB and HG_READ of _q1_01) and four neon lines from the
NIST ASD (data/Q1/nist-flame-lines/extract/ne-lines.csv) at the pixels 2116, 2508, 2592 and 2677, which are the model
pixels of the spectrometer of Chapter 1 with a random reading error of 1.5 px (seed 1913). The cubic eq:bhr-cubic is
fitted by least squares in x = X - 1600 px; the dashed curve is the quadratic of eq:cri-calibration through the five
mercury lines only. The residuals of the cubic are drawn with the band +-s. The program checks the coefficients, the
residuals, s and the values at the pixel of H-alpha, 2642 px, that Section 8 and the alt text name.
"""

import math

import numpy as np
from _q1_01 import HG_LAB, HG_READ, LAB_XC, lab_cal, lab_fit, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: the wavelength from 380 to 720 nm against the pixel position from 1000 to 3000 px. Five "
       "mercury points from 1120 to 2074 px and four neon points from 2116 to 2677 px lie on a gently bending fitted "
       "curve. A dashed curve, the quadratic through the mercury points only, leaves it beyond 2074 px and lies about "
       "11 nm higher at 2642 px, where a vertical line is labelled H alpha. Panel b: the residuals of the nine points "
       "from the cubic, between minus 0.31 and plus 0.27 nm, around a zero line, inside a shaded band of plus and minus"
       " 0.26 nm.")

NE_NAMED = ("585.24878", "640.2248", "650.65277", "659.89528")
NE_ALL = {r["obs_wl_air_nm"]: float(r["obs_wl_air_nm"]) for r in rows("nist-flame-lines", "ne-lines")}
NE = tuple(NE_ALL[k] for k in NE_NAMED)
NE_READ = (2116, 2508, 2592, 2677)          # px, simulated
XS = np.array(HG_READ + NE_READ, dtype=float)
YS = np.array(HG_LAB + NE)
A = np.vstack([(XS - LAB_XC) ** k for k in range(4)]).T
B = np.linalg.lstsq(A, YS, rcond=None)[0]
RES = YS - A @ B
S = math.sqrt(float(RES @ RES) / (len(XS) - 4))
COV = S * S * np.linalg.inv(A.T @ A)
SD = np.sqrt(np.diag(COV))


def cubic(x: float) -> float:
    return float(sum(B[k] * (x - LAB_XC) ** k for k in range(4)))


BQ = lab_fit()[0]
HA_PX = 2642
assert f"{B[0]:.2f}" == "496.51" and f"{SD[0]:.2f}" == "0.28"
assert f"{B[1]:.5f}" == "0.18513" and f"{SD[1]:.5f}" == "0.00037"
assert f"{B[2] * 1e5:.2f}" == "-1.90" and f"{SD[2] * 1e5:.2f}" == "0.15"
assert f"{B[3] * 1e8:.2f}" == "-1.12" and f"{SD[3] * 1e8:.2f}" == "0.14"
assert f"{COV[2, 3] / (SD[2] * SD[3]):.2f}" == "-0.97"
assert f"{RES.min():.2f}" == "-0.31" and f"{RES.max():.2f}" == "0.27" and f"{S:.2f}" == "0.26"
assert f"{lab_cal(BQ, HA_PX):.1f}" == "667.0" and f"{lab_cal(BQ, HA_PX) - 656.279:.1f}" == "10.7"
assert round(lab_cal(BQ, HA_PX) - cubic(HA_PX)) == 11
QD = np.vstack([(XS - LAB_XC) ** k for k in range(3)]).T
RQ = YS - QD @ np.linalg.lstsq(QD, YS, rcond=None)[0]
assert f"{np.abs(RQ).max():.2f}" == "1.33" and f"{math.sqrt(float(RQ @ RQ) / 6):.2f}" == "0.87"


def dots(c, g, ys):
    for x, y in zip(HG_READ, ys[:5]):
        g.point(x, y, color="ink", r=2.0)
    for x, y in zip(NE_READ, ys[5:]):
        c.point(g(x, y), color="accent", hollow=True, r=2.2)


@figure("q1-08-lab-calibration", size=(FULL, 2.6), panels=2, ratios=(1.35, 1), share=False, alt=ALT)
def lab_calibration(a, b):
    g = ph.Frame(a, (1000, 3000), (380, 720), box=(0, 0, 5.0, 3.0))
    g.axes("X", r"\lambda", "px", "nm", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[400, 500, 600, 700],
           grid=False, over=(0.3, 0.3))
    g.curve(cubic, 1100, 2700, color="accent", width=style.CURVE)
    g.curve(lambda x: lab_cal(BQ, x), 1100, 2700, color="muted", width=style.CTRL, dash="dashed")
    a.segment(g(HA_PX, 380), g(HA_PX, 690), color="muted", width=style.CONSTR)
    a.label(g(HA_PX, 380) + (0.05, 0.25), r"\mathrm{H}\alpha", pos="right", size="footnotesize", gap=2)
    dots(a, g, YS)
    a.caption = "the fit"

    h = ph.Frame(b, (1000, 3000), (-0.6, 0.6), box=(0, 0, 3.6, 3.0))
    h.axes("X", r"\lambda - \lambda_\mathrm{fit}", "px", "nm", xticks=[1000, 2000, 3000], yticks=[-0.5, 0, 0.5],
           xat=-0.6, grid=False, over=(0.3, 0.3))
    b.region([h(1000, -S), h(3000, -S), h(3000, S), h(1000, S)], color="accent", k=0.85)
    b.segment(h(1000, 0), h(3000, 0), color="muted", width=style.CONSTR, dash="dashed")
    dots(b, h, RES)
    b.caption = "residuals"
