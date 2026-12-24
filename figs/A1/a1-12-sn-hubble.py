"""A1, Chapter 12, fig:bbg-sn-hubble. The Hubble diagram of the supernovae of 1998: the distance modulus of type Ia
supernovae against the redshift, with three models, and below it the difference from an empty universe.

Data: data/A1/perlmutter1999, Tables 1 and 2 of Perlmutter and others 1999 (perlmutter1999), from the source of the
paper on arXiv: 42 supernovae of the Supernova Cosmology Project at z = 0.17 to 0.83 (filled dots) and 18 of the
Calan/Tololo survey at z = 0.014 to 0.101 (open dots). The figure draws the 54 of the primary fit of the paper, Fit C;
the 6 that the paper leaves out of it (two outliers in the residuals, two in the stretch, two likely reddened) are not
drawn. Each point is m_B^eff, the peak magnitude in rest-frame B corrected for the width of the light curve, with its
total error (column 10, which includes an intrinsic scatter of 0.17 mag).

The paper gives magnitudes, not distances. The distance modulus is mu = m_B^eff - M_B. The models are drawn for
H0 = 67.4 km/s/Mpc (planck2020), and M_B is the value that makes the 16 nearby supernovae of Fit C agree on average
(weighted by 1/sigma^2) with the model Omega_m = 0.3, Omega_L = 0.7: M_B = -19.29, the "about -19.3" of the text. (Only
M_B - 5 log10 H0 is measured; a different H0 shifts every point and every curve together.) The models, with
lum_distance in _a1_12.py: an empty universe (Omega_m = Omega_L = 0, d_L = (c/H0) z (1 + z/2)), matter only
(Omega_m = 1, d_L = 2 (c/H0)(1 + z)(1 - 1/sqrt(1 + z))), and a flat universe with Omega_m = 0.3, Omega_L = 0.7.

Numbers checked below: 60 supernovae, 54 in Fit C (38 SCP, 16 Calan/Tololo); M_B = -19.29; chi2 of the 38 far ones,
with M_B fixed for each model by the near ones, 44.6 for 0.3/0.7, 52.2 for the empty universe and 127 for matter only; a flat fit to
the 54 with M_B free gives Omega_m = 0.28 (chi2 smallest; the paper, Fit C: 0.28 +0.09 -0.08); at z = 0.5 the model
0.3/0.7 is 0.12 mag fainter than the empty universe and 0.40 mag fainter than matter only (the text: "about 0.4
magnitudes"); the far supernovae lie on average 0.12 +- 0.04 mag above the empty universe (with M_B from 0.3/0.7).
"""

import csv
import math
import os

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

with open(os.path.join(s.DATA, "perlmutter1999", "extract", "perlmutter1999-sne.csv"), newline="") as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
assert len(ROWS) == 60, len(ROWS)
SN = [r for r in ROWS if r["fit_c"] == "1"]
Z = np.array([float(r["z"]) for r in SN])
M_EFF = np.array([float(r["m_b_eff"]) for r in SN])
SIG = np.array([float(r["sigma_m_b_eff"]) for r in SN])
NEAR = np.array([r["sample"] == "CT" for r in SN])
assert len(SN) == 54 and NEAR.sum() == 16 and (~NEAR).sum() == 38, (len(SN), NEAR.sum())

H0 = 67.4
MODELS = {"lcdm": (0.3, 0.7), "empty": (0.0, 0.0), "eds": (1.0, 0.0)}
W = 1 / SIG ** 2
MU_L = s.dist_modulus(Z, *MODELS["lcdm"], H0)
M_B = float(np.sum((W * (M_EFF - MU_L))[NEAR]) / np.sum(W[NEAR]))
assert abs(M_B + 19.294) < 0.001, M_B
MU = M_EFF - M_B


def chi2_far(om, ol):
    """chi2 of the far supernovae for one model, with M_B fixed for that model by the near ones."""
    mu = s.dist_modulus(Z, om, ol, H0)
    m_b = np.sum((W * (M_EFF - mu))[NEAR]) / np.sum(W[NEAR])
    return float(np.sum((((M_EFF - m_b - mu) / SIG) ** 2)[~NEAR]))


CHI = {k: chi2_far(*v) for k, v in MODELS.items()}
assert abs(CHI["lcdm"] - 44.6) < 0.1 and abs(CHI["empty"] - 52.2) < 0.1 and abs(CHI["eds"] - 127.4) < 0.2, CHI
# a flat fit with M_B free, on a grid of Omega_m in steps of 0.01
FLAT = []
for om in np.arange(0.0, 1.0001, 0.01):
    mu = s.dist_modulus(Z, om, 1 - om, H0)
    off = np.sum(W * (M_EFF - mu)) / np.sum(W)
    FLAT.append((float(np.sum(((M_EFF - mu - off) / SIG) ** 2)), round(float(om), 2)))
assert min(FLAT)[1] == 0.28, min(FLAT)
# the empty and matter-only formulas, and the gaps at z = 0.5
for zz in (0.1, 0.5, 1.0):
    assert abs(s.lum_distance(zz, 0, 0) - zz * (1 + zz / 2)) < 1e-9, zz
    assert abs(s.lum_distance(zz, 1, 0) - 2 * (1 + zz) * (1 - 1 / math.sqrt(1 + zz))) < 1e-9, zz


def gap(z, key):
    """mu of a model minus mu of the empty universe."""
    return float(s.dist_modulus(z, *MODELS[key], H0) - s.dist_modulus(z, 0, 0, H0))


assert abs(gap(0.5, "lcdm") - 0.12) < 0.005 and abs(gap(0.5, "lcdm") - gap(0.5, "eds") - 0.40) < 0.005, (gap(0.5, "lcdm"), gap(0.5, "eds"))
RES = MU - s.dist_modulus(Z, 0, 0, H0)
FAR_MEAN = float(np.sum((W * RES)[~NEAR]) / np.sum(W[~NEAR]))
assert abs(FAR_MEAN - 0.12) < 0.01 and abs(1 / math.sqrt(np.sum(W[~NEAR])) - 0.038) < 0.001, (FAR_MEAN, 1 / math.sqrt(np.sum(W[~NEAR])))
assert RES.min() - SIG.max() > -1.2 and RES.max() + SIG.max() < 1.6, (RES.min(), RES.max())

LX = (-2.0, 0.0)                           # log10 z
ZT = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
STYLE = {"lcdm": dict(color="accent", width=style.CURVE),
         "empty": dict(color="ink", width=style.CONSTR, dash="dashed"),
         "eds": dict(color="ink", width=style.CONSTR, dash="dotted")}
KEY = {"lcdm": r"\Omega_\mathrm{m} = 0.3,\ \Omega_\Lambda = 0.7", "empty": r"\text{empty}",
       "eds": r"\text{matter only},\ \Omega_\mathrm{m} = 1"}

ALT = ("A graph in two panels of the type Ia supernovae of Perlmutter and his colleagues, 1999, against the redshift "
       "on "
       "a logarithmic scale from 0.01 to 1. Top: the distance modulus, from 33 to 44, rises along three model curves "
       "that nearly coincide: a flat universe with 30 percent matter and 70 percent dark energy, an empty universe, "
       "and a universe of matter only. Sixteen near supernovae, open dots below z = 0.1, and 38 far ones, filled dots "
       "from z = 0.17 to 0.83, follow the curves. Bottom: the same points less the empty universe. The near ones "
       "scatter around 0, and the far ones lie on average 0.12 magnitudes above it, with the curve of 70 percent dark "
       "energy, while the curve of matter only falls to 0.3 below 0 at z = 0.5.")


@figure("a1-12-sn-hubble", size=(FULL, 3.55), aspect="auto", alt=ALT)
def sn_hubble(c):
    top = ph.Frame(c, LX, (32.0, 45.0), box=(0, 2.85, 9.4, 6.9))
    bot = ph.Frame(c, LX, (-1.2, 1.6), box=(0, 0, 9.4, 2.35))
    lz = [math.log10(z) for z in ZT]
    top.axes("", r"\mu", "", "mag", xticks=lz, xticklabels=[""] * len(ZT), yticks=[33, 36, 39, 42, 45])
    bot.axes("z", r"\mu - \mu_\text{empty}", "", "mag", xticks=lz, xticklabels=[f"{z:g}" for z in ZT],
             yticks=[-1, 0, 1])
    zs = np.logspace(-2, 0, 241)
    for key in ("eds", "empty", "lcdm"):
        mu = s.dist_modulus(zs, *MODELS[key], H0)
        top.curve((np.log10(zs), mu), **STYLE[key])
        bot.curve((np.log10(zs), mu - s.dist_modulus(zs, 0, 0, H0)), **STYLE[key])
    for frame, ys in ((top, MU), (bot, RES)):
        for near in (True, False):
            k = NEAR == near
            frame.errorbars(np.log10(Z[k]), ys[k], SIG[k], color="ink", r=1.4, cap=1.6, hollow=near)
    # the key, top left, where the diagram is empty
    x0, y0, dy = 0.25, 6.55, 0.36
    for i, key in enumerate(("lcdm", "empty", "eds")):
        y = y0 - i * dy
        c.path([(x0, y), (x0 + 0.5, y)], **STYLE[key])
        c.label((x0 + 0.62, y), KEY[key], pos="right", size="footnotesize", gap=0)
    for i, (near, words) in enumerate(((False, "38 far: Supernova Cosmology Project"),
                                       (True, "16 near: Calán/Tololo"))):
        y = y0 - (3 + i) * dy
        ph.errorbars(c, [x0 + 0.25], [y], [0.1], color="ink", r=1.4, cap=1.6, hollow=near)
        c.text((x0 + 0.62, y), words, pos="right", size="footnotesize", gap=0)
    # the scale of mu, bottom right of the top panel, under the curves
    c.label((9.3, 3.1), r"H_0 = 67.4\ \mathrm{km/s/Mpc},\ M_B = -19.29", pos="left", size="footnotesize", gap=0)
