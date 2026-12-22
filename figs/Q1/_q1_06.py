"""Q1, Chapter 6: the shared numbers and helpers of the figures of the nucleus.

The constants are the CODATA 2022 values of constants.yaml. Gold has the density 19.32 g/cm^3 and the molar mass
196.97 g/mol, as in sec:rth-thomson-atom.
"""

from __future__ import annotations

import math

E = 1.602176634e-19             # C, exact
EPS0 = 8.8541878188e-12         # F/m
N_A = 6.02214076e23             # 1/mol, exact
COUL = E / (4 * math.pi * EPS0) * 1e15 / 1e6    # MeV fm, e^2/(4 pi eps0) with one e in eV
M_RATIO = 7294.29954171         # the mass of the alpha particle over the mass of the electron

RHO_AU, M_AU, Z_AU = 19.32, 196.97, 79
N_AU = RHO_AU * 1e3 * N_A / (M_AU * 1e-3)               # 1/m^3, atoms per unit volume
R_AU = (3 / (4 * math.pi * N_AU)) ** (1 / 3) * 1e15      # fm, the radius of Thomson's atom of gold
FOIL = 0.4e-6                                            # m, Rutherford's foil of 1911
N_CROSS = 3 * FOIL * 1e15 / (4 * R_AU)                   # atoms crossed, eq:rth-atoms-crossed


def theta_max(k: float, z: int = Z_AU, r: float = R_AU) -> float:
    """The largest angle (rad) of eq:rth-thomson-max for an alpha particle of k MeV."""
    return z * COUL / (k * r)


def closest(k: float, z: int = Z_AU, zp: int = 2) -> float:
    """The distance of closest approach d (fm) of eq:rth-closest."""
    return zp * z * COUL / k


def orbit(b: float, d: float = 1.0, rmax: float = 9.0, n: int = 400) -> list:
    """The path of a particle pushed away by a fixed charge at the origin, eq:rth-orbit: it comes in from the left
    along the line y = b > 0 and leaves turned through theta = 2 atan(d/(2b)) of eq:rth-impact. The periapsis lies in
    the direction 90 degrees + theta/2 from the charge; the points run from the incoming end to the outgoing end and
    stop at the distance rmax."""
    p, e = 2 * b * b / d, math.sqrt(1 + (2 * b / d) ** 2)
    th = 2 * math.atan(d / (2 * b))
    al = math.pi / 2 + th / 2
    pinf = math.acos(1 / e)
    cut = math.acos(min(1.0, (p / rmax + 1) / e))
    pts = []
    for i in range(n + 1):
        s = cut - 2 * cut * i / n           # from +cut (incoming) to -cut (outgoing)
        r = p / (e * math.cos(s) - 1)
        pts.append((r * math.cos(al + s), r * math.sin(al + s)))
    assert cut < pinf
    return pts


def exit_angle(pts) -> float:
    """The angle of turn (degrees) of a path from orbit(), from its last two points."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return math.degrees(math.atan2(y2 - y1, x2 - x1))
