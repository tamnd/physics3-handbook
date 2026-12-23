"""T1, Chapter 12: the data and the models that several figures of the chapter share.

water() and co2() read the lines of saturation of water (274.15 K to 646.15 K) and of carbon dioxide (217 K to 304 K),
one row each kelvin, from data/T1/nist-webbook-fluids/extract/water-saturation.csv and co2-saturation.csv: the
pressure in MPa, and the density, the enthalpy, the entropy and c_p of the liquid (l) and of the vapour (v).
ps(T) is the vapour pressure of water in Pa between the rows, straight in ln p against T, and tb(p) its inverse, the
boiling point in K. ps_wagner(T) is the equation of Wagner and Pruss for the vapour pressure [@wagner2002].

The lines of ice come from IAPWS R14-08 [@iapws2011]: subl_ice(T) for ice Ih with vapour, and melt_ice(T) for ice Ih
from 251.165 K to 273.16 K and for the ices III, V, VI and VII above. The lines of solid carbon dioxide come from
Span and Wagner [@span1996]: subl_co2(T) and melt_co2(T).

The two integrated forms of sec:phs-clapeyron start at the normal boiling point T0 = tb(101325 Pa): p_const(T) is
eq:bol-cc with L0 = 2256.4 kJ/kg, and p_lin(T) is eq:phs-cc-linear with L = L0 + lam (T - T0) and
lam = -2.65 kJ/(kg K), the slope of the latent heat between 80 °C and 120 °C. tb_const(p) and tb_lin(p) are their
inverses. isa(z) is the pressure of the standard atmosphere [@ussa1976] at the height z in metres, and PLACES the
five places of fig:phs-opening.

mu_sat(T) is the chemical potential on the line, M (h_l - T s_l), in J/mol, from the reference of the data.
mu_liq(T, p) and mu_vap(T, p) move it off the line: the liquid by M v_l (p - p_s), the vapour as an ideal gas by
R T ln(p/p_s) (eq:phs-mu-gas). The drawings share pot(), a pot of water on a flame, and RIM for the steel.
"""

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1", "nist-webbook-fluids", "extract")
R = 8.314462618                 # J/(mol K)
MW = 0.018015268                # kg/mol, water
MC = 0.0440098                  # kg/mol, carbon dioxide
TT, PT = 273.16, 611.657        # the triple point of water [@wagner2002]
TC, PC, RHOC = 647.096, 22.064e6, 322.0  # the critical point of water
TT2, PT2 = 216.592, 0.51795e6   # the triple point of carbon dioxide [@span1996]
TC2, PC2, RHOC2 = 304.1282, 7.3773e6, 467.6  # the critical point of carbon dioxide
L0, LAM = 2256.4e3, -2650.0     # J/kg and J/(kg K)
PLACES = [("Hanoi", 10.0), ("Đà Lạt", 1500.0), ("Fansipan", 3143.0), ("La Paz", 3640.0), ("Everest", 8849.0)]
P_EVEREST = 33.7e3              # measured on the top in 1981 [@west1983]
WATER = tint("series1", 0.8)
STEEL = tint("muted", 0.55)
FLAME = tint("series5", 0.35)


def rows(path):
    """The rows of a CSV extract, as dicts of floats, past its comment line."""
    with open(path, encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(x for x in f if not x.startswith("#"))]


def water():
    return rows(os.path.join(DATA, "water-saturation.csv"))


def co2():
    return rows(os.path.join(DATA, "co2-saturation.csv"))


def at(table, t):
    """The row of the table at the temperature t (K)."""
    return next(r for r in table if abs(r["T_K"] - t) < 1e-6)


W = water()


def ps(t, table=W):
    """The vapour pressure in Pa at t (K), straight in ln p between the rows."""
    for a, b in zip(table, table[1:]):
        if a["T_K"] <= t <= b["T_K"]:
            f = (t - a["T_K"]) / (b["T_K"] - a["T_K"])
            return 1e6 * math.exp((1 - f) * math.log(a["p_MPa"]) + f * math.log(b["p_MPa"]))
    raise ValueError(t)


def invert(fn, p, lo=274.15, hi=646.15):
    """The temperature where the rising function fn reaches p, by halving."""
    for _ in range(80):
        m = (lo + hi) / 2
        if fn(m) < p:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def tb(p):
    return invert(ps, p)


def ps_wagner(t):
    """The vapour pressure of water in Pa [@wagner2002]."""
    th = 1 - t / TC
    a = (-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502)
    e = (1, 1.5, 3, 3.5, 4, 7.5)
    return PC * math.exp(TC / t * sum(ai * th ** ei for ai, ei in zip(a, e)))


def subl_ice(t):
    """The pressure of ice Ih with its vapour, Pa, below the triple point [@iapws2011]."""
    th = t / TT
    a = (-21.2144006, 27.3203819, -6.10598130)
    b = (0.00333333333, 1.20666667, 1.70333333)
    return PT * math.exp(sum(ai * th ** bi for ai, bi in zip(a, b)) / th)


def melt_ice(t):
    """The melting pressure of ice in Pa [@iapws2011]: ice Ih from 251.165 K to 273.16 K, ice III to 256.164 K, ice V
    to 273.31 K, ice VI to 355 K and ice VII above. Below 273.16 K the branch is ice Ih."""
    if t <= TT:
        th = t / TT
        a = (0.119539337e7, 0.808183159e5, 0.333826860e4)
        b = (3.0, 25.75, 103.75)
        return PT * (1 + sum(ai * (1 - th ** bi) for ai, bi in zip(a, b)))
    if t <= 273.31:
        return 350.1e6 * (1 - 1.18721 * (1 - (t / 256.164) ** 8))
    if t <= 355.0:
        return 632.4e6 * (1 - 1.07476 * (1 - (t / 273.31) ** 4.6))
    th = t / 355.0
    return 2216e6 * math.exp(1.73683 * (1 - 1 / th) - 0.0544606 * (1 - th ** 5) + 0.806106e-7 * (1 - th ** 22))


def melt_ice3(t):
    """Ice III with the liquid, 251.165 K to 256.164 K, and ice V from 256.164 K to 273.31 K."""
    if t <= 256.164:
        return 208.566e6 * (1 - 0.299948 * (1 - (t / 251.165) ** 60))
    if t <= 273.31:
        return 350.1e6 * (1 - 1.18721 * (1 - (t / 256.164) ** 8))
    return melt_ice(t)


def subl_co2(t):
    """The pressure of solid carbon dioxide with its vapour, Pa [@span1996]."""
    th = 1 - t / TT2
    return PT2 * math.exp(TT2 / t * (-14.740846 * th + 2.4327015 * th ** 1.9 - 5.3061778 * th ** 2.9))


def melt_co2(t):
    """The melting pressure of carbon dioxide, Pa [@span1996]."""
    x = t / TT2 - 1
    return PT2 * (1 + 1955.5390 * x + 2055.4593 * x * x)


T0 = tb(101325.0)
assert round(T0, 3) == 373.124


def p_const(t):
    return 101325.0 * math.exp(-L0 * MW / R * (1 / t - 1 / T0))


def p_lin(t):
    return 101325.0 * math.exp(MW / R * ((L0 - LAM * T0) * (1 / T0 - 1 / t) + LAM * math.log(t / T0)))


def tb_const(p):
    return invert(p_const, p, 250.0, 700.0)


def tb_lin(p):
    return invert(p_lin, p, 250.0, 700.0)


def isa(z):
    """The pressure of the standard atmosphere at the height z (m) above the sea, Pa, in the lowest layer."""
    h = 6356766.0 * z / (6356766.0 + z)
    return 101325.0 * (1 - 0.0065 * h / 288.15) ** (9.80665 * 0.0289644 / (8.3144598 * 0.0065))


def mu_sat(t):
    """The chemical potential on the line of saturation, J/mol, at a row of the data."""
    r = at(W, t)
    return MW * (r["h_l"] - t * r["s_l"]) * 1e3


def mu_liq(t, p):
    r = at(W, t)
    return mu_sat(t) + MW * (p - r["p_MPa"] * 1e6) / r["rho_l"]


def mu_vap(t, p):
    r = at(W, t)
    return mu_sat(t) + R * t * math.log(p / (r["p_MPa"] * 1e6))


def flame(c, x, y, s=1.0):
    """A small flame standing on (x, y)."""
    pts = [(x - 0.12 * s, y), (x - 0.08 * s, y + 0.13 * s), (x - 0.03 * s, y + 0.08 * s), (x, y + 0.26 * s),
           (x + 0.03 * s, y + 0.08 * s), (x + 0.08 * s, y + 0.13 * s), (x + 0.12 * s, y)]
    c.polygon(pts, fill=FLAME, color="series5", width=style.CTRL)


def pot(c, x, y, w=0.44, h=0.28):
    """A pot of boiling water on a flame, the flame standing on (x, y). Gives back the middle of the top of the pot."""
    flame(c, x - w / 4, y, 0.8)
    flame(c, x + w / 4, y, 0.8)
    y0 = y + 0.2
    c.polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + 0.8 * h), (x - w / 2, y0 + 0.8 * h)], fill=WATER,
              color=WATER, width=style.CTRL)
    c.path([(x - w / 2, y0 + h), (x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h)], color="ink",
           width=style.VECTOR)
    for dx, dy in ((-0.1, 0.3), (0.06, 0.5), (0.12, 0.25)):
        c.circle((x + dx * w / 0.44, y0 + dy * h), 0.025, fill="white", color="ink", width=style.CONSTR)
    for dx in (-0.08, 0.08):
        pts = [(x + dx + 0.03 * math.sin(6 * t), y0 + h + 0.05 + 0.22 * t) for t in [k / 10 for k in range(11)]]
        c.path(pts, color="muted", width=style.CONSTR)
    return (x, y0 + h)
