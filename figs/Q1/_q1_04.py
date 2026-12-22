"""Q1, Chapter 4: the shared numbers of the figures of The photoelectric effect.

The constants are the CODATA 2022 values of constants.yaml. The work functions are the preferred values of
Michaelson (1977), J. Appl. Phys. 48, 4729. The wavelengths of the lines of mercury are in air, in nanometres.
"""

from __future__ import annotations

import math

H = 6.62607015e-34              # J s, exact
C = 299792458.0                 # m/s, exact
E = 1.602176634e-19             # C, exact
HC = H * C / E * 1e9            # eV nm, the photon energy times the wavelength
H_E = H / E                     # V s, the slope of the line of Einstein

WF = {"Cs": 2.14, "K": 2.30, "Na": 2.75, "Ca": 2.87, "Mg": 3.66, "Ag": 4.26, "Al": 4.28, "Zn": 4.33,
      "W": 4.55, "Cu": 4.65, "Au": 5.1, "Ni": 5.15, "Pt": 5.65}
HG = (365.02, 404.66, 435.83, 546.07)
VISIBLE = (HC / 760, HC / 380)  # eV, the photon energies of visible light

assert f"{HC:.2f}" == "1239.84" and f"{H_E:.7e}" == "4.1356677e-15"
assert [f"{v:.2f}" for v in VISIBLE] == ["1.63", "3.26"]


def photon(lam: float) -> float:
    """The energy (eV) of a photon of the wavelength lam (nm)."""
    return HC / lam


def stopping(lam: float, phi: float) -> float:
    """The stopping potential (V) for light of the wavelength lam (nm) on a metal of work function phi (eV)."""
    return max(0.0, photon(lam) - phi)


def threshold(phi: float) -> float:
    """The threshold frequency (Hz) of a metal of work function phi (eV)."""
    return phi / H_E


def retarding(v: float, v0: float) -> float:
    """The current over the saturation current at the anode voltage v, in the model of der:pho-retarding: planar
    electrodes, energies spread evenly from 0 to e v0, directions of Lambert's law."""
    if v >= 0:
        return 1.0
    x = -v / v0
    return 0.0 if x >= 1 else 1 - x + x * math.log(x)


assert [f"{stopping(lam, WF['K']):.3f}" for lam in HG] == ["1.097", "0.764", "0.545", "0.000"]
assert f"{HC / WF['K']:.0f}" == "539"
assert retarding(-1e-9, 1.0) > 0.999 and retarding(-1.0, 1.0) == 0.0
assert f"{retarding(-0.5, 1.0):.3f}" == "0.153"
