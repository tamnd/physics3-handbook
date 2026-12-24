"""Q1, Chapter 8, fig:bhr-lab-results. The four wavelengths of the simulated sample record of lab:bhr-sun-and-flame,
less their references, with one standard deviation. The calibration is the cubic of fig:bhr-lab-calibration (the
mercury lines of _q1_01 and four neon lines of data/Q1/nist-flame-lines at simulated pixels). The readings are the
simulated pixels of tbl:bhr-lab-record with reading errors of 2 px for the dips and 1.5 px for the flame; the
uncertainty adds J C J^T from the full covariance of the fit and the reading error times the slope in quadrature. The
references are H-beta and H-alpha in air from the NIST ASD (Kramida et al.), and the centres of the D pair: 2 to 1 for
the thin flame, and weighted by the equivalent widths of D2 and D1 in the Kitt Peak atlas, 105.8 pm and 77.0 pm, for
the Sun. The program checks the differences and the uncertainties that tbl:bhr-lab-results and the alt text name.
"""

import math

import numpy as np
from _q1_01 import HG_LAB, HG_READ, LAB_XC, rows

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A plot with four rows, labelled H beta Sun, D Sun, H alpha Sun and D flame. Each row has a dot with a "
       "horizontal error bar for the measured minus the reference wavelength, on an axis from minus 1 to plus 1 nm. "
       "The dots lie at minus 0.05, plus 0.23, minus 0.20 and plus 0.13 nm, with bars of 0.47, 0.34, 0.28 and 0.27 nm"
       " on each side. A vertical dashed line marks zero, and every bar crosses it.")

NE_NAMED = ("585.24878", "640.2248", "650.65277", "659.89528")
NE_ALL = {r["obs_wl_air_nm"]: float(r["obs_wl_air_nm"]) for r in rows("nist-flame-lines", "ne-lines")}
XS = np.array(HG_READ + (2116, 2508, 2592, 2677), dtype=float)
YS = np.array(HG_LAB + tuple(NE_ALL[k] for k in NE_NAMED))
A = np.vstack([(XS - LAB_XC) ** k for k in range(4)]).T
B = np.linalg.lstsq(A, YS, rcond=None)[0]
RES = YS - A @ B
COV = float(RES @ RES) / (len(XS) - 4) * np.linalg.inv(A.T @ A)
NA = {r["obs_wl_air_nm"]: float(r["obs_wl_air_nm"]) for r in rows("nist-flame-lines", "flame-lines")}
D2, D1 = NA["588.995095"], NA["589.592424"]
D_FLAME = (2 * D2 + D1) / 3
D_SUN = (105.8 * D2 + 77.0 * D1) / (105.8 + 77.0)
assert f"{D_FLAME:.3f}" == "589.194" and f"{D_SUN:.3f}" == "589.247"
# label, pixel (simulated), reading error (px), reference (nm)
ROWS = [(r"H$\beta$", "Sun", 1544, 2.0, 486.135), ("D", "Sun", 2142, 2.0, D_SUN),
        (r"H$\alpha$", "Sun", 2642, 2.0, 656.279), ("D", "flame", 2141, 1.5, D_FLAME)]


def jac(x: float) -> np.ndarray:
    return np.array([(x - LAB_XC) ** k for k in range(4)])


def result(x: float, sx: float) -> tuple[float, float]:
    lam = float(jac(x) @ B)
    slope = float(sum(k * B[k] * (x - LAB_XC) ** (k - 1) for k in range(1, 4)))
    return lam, math.sqrt(float(jac(x) @ COV @ jac(x)) + (slope * sx) ** 2)


OUT = [(name, where, *result(x, sx), ref) for name, where, x, sx, ref in ROWS]
assert [f"{lam:.3f}" for _, _, lam, _, _ in OUT] == ["486.085", "589.476", "656.079", "589.322"]
assert [f"{lam - ref:+.2f}" for _, _, lam, _, ref in OUT] == ["-0.05", "+0.23", "-0.20", "+0.13"]
assert [f"{s:.2f}" for _, _, _, s, _ in OUT] == ["0.47", "0.34", "0.28", "0.27"]
assert all(abs(lam - ref) < s for _, _, lam, s, ref in OUT)


@figure("q1-08-lab-results", size=(WIDE, 1.9), alt=ALT)
def lab_results(c):
    g = ph.Frame(c, (-1, 1), (0.5, 4.5), box=(0, 0, 6.0, 2.6))
    c.path([g(-1, 0.5), g(1, 0.5) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for v in (-1, -0.5, 0, 0.5, 1):
        c.tick(g(v, 0.5), (0, 1))
        c.label(g(v, 0.5), f"{v:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(1, 0.5) + (0.3, 0), r"\lambda - \lambda_\mathrm{ref}\ (\mathrm{nm})", pos="right", gap=3)
    c.segment(g(0, 0.5), g(0, 4.5), color="muted", width=style.CTRL, dash="dashed")
    for i, (name, where, lam, s, ref) in enumerate(OUT):
        y = 4 - i
        d = lam - ref
        c.segment(g(d - s, y), g(d + s, y), color="accent", width=style.CURVE)
        for e in (d - s, d + s):
            c.segment(g(e, y) + (0, -0.08), g(e, y) + (0, 0.08), color="accent", width=style.CURVE)
        g.point(d, y, color="ink", r=2.0)
        c.text(g(-1, y) + (-0.15, 0), f"{name}, {where}", pos="left", size="footnotesize")
