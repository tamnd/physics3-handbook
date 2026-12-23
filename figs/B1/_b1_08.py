"""B1, Chapter 8: the numbers and the shapes that the figures of the chapter share.

Water: liquid water on the saturation curve from 0.01 °C to 100.35 °C in data/B1/water-properties (NIST WebBook;
IAPWS-95 for the density, IAPWS R1-76(2014) for the surface tension), read from extract/water-surface.csv and
interpolated linearly between two rows. At 20 °C this gives gamma = 0.0727 N/m and rho = 998.2 kg/m^3, the values of
the text. With these two rounded values and g = 9.81 m/s^2 the capillary length is
l_c = sqrt(gamma / (rho g)) = 2.72 mm (eq:srf-capillary-length).

Jurin's law (eq:srf-jurin): h = 2 gamma cos(theta_c) / (rho g r) = 2 l_c^2 cos(theta_c) / r.

A drop resting on a flat solid (a sessile drop) has the shape of the Young-Laplace equation with gravity. With z the
depth under the apex, s the length along the profile from the apex, phi the angle of the tangent and b the radius
of curvature at the apex, dx/ds = cos(phi), dz/ds = sin(phi), dphi/ds = 2/b + z/l_c^2 - sin(phi)/x. The profile is
followed until phi reaches the contact angle; sessile() gives it, and drop_of_width() finds the b that gives a drop
of a given largest half-width. A wide puddle is flat in the middle, where its surface rises from the flat top as
exp(x / l_c), so its half-width grows only as l_c ln b, and its thickness tends to 2 l_c sin(theta_c / 2) from above.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "B1", "water-properties", "extract", "water-surface.csv")

G = 9.81                         # m/s^2, the value of the text


def table() -> list[dict]:
    with open(DATA, newline="", encoding="utf-8") as fh:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(ln for ln in fh if not ln.startswith("#"))]


SURF = table()
T_C = [r["T_C"] for r in SURF]
assert len(SURF) == 162


def at(t_c: float, key: str) -> float:
    """The column `key` at t_c in °C, linear between two rows, and linear past the first row down to 0 °C."""
    if t_c < T_C[0]:
        i = 0
    else:
        i = next(k for k in range(len(SURF) - 1) if T_C[k] <= t_c <= T_C[k + 1])
    f = (t_c - T_C[i]) / (T_C[i + 1] - T_C[i])
    return SURF[i][key] + f * (SURF[i + 1][key] - SURF[i][key])


def gamma(t_c: float) -> float:
    return at(t_c, "gamma_N_m")


def rho(t_c: float) -> float:
    return at(t_c, "rho_l_kg_m3")


GAMMA, RHO = gamma(20.0), rho(20.0)
assert round(GAMMA, 4) == 0.0727 and round(RHO, 1) == 998.2
assert [round(gamma(t), 4) for t in (0.0, 20.0, 100.0)] == [0.0756, 0.0727, 0.0589]
SLOPE = (gamma(100.0) - gamma(0.0)) / 100.0
assert round(SLOPE * 1e4, 2) == -1.67

# The values of the text, rounded as it prints them, for the formulas of the figures.
LC2 = 2 * 0.0727 / (998.2 * G)           # m^2, 2 l_c^2 = 2 gamma / (rho g)
LC = math.sqrt(LC2 / 2)                  # m, the capillary length
assert round(LC2 * 1e5, 4) == 1.4848 and round(LC * 1000, 2) == 2.72


def jurin(r: float, cos_theta: float = 1.0) -> float:
    """The height in m of the rise of water at 20 °C in a tube of inner radius r in m (eq:srf-jurin)."""
    return LC2 * cos_theta / r


assert round(jurin(5.0e-4) * 100, 2) == 2.97 and round(jurin(25e-6), 2) == 0.59


def sessile(b: float, theta_deg: float, lc: float = 1.0, ds: float | None = None) -> list[tuple[float, float]]:
    """The right half of the profile of a sessile drop, from the apex to the contact line, as points (x, z) with z
    the height above the solid. b is the radius of curvature at the apex and lc the capillary length, in one unit."""
    th = math.radians(theta_deg)
    ds = ds or min(b, lc) / 400
    x, z, phi = 0.0, 0.0, 0.0
    pts = [(0.0, 0.0)]

    def rhs(x, z, phi):
        k = 2 / b + z / lc ** 2 - (math.sin(phi) / x if x > 1e-12 else 1 / b)
        return math.cos(phi), math.sin(phi), k

    while phi < th:
        k1 = rhs(x, z, phi)
        k2 = rhs(x + ds / 2 * k1[0], z + ds / 2 * k1[1], phi + ds / 2 * k1[2])
        k3 = rhs(x + ds / 2 * k2[0], z + ds / 2 * k2[1], phi + ds / 2 * k2[2])
        k4 = rhs(x + ds * k3[0], z + ds * k3[1], phi + ds * k3[2])
        nx = x + ds / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        nz = z + ds / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        nphi = phi + ds / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        if nphi >= th:
            f = (th - phi) / (nphi - phi)
            x, z, phi = x + f * (nx - x), z + f * (nz - z), th
        else:
            x, z, phi = nx, nz, nphi
        pts.append((x, z))
        if len(pts) > 200000:
            raise ValueError("the profile does not close")
    zmax = pts[-1][1]
    return [(px, zmax - pz) for px, pz in pts]


def outline(half: list[tuple[float, float]], x0: float = 0.0) -> list[tuple[float, float]]:
    """The whole outline of a drop centred at x0, from the left contact point over the apex to the right one."""
    left = [(x0 - x, z) for x, z in reversed(half)]
    return left + [(x0 + x, z) for x, z in half[1:]]


def width_of(half) -> float:
    return max(x for x, _ in half)


def drop_of_width(w: float, theta_deg: float, lc: float = 1.0) -> list[tuple[float, float]]:
    """The half profile of the sessile drop whose largest half-width is w (same unit as lc), found by bisection in
    the log of the apex radius b."""
    lo, hi = math.log(w * 0.2), math.log(lc) + 1.5 * w / lc + 10   # the width of a puddle grows as l_c ln b
    for _ in range(50):
        mid = (lo + hi) / 2
        if width_of(sessile(math.exp(mid), theta_deg, lc, ds=min(math.exp(mid), lc) / 150)) < w:
            lo = mid
        else:
            hi = mid
    b = math.exp((lo + hi) / 2)
    return sessile(b, theta_deg, lc)


def puddle_thickness(theta_deg: float, lc: float = 1.0) -> float:
    """The thickness of a wide puddle, e = 2 l_c sin(theta_c / 2) (eq:srf-puddle)."""
    return 2 * lc * math.sin(math.radians(theta_deg) / 2)


assert round(puddle_thickness(107, 2.72), 2) == 4.37
