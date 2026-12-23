"""T1, Chapter 11: the data and the models that several figures of the chapter share.

water() reads the two isobars of liquid water at 0.101325 MPa and 0.201325 MPa, one row each kelvin from 274.15 K to
372.15 K, from data/T1/nist-webbook-fluids/extract/water-isobars.csv, and works out at each inner row the volume
expansivity alpha = -(1/rho) d rho/dT by a central difference, the isothermal compressibility
kappa = (1/rho) d rho/dp by the difference of the two isobars, and c_p - c_V = T alpha^2/(rho kappa) of
eq:mxr-cp-cv, beside the c_p and c_V of the WebBook. isotherm() reads the isotherm of 298.15 K up to 10.1 MPa.

gas_T(s, v) is the temperature of one mole of nitrogen, an ideal gas with C_V = 5R/2, at the entropy s (J/K, from the
state A at 300 K and 24.94 L) and the volume v (litres), and gas_U its energy C_V T. The band model is the ideal
rubber of sec:mxr-rubber: the tension f = mu A0 (lam - 1/lam^2) with mu proportional to T, mu = 0.40 MPa at 295 K
[@treloar1944], the work of the stretch W/V0 = mu (lam^2/2 + 1/lam - 3/2), and the warming W/(rho c) of a fast stretch,
with rho = 920 kg/m3 and c = 1880 J/(kg K) [@bekkedahl1935]. chain_omega(N, n) is the number of shapes of a chain of N
links with n links to the right.

The drawings share rect(), bottle(), dryer(), hook() and loop(): a rectangle, a bottle of water, a hair dryer with its
stream of warm air, a hook under a beam, and a band of rubber hanging as a loop, in the tint RUBBER of series2.
"""

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1", "nist-webbook-fluids", "extract")
DP = 0.1e6                      # the step of pressure between the two isobars, Pa
R = 8.314462618                 # J/(mol K)
CV = 2.5 * R                    # one mole of nitrogen
TA, VA = 300.0, 24.94           # the state A: K and litres, near 1 bar
G0, T0 = 0.40e6, 295.0          # the shear modulus of the band at T0
RHO_R, C_R = 920.0, 1880.0      # rubber: kg/m3 and J/(kg K)
RUBBER = tint("series2", 0.45)  # the colour of a band
WATER = tint("series1", 0.8)    # water in a bottle
METAL = tint("muted", 0.55)
# copper near 25 °C: the linear expansivity and the density [@haynes2016], the compressibility [@kittel2005], c_p
CU_ALPHA_L, CU_RHO, CU_KAPPA, CU_C, CU_M = 16.5e-6, 8960.0, 0.730e-11, 385.0, 0.063546


def rows(path):
    """The rows of a CSV extract, as dicts of floats, past its comment line."""
    with open(path, encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(x for x in f if not x.startswith("#"))]


def water():
    """The inner rows of the isobars, 275.15 K to 371.15 K, with alpha (1/K), kappa (1/Pa) and the two values of
    c_p - c_V: 'diff' from eq:mxr-cp-cv and 'data' from the WebBook."""
    b = rows(os.path.join(DATA, "water-isobars.csv"))
    out = []
    for i in range(1, len(b) - 1):
        r = dict(b[i])
        rho, t = r["rho_kgm3"], r["T_K"]
        r["alpha"] = -(b[i + 1]["rho_kgm3"] - b[i - 1]["rho_kgm3"]) / (2.0 * rho)
        r["kappa"] = (r["rho_hi_kgm3"] - rho) / (rho * DP)
        r["diff"] = t * r["alpha"] ** 2 / (rho * r["kappa"])
        r["data"] = r["cp_J_kgK"] - r["cv_J_kgK"]
        out.append(r)
    return out


def at(table, t):
    """The row of the table at the temperature t (K)."""
    return next(r for r in table if abs(r["T_K"] - t) < 1e-6)


def isotherm():
    return rows(os.path.join(DATA, "water-298K.csv"))


def gas_T(s, v):
    return TA * (VA / v) ** (R / CV) * math.exp(s / CV)


def gas_U(s, v):
    """The energy in joules."""
    return CV * gas_T(s, v)


def gas_p(s, v):
    """The pressure in Pa (v in litres)."""
    return R * gas_T(s, v) / (v * 1e-3)


def tension(lam, t=T0):
    """f/A0 in Pa: the tension over the unstretched cross-section."""
    return G0 * (t / T0) * (lam - lam ** -2)


def work(lam, t=T0):
    """The work of the stretch for each cubic metre of rubber, J/m3."""
    return G0 * (t / T0) * (lam ** 2 / 2 + 1 / lam - 1.5)


def warming(lam):
    """The rise of temperature of a fast stretch of an ideal rubber from rest, K."""
    return work(lam) / (RHO_R * C_R)


def chain_omega(n_links, n_right):
    return math.comb(n_links, n_right)


def cu_cp_cv():
    """c_p - c_V of copper at 298.15 K, J/(kg K)."""
    a = 3 * CU_ALPHA_L
    return 298.15 * a * a / (CU_RHO * CU_KAPPA)


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=style.VECTOR):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def bottle(c, x, y, w=0.5, h=1.0, fill=WATER, up=True):
    """A bottle of water w wide and h high, standing on (x, y) with its neck up, or hanging from (x, y) by its neck
    with up=False. Gives back the top of its neck."""
    s = 1 if up else -1
    y0 = y if up else y - h
    pts = [(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, 0.68 * h), (x + w / 5, 0.84 * h), (x + w / 5, h),
           (x - w / 5, h), (x - w / 5, 0.84 * h), (x - w / 2, 0.68 * h)]
    c.polygon([(px, y0 + py) for px, py in pts], fill=fill, color="ink", width=style.CTRL)
    return (x, y0 + h) if s > 0 else (x, y)


def dryer(c, x, y, s=1.0, facing=1):
    """A hair dryer from the side with the middle of its body at (x, y), blowing to the right (facing=1) or to the
    left. Gives back the middle of its mouth."""
    f = facing
    c.polygon([(x - 0.06 * s * f, y), (x + 0.06 * s * f, y), (x + 0.03 * s * f, y - 0.42 * s),
               (x - 0.09 * s * f, y - 0.42 * s)], fill=METAL, color="ink", width=style.CTRL)
    c.polygon([(x, y - 0.1 * s), (x + 0.42 * s * f, y - 0.07 * s), (x + 0.42 * s * f, y + 0.07 * s),
               (x, y + 0.1 * s)], fill=METAL, color="ink", width=style.CTRL)
    c.circle((x, y), 0.17 * s, fill=METAL, color="ink", width=style.CTRL)
    return (x + 0.42 * s * f, y)


def warm_air(c, p, q, n=3, gap=0.1, wiggle=0.03):
    """n wavy arrows of warm air from near p to near q, side by side."""
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    for k in range(n):
        o = (k - (n - 1) / 2) * gap
        pts = []
        for i in range(41):
            t = i / 40
            w = wiggle * math.sin(6 * math.pi * t)
            pts.append((x0 + ux * d * t - uy * (o + w), y0 + uy * d * t + ux * (o + w)))
        c.path(pts, color="series5", width=style.CTRL, arrow="->")


def hook(c, x, y, w=0.6):
    """A beam w wide whose lower face is at y, and a hook under it at x. Gives back the bottom of the hook."""
    rect(c, x - w / 2, y, x + w / 2, y + 0.08, fill=METAL, width=style.CTRL)
    c.path([(x, y), (x, y - 0.12)], color="ink", width=style.VECTOR)
    c.arc((x, y - 0.17), 0.05, 90, -200, color="ink", width=style.VECTOR)
    return (x, y - 0.22)


def loop(c, top, bottom, w=0.08):
    """A band hanging as a loop from the point top to the point bottom, its two strands w apart."""
    (xt, yt), (xb, yb) = top, bottom
    for sgn in (-1, 1):
        c.path([(xt, yt), (xt + sgn * w / 2, yt - 0.06), (xb + sgn * w / 2, yb + 0.06), (xb, yb)], color="series2",
               width=2.2)
