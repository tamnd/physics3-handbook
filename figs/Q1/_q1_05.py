"""Q1, Chapter 5: the shared numbers of the figures of X-rays and the Compton effect.

The constants are the CODATA 2022 values of constants.yaml. The energies of the X-ray lines come from the extract of
data/Q1/nist-xray (Deslattes and others 2003), and the wavelengths of Moseley from data/Q1/moseley1914.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")

H = 6.62607015e-34              # J s, exact
C = 299792458.0                 # m/s, exact
E = 1.602176634e-19             # C, exact
N_A = 6.02214076e23             # 1/mol, exact
M_E = 9.1093837139e-31          # kg, the mass of the electron
COMPTON = H / (M_E * C) * 1e12  # pm, the Compton wavelength h/(m c)
HC = H * C / E * 1e9            # eV nm
R_INF = 10973731.568157         # 1/m, the Rydberg constant
NU_R = R_INF * C                # Hz, the Rydberg frequency
RY = H * NU_R / E               # eV, the Rydberg energy
MOSELEY_K = math.sqrt(0.75 * NU_R)          # Hz^(1/2), the slope of sqrt(nu) against Z for K-alpha in the Bohr model

# Rock salt: the molar mass (g/mol) and the density (g/cm^3), four formula units in the cubic cell
M_NACL, RHO_NACL = 58.44, 2.165
A_NACL = (4 * M_NACL / (RHO_NACL * N_A)) ** (1 / 3) * 1e7   # nm, the side of the cubic cell
D_NACL = A_NACL / 2                                          # nm, the spacing of the (100) planes

# The chamber angles 2 theta (degrees) of the peaks A, B and C of the Braggs (1913), rock salt, cube face
BRAGG_PEAKS = {"A": 27.3, "B": 23.1, "C": 19.9}
BRAGG_ORDERS = (23.1, 47.3, 73.3)           # the peak B in the orders 1, 2 and 3


def compton(lam: float, deg: float) -> float:
    """The wavelength (pm) of a photon of wavelength lam (pm) scattered by a free electron at rest through deg."""
    return lam + COMPTON * (1 - math.cos(math.radians(deg)))


def wavy(c, p, q, color: str = "accent", amp: float = 0.06, waves: float = 4.0, width: float = 0.5):
    """A wavy arrow of light from p to q, drawn on the canvas c: a sine wave along the line, with a straight tip."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln
    m = 48
    pts = [(p[0] + dx * s / m + amp * nx * math.sin(2 * math.pi * waves * s / m),
            p[1] + dy * s / m + amp * ny * math.sin(2 * math.pi * waves * s / m)) for s in range(m + 1)]
    c.path(pts[:-5], color=color, width=width)
    c.arrow(pts[-6], q, color=color, width=width)


def xaxis(c, g, ticks, name: str, unit: str, y: float | None = None, over: float = 0.25):
    """The x axis alone of the frame g at the height y (default the bottom of its range): the arrow, the ticks with
    their numbers, and the name of the quantity with its unit, as Frame.axes draws it."""
    y = g.yr[0] if y is None else y
    end = g(g.xr[1], y) + (over, 0)
    c.path([g(g.xr[0], y), end], color="ink", width=0.5, arrow="->")
    for t in ticks:
        c.tick(g(t, y), (0, 1))
        c.label(g(t, y), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(end, rf"{name}\;(\mathrm{{{unit}}})", pos="right", gap=3)


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/Q1/<name>/extract/<file>.csv as dictionaries of strings, without the comment lines."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def _nist() -> dict:
    out = {}
    for r in rows("nist-xray", "xray-energies"):
        if r["A"] in ("", "238"):
            out[(r["element"], r["transition"])] = float(r["exp_eV"] or r["theory_eV"])
    return out


NIST = _nist()


def line(el: str, trans: str) -> float:
    """The energy (eV) of a transition of an element in the NIST extract: measured if there is a value, else theory."""
    return NIST[(el, trans)]


def k_alpha(el: str) -> float:
    """The mean energy (eV) of K-alpha 1 and K-alpha 2 with the weights 2 and 1, the line that a coarse spectrometer
    sees."""
    return (2 * line(el, "KL3") + line(el, "KL2")) / 3


def lmin(v_kv: float) -> float:
    """The shortest wavelength (pm) of a tube at the voltage v_kv (kV), the law of Duane and Hunt."""
    return HC / v_kv


def kramers(lam: float, v_kv: float) -> float:
    """The continuum of a thick target per unit wavelength at lam (pm), (1/lmin - 1/lam)/lam^2, in units that make
    the peak of a 35 kV tube about 1; zero below lmin."""
    lm = lmin(v_kv)
    return 0.0 if lam <= lm else 3.0e5 * (1 / lm - 1 / lam) / lam ** 2


def lsq(xs, ys):
    """The least-squares line y = a + b x: a, b, sigma_a, sigma_b, cov(a, b), s and the residuals."""
    n = len(xs)
    xb, yb = sum(xs) / n, sum(ys) / n
    sxx = sum((x - xb) ** 2 for x in xs)
    b = sum((x - xb) * (y - yb) for x, y in zip(xs, ys, strict=True)) / sxx
    a = yb - b * xb
    res = [y - a - b * x for x, y in zip(xs, ys, strict=True)]
    s = math.sqrt(sum(r * r for r in res) / (n - 2))
    sb = s / math.sqrt(sxx)
    sa = s * math.sqrt(1 / n + xb * xb / sxx)
    return a, b, sa, sb, -xb * sb * sb, s, res


def moseley_k() -> list[tuple[str, int, float]]:
    """Moseley's K-alpha lines: symbol, atomic number and sqrt(nu) in 1e8 Hz^(1/2)."""
    return [(r["symbol"], int(r["N"]), math.sqrt(C / (float(r["alpha_1e-8cm"]) * 1e-10)) / 1e8)
            for r in rows("moseley1914", "k-series")]


def moseley_l() -> list[tuple[str, int, float]]:
    """Moseley's L-alpha lines: symbol, atomic number and sqrt(nu) in 1e8 Hz^(1/2)."""
    return [(r["symbol"], int(r["N"]), math.sqrt(C / (float(r["alpha_1e-8cm"]) * 1e-10)) / 1e8)
            for r in rows("moseley1914", "l-series")]


def duane_hunt() -> list[tuple[float, float, float]]:
    """The six points of Duane and Hunt (1915): V0 (kV), lambda0 (pm) from their calcite spacing 3.04e-8 cm and their
    angle with the correction of 2.5 minutes of arc, and h (J s) from e V0 lambda0 / c with the exact e."""
    out = []
    for r in rows("duane-hunt1915", "duane-hunt"):
        v = float(r["V0_volts"])
        lam = 2 * 304.0 * math.sin(math.radians(float(r["theta0_deg"]) + 2.5 / 60))
        out.append((v / 1000, lam, E * v * lam * 1e-12 / C))
    return out


def nist_sqrt_nu(el: str) -> float:
    """sqrt(nu) of the mean K-alpha line of the NIST extract, in 1e8 Hz^(1/2)."""
    return math.sqrt(k_alpha(el) * E / H) / 1e8


def z0(fit) -> tuple[float, float]:
    """The crossing Z0 = -a/b of a fitted line and its standard error, with the covariance of a and b."""
    a, b, sa, sb, cov = fit[:5]
    z = -a / b
    da, db = -1 / b, a / b ** 2
    return z, math.sqrt(da * da * sa * sa + db * db * sb * sb + 2 * da * db * cov)


MK = moseley_k()
FIT_K = lsq([z for _, z, _ in MK], [q for _, _, q in MK])
DH = duane_hunt()
DH_H = sum(h for _, _, h in DH) / len(DH)
DH_SD = math.sqrt(sum((h - DH_H) ** 2 for _, _, h in DH) / (len(DH) - 1))
DH_SLOPE = sum(v * lam for v, lam, _ in DH) / len(DH)        # kV pm, the mean of V0 lambda0
FIT_NIST = lsq([z for _, z, _ in MK], [nist_sqrt_nu(s) for s, _, _ in MK])

assert f"{COMPTON:.4f}" == "2.4263"
assert f"{HC:.3f}" == "1239.842" and f"{RY:.4f}" == "13.6057"
assert f"{A_NACL:.4f}" == "0.5639" and f"{D_NACL:.4f}" == "0.2819"
assert f"{lmin(30):.2f}" == "41.33"
assert f"{DH_H * 1e34:.3f}" == "6.522" and f"{DH_SD * 1e34:.3f}" == "0.035"
assert len(MK) == 21 and f"{FIT_K[1]:.4f}" == "0.5042"
