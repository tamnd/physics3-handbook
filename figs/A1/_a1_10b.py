"""A1, Chapter 10: the shared code of the figures of sections 05 to 08 (part B), dark matter and the misconceptions.

It sits beside _a1_10.py, so that the figures of part A keep the hash of their helpers.
"""

import math
import os

import numpy as np

from _a1_10 import DATA, R0, V0, rows  # noqa: F401


# A1 chapter 10, sections 05 to 08 (part B) ----------------------------------------------------------------------
# The dark matter of fig:mwy-mass-curve, fig:mwy-sparc, fig:mwy-ngc3198, fig:mwy-halo-density, fig:mwy-wheel,
# fig:mwy-mass-share, fig:mwy-exr-halo, fig:mwy-exr-ddo154 and the moving figure mwy-halo.
#
# G_KPC is the constant of gravity in kpc (km/s)^2 per solar mass, so that the mass inside the radius R of a circular
# orbit of speed v is v^2 R / G_KPC (eq:mwy-mass-inside). The Milky Way holds about 5e10 solar masses of stars and has
# a virial mass of about 1.3e12 (blandhawthorn2016); Sgr A* has about 4.3e6. The rotation curves of other galaxies come
# from SPARC (lelli2016): V_disk and V_bul there are for a mass-to-light ratio of 1 at 3.6 micrometres and scale as
# sqrt(Y); with the Y = 0.5 of the disk and 0.7 of the bulge of Lelli et al. the speed of the gas and the stars together
# is V_bar^2 = V_gas |V_gas| + Y_DISK V_disk^2 + Y_BUL V_bul^2 (V_gas < 0 where the gas pulls outward).
G_KPC = 4.30091e-6                  # kpc (km/s)^2 / Msun
M_STARS, M_SGRA, M_VIRIAL = 5e10, 4.3e6, 1.3e12   # Msun
Y_DISK, Y_BUL = 0.5, 0.7
RC_DIR = os.path.join(DATA, "rotation-curve", "extract")
SPARC_DIR = os.path.join(DATA, "rotation-galaxies", "extract")
SPARC_NAMES = ("NGC 3198", "NGC 2403", "NGC 6503", "NGC 2841", "NGC 7331", "UGC 2885", "DDO 154")


def mass_inside(v, r):
    """The mass in Msun inside the radius r (kpc) of a circular orbit of speed v (km/s): v^2 r / G."""
    return np.asarray(v, float) ** 2 * np.asarray(r, float) / G_KPC


def eilers() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """The 38 circular speeds of Eilers et al. 2019 (eilers2019): R (kpc), v_c, sigma below and above (km/s)."""
    e = rows(os.path.join(RC_DIR, "eilers2019-vc.csv"))
    return tuple(np.array([r[k] for r in e]) for k in ("R_kpc", "vc_kms", "sigma_minus_kms", "sigma_plus_kms"))


def tangent_points() -> tuple[np.ndarray, np.ndarray]:
    """The 21 cm terminal velocities of mccluregriffiths2016 in bins of 1 degree of longitude, turned into circular
    speeds by the tangent point method, R = R0 sin l and v_c = v_t + V0 sin l, as in a1-10-rotation-curve.py."""
    h = rows(os.path.join(RC_DIR, "hi-terminal-velocities.csv"))
    hl, hv = np.array([r["l_deg"] for r in h]), np.array([r["vt_kms"] for r in h])
    b = np.floor(hl).astype(int)
    keys = sorted(set(b))
    bl = np.array([hl[b == k].mean() for k in keys])
    bv = np.array([hv[b == k].mean() for k in keys])
    return R0 * np.sin(np.radians(bl)), bv + V0 * np.sin(np.radians(bl))


def sparc(name: str) -> dict[str, np.ndarray]:
    """The SPARC rotation curve of one galaxy: R, V_obs, err_V, V_gas, V_disk, V_bul as in the file, and V_bar for
    Y_DISK and Y_BUL (V_bar^2 may be negative only where the gas pulls outward; then V_bar is -sqrt(-V_bar^2))."""
    g = [r for r in rows(os.path.join(SPARC_DIR, "rotation-curves.csv")) if r["galaxy"] == name]
    out = {k: np.array([r[k] for r in g]) for k in ("R_kpc", "V_obs", "err_V", "V_gas", "V_disk", "V_bul")}
    b2 = out["V_gas"] * np.abs(out["V_gas"]) + Y_DISK * out["V_disk"] ** 2 + Y_BUL * out["V_bul"] ** 2
    out["V_bar2"] = b2
    out["V_bar"] = np.sign(b2) * np.sqrt(np.abs(b2))
    return out


_T = np.linspace(0.0, 12.0, 24001)
_TH = np.linspace(0.0, math.pi, 4001)


def bessel_i(n: int, y: float) -> float:
    """The modified Bessel function I_n(y) = (1/pi) int_0^pi exp(y cos t) cos(n t) dt."""
    return float(np.trapezoid(np.exp(y * np.cos(_TH)) * np.cos(n * _TH), _TH) / math.pi)


def bessel_k(n: int, y: float) -> float:
    """The modified Bessel function K_n(y) = int_0^inf exp(-y cosh t) cosh(n t) dt, for y > 0."""
    return float(np.trapezoid(np.exp(-y * np.cosh(_T)) * np.cosh(n * _T), _T))


def freeman(r: float, mass: float, rd: float) -> float:
    """The circular speed (km/s) at r (kpc) in the plane of a thin exponential disk alone (Freeman 1970) of mass `mass`
    (Msun) and scale length rd (kpc): v^2 = 4 pi G Sigma0 rd y^2 [I0 K0 - I1 K1](y), y = r / (2 rd), with
    Sigma0 = mass / (2 pi rd^2), so 4 pi G Sigma0 rd = 2 G mass / rd."""
    y = r / (2 * rd)
    if y <= 0:
        return 0.0
    k = bessel_i(0, y) * bessel_k(0, y) - bessel_i(1, y) * bessel_k(1, y)
    return math.sqrt(2 * G_KPC * mass / rd * y * y * k)
