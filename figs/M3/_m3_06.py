"""M3, Chapter 6: the numbers and drawing helpers shared by the figures of Small oscillations.

The two unequal pendulums of ex:sml-pendulums and ex:sml-start, the masses and wave numbers of CO2, the emission
of a black body at 288 K per unit of wave number, and a molecule of CO2 drawn on a line with arrows for a shape."""

import csv
import math
import os

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))

# ex:sml-pendulums: two pendulums of one length joined by a spring
G, L, M1, M2, KS = 9.81, 0.50, 0.20, 0.30, 2.0
MU = M1 * M2 / (M1 + M2)
W1 = math.sqrt(G / L)
W2 = math.sqrt(G / L + KS / MU)
assert round(W1, 2) == 4.43 and round(W2, 2) == 6.02 and round(MU, 2) == 0.12
assert round(-M1 / M2, 3) == -0.667

# ex:sml-start: the light bob pulled 4.0 cm aside, the heavy bob held at zero, both let go from rest
X0 = 0.040
A1 = X0 * M1 / (M1 + M2)            # the size of the slow mode in each bob
B1, B2 = X0 * M2 / (M1 + M2), -X0 * M1 / (M1 + M2)   # the fast mode in the light and the heavy bob
assert (round(100 * A1, 2), round(100 * B1, 2), round(100 * B2, 2)) == (1.6, 2.4, -1.6)
T_BEAT = 2 * math.pi / (W2 - W1)
assert round(T_BEAT, 2) == 3.94


def bobs(t):
    """The shifts x1 and x2 of the two bobs in cm at the times t (s)."""
    t = np.asarray(t, dtype=float)
    return (100 * (A1 * np.cos(W1 * t) + B1 * np.cos(W2 * t)),
            100 * (A1 * np.cos(W1 * t) + B2 * np.cos(W2 * t)))


# CO2: masses in u, and the measured fundamentals from data/F3/co2-vibrations (Herzberg 1945 through the CCCBDB)
MO, MC, MC13 = 15.995, 12.000, 13.003
F12, F13 = 1 + 2 * MO / MC, 1 + 2 * MO / MC13
assert round(F12, 3) == 3.666 and round(F13, 3) == 3.460 and round(math.sqrt(F13 / F12), 4) == 0.9715


def co2_bands():
    """The wave numbers (cm^-1) of the symmetric stretch, the bend and the antisymmetric stretch of CO2."""
    path = os.path.join(HERE, "..", "..", "data", "F3", "co2-vibrations", "extract", "co2-modes.csv")
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    meas = {r["description"]: float(r["fundamental_cm1"]) for r in rows}
    return meas["CO2 s-stretch"], meas["bend"], meas["CO2 a-stretch"]


S_STRETCH, BEND, A_STRETCH = co2_bands()
assert (S_STRETCH, BEND, A_STRETCH) == (1333.0, 667.0, 2349.0)
assert round((BEND / A_STRETCH) ** 2, 4) == 0.0806

# A black body at 288 K per unit of wave number: B ~ x^3/(e^x - 1) with x = c2 nu/T
T_GROUND, C2 = 288.0, 1.438777


def planck(nu):
    """The emission per unit of wave number at nu (cm^-1), in units of its peak value."""
    nu = np.asarray(nu, dtype=float)
    x = np.maximum(C2 * nu / T_GROUND, 1e-9)
    xp = 2.821439
    return (x**3 / np.expm1(x)) / (xp**3 / math.expm1(xp))


NU_PEAK = 2.821439 * T_GROUND / C2
assert round(NU_PEAK) == 565
_nu = np.linspace(600, 750, 3001)
_y = planck(_nu)
_band = float(np.sum((_y[1:] + _y[:-1]) / 2 * np.diff(_nu)))
_xp = 2.821439
_total = (math.pi**4 / 15) * (T_GROUND / C2) / (_xp**3 / math.expm1(_xp))
BAND_SHARE = _band / _total
assert round(100 * BAND_SHARE, 1) == 15.6

# A molecule of CO2 on a line: O at -1.2, C at 0, O at 1.2, in the units of the drawing
XS = (-1.2, 0.0, 1.2)
RAD = (0.27, 0.22, 0.27)
SC = 0.3   # an arrow is 0.3 units long for a shift of 1


def molecule(c, at=(0.0, 0.0), shift=(0.0, 0.0, 0.0), across=False, ys=(0.0, 0.0, 0.0), sc=SC, fill="muted",
             k=0.85, letters=True, color="accent", lift=0.45, edge="ink"):
    """The three atoms at XS shifted by `at`, at the heights ys, joined by bonds. An arrow of sc times shift[i]
    marks the step of atom i: along the line (drawn `lift` above it) or across it. Gives back the centres."""
    at = np.asarray(at, dtype=float)
    pts = [at + (x, y) for x, y in zip(XS, ys)]
    for i in (0, 1):
        d = pts[i + 1] - pts[i]
        u = d / np.linalg.norm(d)
        c.path([pts[i] + u * RAD[i], pts[i + 1] - u * RAD[i + 1]], color=edge, width=style.VECTOR)
    for i, p in enumerate(pts):
        name = (r"\mathrm{C}" if i == 1 else r"\mathrm{O}") if letters else None
        ph.ball(c, tuple(p), r=RAD[i], label=name, color=edge, fill=fill, k=k)
        d = sc * shift[i]
        if abs(d) > 1e-9:
            if across:
                q = p + (0.0, math.copysign(RAD[i], d))
                c.arrow(tuple(q), tuple(q + (0.0, d)), color=color, width=style.CURVE)
            else:
                q = p + (-d / 2, lift)
                c.arrow(tuple(q), tuple(q + (d, 0.0)), color=color, width=style.CURVE)
    return pts


def out_of_page(c, p, toward=True, r=0.09, color="accent"):
    """The sign of a step out of the page: a circle with a dot (toward the reader) or a cross (away)."""
    p = np.asarray(p, dtype=float)
    c.circle(tuple(p), r, color=color, width=style.CTRL, fill="white")
    if toward:
        c.point(tuple(p), color=color, r=1.1)
    else:
        e = r / math.sqrt(2)
        c.segment(tuple(p + (-e, -e)), tuple(p + (e, e)), color=color, width=style.CTRL)
        c.segment(tuple(p + (-e, e)), tuple(p + (e, -e)), color=color, width=style.CTRL)
