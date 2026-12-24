"""A1, Chapter 12, exercise figure fig:bbg-exr-sn. The distance modulus of three model universes against the redshift,
and one supernova at z = 0.5, for the exercise that tells the models apart by one far supernova.

The models, for H0 = 67.4 km/s/Mpc (planck2020), c/H0 = 4448 Mpc, with d_L from lum_distance in _a1_12.py:
- Planck: flat, Omega_m = 0.315, Omega_L = 0.685 (planck2020);
- matter only (Einstein-de Sitter): d_L = 2 (c/H0)(1 + z)(1 - 1/sqrt(1 + z));
- empty: d_L = (c/H0) z (1 + z/2).
The supernova of the exercise: peak apparent magnitude m = 23.03 at z = 0.5, with the peak absolute magnitude of a
type Ia supernova M = -19.3 (the text), so mu = m - M = 42.33.

Numbers checked below, at z = 0.5: d_L = 2927, 2449 and 2780 Mpc and mu = 42.33, 41.94 and 42.22 for Planck, matter
only and empty; the supernova's 42.33 lies on the Planck curve to 0.005, 0.11 above the empty universe and 0.39 above
matter only.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

H0 = 67.4
C_H0 = s.C_KMS / H0                        # c/H0 in Mpc
assert round(C_H0) == 4448, C_H0
MODELS = {"planck": (0.315, 0.685), "eds": (1.0, 0.0), "empty": (0.0, 0.0)}
Z_SN, M_APP, M_ABS = 0.5, 23.03, -19.3
MU_SN = M_APP - M_ABS
assert abs(MU_SN - 42.33) < 1e-9

DL = {k: C_H0 * s.lum_distance(Z_SN, *v) for k, v in MODELS.items()}
MU = {k: float(s.dist_modulus(Z_SN, *v, H0)) for k, v in MODELS.items()}
assert {k: round(v) for k, v in DL.items()} == {"planck": 2927, "eds": 2449, "empty": 2780}, DL
assert {k: round(v, 2) for k, v in MU.items()} == {"planck": 42.33, "eds": 41.94, "empty": 42.22}, MU
assert abs(C_H0 * 2 * 1.5 * (1 - 1 / math.sqrt(1.5)) - DL["eds"]) < 1e-6 and abs(C_H0 * 0.625 - DL["empty"]) < 1e-6
assert abs(MU_SN - MU["planck"]) < 0.005 and round(MU_SN - MU["empty"], 2) == 0.11 and round(MU_SN - MU["eds"], 2) == 0.39

LX = (-2.0, 0.0)                           # log10 z
ZT = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
STYLE = {"planck": dict(color="accent", width=style.CURVE),
         "empty": dict(color="ink", width=style.CONSTR, dash="dashed"),
         "eds": dict(color="ink", width=style.CONSTR, dash="dotted")}
KEY = {"planck": r"\text{Planck},\ \Omega_\mathrm{m} = 0.315,\ \Omega_\Lambda = 0.685", "empty": r"\text{empty}",
       "eds": r"\text{matter only},\ \Omega_\mathrm{m} = 1"}

ALT = ("A graph in two panels of the distance modulus against the redshift on a logarithmic scale from 0.01 to 1, "
       "for a Hubble constant of 67.4. Top: three model curves, the Planck universe, an empty universe and a "
       "universe of matter only, rise together from 33 to 44, and one supernova sits at z = 0.5 and distance "
       "modulus 42.33. Bottom: the same curves less the empty universe. At z = 0.5 the Planck curve is 42.33, the "
       "empty universe 42.22 and matter only 41.94; the supernova lies on the Planck curve.")


@figure("a1-12-exr-sn", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def exr_sn(c):
    top = ph.Frame(c, LX, (32.0, 45.0), box=(0, 2.45, 8.0, 6.0))
    bot = ph.Frame(c, LX, (-0.6, 0.25), box=(0, 0, 8.0, 2.0))
    lz = [math.log10(z) for z in ZT]
    top.axes("", r"\mu", "", "mag", xticks=lz, xticklabels=[""] * len(ZT), yticks=[33, 36, 39, 42, 45])
    bot.axes("z", r"\mu - \mu_\text{empty}", "", "mag", xticks=lz, xticklabels=[f"{z:g}" for z in ZT],
             yticks=[-0.6, -0.4, -0.2, 0, 0.2])
    zs = np.logspace(-2, 0, 241)
    for key in ("eds", "empty", "planck"):
        mu = s.dist_modulus(zs, *MODELS[key], H0)
        top.curve((np.log10(zs), mu), **STYLE[key])
        bot.curve((np.log10(zs), mu - s.dist_modulus(zs, 0, 0, H0)), **STYLE[key])
    lsn = math.log10(Z_SN)
    top.point(lsn, MU_SN, color="ink", r=1.8)
    bot.point(lsn, MU_SN - MU["empty"], color="ink", r=1.8)
    # the values at z = 0.5, beside the curves in the lower panel
    for key, pos in (("planck", "above left"), ("empty", "below right"), ("eds", "below left")):
        c.label(bot(lsn, MU[key] - MU["empty"]), f"{MU[key]:.2f}", pos=pos, size="footnotesize")
    # the key, top left
    x0, y0, dy = 0.2, 5.7, 0.34
    for i, key in enumerate(("planck", "empty", "eds")):
        y = y0 - i * dy
        c.path([(x0, y), (x0 + 0.5, y)], **STYLE[key])
        c.label((x0 + 0.62, y), KEY[key], pos="right", size="footnotesize", gap=0)
    c.point((x0 + 0.25, y0 - 3 * dy), color="ink", r=1.8)
    c.label((x0 + 0.62, y0 - 3 * dy), r"\text{supernova: } z = 0.5,\ \mu = 42.33", pos="right", size="footnotesize",
            gap=0)
    c.label((7.9, 2.7), r"H_0 = 67.4\ \mathrm{km/s/Mpc},\ c/H_0 = 4448\ \mathrm{Mpc}", pos="left", size="footnotesize",
            gap=0)
