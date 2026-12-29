"""B2, Chapter 4: the data and the models that the figures of the chapter share.

The steam tables (data/B2/steam-tables/extract, NIST Chemistry WebBook, IAPWS-95): water on the line of saturation
at chosen pressures, isobars from 398.15 K to 948.15 K, and the compressed liquid at 10 MPa for the feed pump. The
dome of a temperature-entropy diagram comes from the line of saturation of T1 in 1 K steps
(data/T1/nist-webbook-fluids/extract/water-saturation.csv), closed at the critical point of IAPWS-95,
647.096 K (Wagner and Pruss 2002), with s = 4.4070 kJ/(kg K). cycle() gives the states of an ideal Rankine cycle,
as in ex:pwp-rankine and tbl:pwp-improve. The gas turbine uses air as an ideal gas with gamma = 1.4 (sec 3).
"""

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "data")
STEAM = os.path.join(ROOT, "B2", "steam-tables", "extract")
K0 = 273.15
T_CRIT, S_CRIT = 647.096, 4.4070
GAMMA = 1.4
EXP = (GAMMA - 1) / GAMMA


def _rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))


SAT = {r["p_MPa"]: {k: float(v) for k, v in r.items()} for r in _rows(os.path.join(STEAM, "saturation.csv"))}
ISO = {}
for _r in _rows(os.path.join(STEAM, "isobars.csv")):
    ISO.setdefault(_r["p_MPa"], []).append((float(_r["T_K"]), float(_r["h_kJkg"]), float(_r["s_kJkgK"]),
                                            _r["phase"]))
FEED = [(float(r["T_K"]), float(r["h_kJkg"]), float(r["s_kJkgK"]))
        for r in _rows(os.path.join(STEAM, "feed.csv"))]
_DOME = [(float(r["T_K"]), float(r["s_l"]), float(r["s_v"]))
         for r in _rows(os.path.join(ROOT, "T1", "nist-webbook-fluids", "extract", "water-saturation.csv"))]


def dome():
    """The line of saturation as one path (s, T in K): up the liquid side, over the critical point, down the vapour
    side."""
    return [(s, t) for t, s, _ in _DOME] + [(S_CRIT, T_CRIT)] + [(s, t) for t, _, s in reversed(_DOME)]


def at_T(p, T):
    """h and s on the isobar p (a string in MPa) at the tabulated temperature T in K."""
    for t, h, s, _ in ISO[p]:
        if abs(t - T) < 1e-6:
            return h, s
    raise KeyError((p, T))


def isobar_ts(p, s0, s1):
    """The points (s, T) of the isobar p between the entropies s0 and s1, with its states of saturation, for the
    part of the curve above 398.15 K."""
    return [(s, t) for t, h, s, _ in ISO[p] if s0 - 1e-9 <= s <= s1 + 1e-9]


def expand_to(p, s0):
    """h and T on the superheated part of the isobar p where s = s0, by a straight line between the rows."""
    pts = [(t, h, s) for t, h, s, ph in ISO[p] if ph in ("vapor", "supercritical")]
    for a, b in zip(pts, pts[1:]):
        if a[2] <= s0 <= b[2]:
            f = (s0 - a[2]) / (b[2] - a[2])
            return a[1] + f * (b[1] - a[1]), a[0] + f * (b[0] - a[0])
    raise ValueError((p, s0))


def wet(pc, s0):
    """h and the share of vapour x of wet steam at the pressure pc with the entropy s0."""
    c = SAT[pc]
    x = (s0 - c["s_l"]) / (c["s_v"] - c["s_l"])
    return c["h_l"] + x * (c["h_v"] - c["h_l"]), x


def cycle(pb="10", Tb=773.15, pc="0.01"):
    """The ideal Rankine cycle with a boiler at pb, steam at Tb and a condenser at pc. Gives back a dict of the
    states 1 to 4 as (h, s, T in K), the work, the heat and the efficiency."""
    c = SAT[pc]
    h1, s1, T1 = c["h_l"], c["s_l"], c["T_K"]
    wp = c["v_l"] * (float(pb) - float(pc)) * 1000
    h2 = h1 + wp
    h3, s3 = at_T(pb, Tb)
    h4, x4 = wet(pc, s3)
    wt, qin = h3 - h4, h3 - h2
    return {"1": (h1, s1, T1), "2": (h2, s1, T1), "3": (h3, s3, Tb), "4": (h4, s3, T1), "x4": x4, "wp": wp,
            "wt": wt, "qin": qin, "eta": (wt - wp) / qin, "Tmean": qin / (s3 - s1)}


def liquid_10mpa():
    """The points (s, T, h) of liquid water at 10 MPa from the feed pump to the first row of the isobar, 398.15 K.
    The rows of feed.csv end at 325 K; a straight line joins them to the isobar."""
    return [(s, t, h) for t, h, s in FEED if t >= 319] + [(s, t, h) for t, h, s, _ in ISO["10"] if t < 400]


def brayton(rp, T1=288.15, T3=1644.15, eta_c=1.0, eta_t=1.0):
    """The temperatures and the efficiency of a Brayton cycle with machines of the given efficiencies."""
    k = rp ** EXP
    T2 = T1 * (1 + (k - 1) / eta_c)
    T4 = T3 * (1 - eta_t * (1 - 1 / k))
    return T2, T4, ((T3 - T4) - (T2 - T1)) / (T3 - T2)
