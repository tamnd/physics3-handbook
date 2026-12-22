"""Q1, Chapter 2: the shared numbers of the figures of Energy and momentum of light and fast particles.

The constants are the CODATA 2022 values of constants.yaml. The runs of Bertozzi (1964) come from the extract of
the data set data/Q1/bertozzi1964.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")

C = 299792458.0                 # m/s, exact
E = 1.602176634e-19             # C, exact
MEC2 = 0.51099895069            # MeV, the rest energy of the electron
MPC2 = 938.27208943             # MeV, the rest energy of the proton
MNC2 = 939.56542194             # MeV, the rest energy of the neutron
L_PATH = 8.4                    # m, the flight path of Bertozzi


def runs() -> list[dict]:
    """The five runs of Bertozzi: K (MeV), the time of flight t (s), the speed v (m/s) and v/c."""
    with open(os.path.join(DATA, "bertozzi1964", "extract", "runs.csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    out = []
    for r in csv.DictReader(lines):
        out.append({"K": float(r["K_MeV"]), "t": float(r["t_1e-8_s"]) * 1e-8,
                    "v": float(r["v_1e8_m_s"]) * 1e8, "beta": float(r["beta"])})
    return out


def gamma(beta: float) -> float:
    """The Lorentz factor 1/sqrt(1 - beta^2)."""
    return 1 / math.sqrt(1 - beta * beta)


def beta_rel(k_over_mc2: float) -> float:
    """v/c of a body with the kinetic energy K = x m c^2 by relativity, sqrt(1 - 1/(1 + x)^2)."""
    return math.sqrt(1 - 1 / (1 + k_over_mc2) ** 2)


def beta_newton(k_over_mc2: float) -> float:
    """v/c of a body with the kinetic energy K = x m c^2 by Newton, sqrt(2 x)."""
    return math.sqrt(2 * k_over_mc2)
