"""A1, Chapter 9, fig:die-wd-mass-radius. Radius against mass for the white dwarfs of data/A1/white-dwarf-masses:
Sirius B, Procyon B and 40 Eridani B from visual binaries (bond2017, bond2015, bond2017b), and 26 white dwarfs in
eclipsing binaries (parsons2017), with their error bars.

The full curve is the theory of Chandrasekhar for a cold star of carbon and oxygen (chandrasekhar1935), two nucleons
for each electron, with the exact pressure of the electrons at all speeds. In his variables the structure is
    (1/eta^2) d/deta (eta^2 dphi/deta) = -(phi^2 - 1/y0^2)^(3/2),   phi(0) = 1, phi'(0) = 0,
with y0^2 = 1 + x0^2 and x0 the Fermi momentum at the centre over m_e c. The surface is where phi = 1/y0, at eta_1;
there R = alpha eta_1 and M = 4 pi (2A/(pi G))^(3/2) (-eta^2 phi')_1 / B^2, with
A = pi m_e^4 c^5 / (3 h^3), B = 8 pi m_e^3 c^3 mu_e m_u / (3 h^3) and alpha = (2A/(pi G))^(1/2) / (B y0).
The program solves it with steps of Runge and Kutta for x0 from 0.2 to 20, and checks that it gives 0.6 solar masses
at a radius near 8700 km and that the mass at x0 = 20 is above 1.4 solar masses, close to the limit.

The dashed curve is the estimate eq:die-wd-radius, R = hbar^2 / (G m_e (2 m_p)^(5/3)) M^(-1/3), times 3.8: the
factor that makes it meet the full curve at 0.6 solar masses. The program checks that factor.
"""

import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import C, DATA, G, HBAR, M_E, M_P, M_SUN, M_U, R_SUN, rows

H = 2 * math.pi * HBAR
MU_E = 2.0
A = math.pi * M_E ** 4 * C ** 5 / (3 * H ** 3)
B = 8 * math.pi * M_E ** 3 * C ** 3 * MU_E * M_U / (3 * H ** 3)
K = math.sqrt(2 * A / (math.pi * G))


def model(x0: float, d: float = 2e-3):
    """Mass (solar masses) and radius (km) of the cold white dwarf with the central Fermi momentum x0 m_e c."""
    y0 = math.sqrt(1 + x0 * x0)
    lo = 1 / (y0 * y0)

    def f(eta, s):
        phi, dphi = s
        q = max(phi * phi - lo, 0.0) ** 1.5
        return np.array([dphi, -q - 2 * dphi / eta])

    eta = 1e-6
    s = np.array([1.0, 0.0])
    while True:
        k1 = f(eta, s)
        k2 = f(eta + d / 2, s + d / 2 * k1)
        k3 = f(eta + d / 2, s + d / 2 * k2)
        k4 = f(eta + d, s + d * k3)
        t = s + d / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if t[0] <= 1 / y0:
            w = (s[0] - 1 / y0) / (s[0] - t[0])
            e1, dp = eta + w * d, s[1] + w * (t[1] - s[1])
            break
        s, eta = t, eta + d
    m = 4 * math.pi * K ** 3 * (-e1 * e1 * dp) / B ** 2 / M_SUN
    r = K / (B * y0) * e1 / 1e3
    return m, r


X0 = np.geomspace(0.2, 20, 36)
THEORY = np.array([model(x) for x in X0])
R06 = float(np.interp(0.6, THEORY[:, 0], THEORY[:, 1]))
EST = HBAR ** 2 / (G * M_E * (2 * M_P) ** (5 / 3)) / 1e3          # km kg^(1/3)
FACTOR = R06 / (EST / (0.6 * M_SUN) ** (1 / 3))
assert 8500 < R06 < 8900, R06
assert round(FACTOR, 1) == 3.8, FACTOR
assert THEORY[-1, 0] > 1.4 and THEORY[-1, 1] < 2000

WD = rows(os.path.join(DATA, "white-dwarf-masses", "extract", "white-dwarfs.csv"))
KM = R_SUN / 1e3
VIS = [w for w in WD if w["source_key"] != "parsons2017"]
ECL = [w for w in WD if w["source_key"] == "parsons2017"]
assert sorted(w["name"] for w in VIS) == ["40 Eridani B", "Procyon B", "Sirius B"]
assert len(ECL) == 26

ALT = ("A plot of the radius of white dwarfs in thousands of kilometres against their mass in solar masses, from 0.2 "
       "to 1.5. A curve of theory falls from about 13 000 km at 0.3 solar masses through about 8700 km at 0.6 to "
       "about 4000 km at 1.2, then drops steeply towards zero near 1.44, where a dashed vertical line marks the "
       "Chandrasekhar limit. A dashed curve, the rough estimate times 3.8, falls more slowly. Hollow grey points with "
       "error bars, for white dwarfs in eclipsing binaries, scatter from 0.3 to 0.84 solar masses, most a little "
       "above the curve. Three dark points are labelled: 40 Eridani B and Procyon B near 0.6 solar masses and 9000 "
       "km, and Sirius B at 1.02 solar masses and 5600 km, all close to the curve.")


@figure("a1-09-wd-mass-radius", size=(FULL, 3.0), aspect="auto", alt=ALT)
def wd_mass_radius(c):
    f = ph.Frame(c, (0.2, 1.5), (0, 20), box=(0, 0, 8.6, 4.2))
    f.axes("M", "R", r"M_\odot", r"10^3\ \mathrm{km}", xticks=[0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4],
           yticks=[0, 5, 10, 15, 20], grid=False)
    keep = THEORY[:, 0] > 0.2
    ms0 = np.concatenate([[0.2], THEORY[keep, 0]])
    rs0 = np.concatenate([[np.interp(0.2, THEORY[:, 0], THEORY[:, 1])], THEORY[keep, 1]])
    f.curve((ms0, rs0 / 1e3), color="accent", width=style.CURVE)
    ms = np.linspace(0.25, 1.45, 100)
    f.curve((ms, FACTOR * EST / (ms * M_SUN) ** (1 / 3) / 1e3), color="ink", width=style.CTRL, dash="dashed")
    c.path([f(1.44, 0), f(1.44, 17)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(1.44, 17), "Chandrasekhar limit", pos="above left", gap=2)
    f.errorbars([w["mass"] for w in ECL], [w["radius_rsun"] * KM / 1e3 for w in ECL],
                yerr=[w["radius_err"] * KM / 1e3 for w in ECL], xerr=[w["mass_err"] for w in ECL],
                color="muted", hollow=True, r=1.5, cap=2.0)
    f.errorbars([w["mass"] for w in VIS], [w["radius_rsun"] * KM / 1e3 for w in VIS],
                yerr=[w["radius_err"] * KM / 1e3 for w in VIS], xerr=[w["mass_err"] for w in VIS], color="ink")
    at = {w["name"]: f(w["mass"], w["radius_rsun"] * KM / 1e3) for w in VIS}
    c.text(at["Sirius B"], "Sirius B", pos="above right", gap=3)
    c.path([at["Procyon B"], f(0.68, 6.0)], color="ink", width=style.CTRL)
    c.text(f(0.68, 6.0), "Procyon B", pos="below", gap=1)
    c.path([at["40 Eridani B"], f(0.46, 6.8)], color="ink", width=style.CTRL)
    c.text(f(0.46, 6.8), "40 Eridani B", pos="below", gap=1)
    c.text(f(1.08, 4.6), "full theory", pos="below left", gap=2, color="accent")
    c.text(f(1.1, 7.4), r"estimate times 3.8", pos="above", gap=2)
