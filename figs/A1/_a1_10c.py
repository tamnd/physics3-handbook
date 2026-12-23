"""A1, Chapter 10: the shared code of the figures of sections 06 and 07 (part B), the centre of the galaxy and the
lab on the orbit of S2.

It sits beside _a1_10.py and _a1_10b.py, so that the figures of the other sections keep the hash of their helpers.
"""

import math
import os

import numpy as np

from _a1_10 import DATA, R0, rows  # noqa: F401

# A1 chapter 10, sections 06 and 07 (part B) ---------------------------------------------------------------------
# The stars around Sgr A*, from data/A1/gravity-s2 (gillessen2017, gravity2018, gravity2020). The positions of S2 are
# offsets from Sgr A* in mas: x in right ascension (east positive), y in declination (north positive). The elements of
# Table 3 of gillessen2017 are a (arcsec), e, i, Omega, omega (degrees), the time of pericentre and P (years). The
# figures put them on the sky with the Thiele-Innes constants A, B, F, G, as Gillessen et al. do:
#   X = cos E - e,  Y = sqrt(1 - e^2) sin E,  Dec = a (A X + F Y),  RA = a (B X + G Y),
#   v_z = a sin(i) (sin(omega) dX/dt + cos(omega) dY/dt), positive away from us.
# With these the elements of S2 give the 145 positions to a median of 1 mas, and the 44 radial velocities to an rms of
# 41 km/s at the R0 = 8.32 kpc of the same fit.
#
# The sums of the chapter for S2 take the distance 8.3 kpc (gravity2020 gives 8.25, gillessen2017 8.32), so that
# 1 arcsec is 8300 au across the line of sight; a = 0.125 arcsec and P = 16.0 yr give M = (0.125 x 8300)^3 / 16.0^2 =
# 4.36e6 solar masses, and the Schwarzschild radius 2 G M / c^2 = 1.29e10 m = 0.086 au, which is 10.4
# microarcseconds at 8.3 kpc.
S2_DIR = os.path.join(DATA, "gravity-s2", "extract")
D_PC = 8300.0                   # the distance of Sgr A* in pc, for the sums of S2
D_AU = D_PC                     # au per arcsec at that distance
A_S2, P_S2, E_S2 = 0.125, 16.0, 0.884     # arcsec, yr, the rounded elements of the chapter
M_S2 = (A_S2 * D_AU) ** 3 / P_S2 ** 2      # solar masses
GM_SUN = 1.32712440018e20       # m^3/s^2
AU = 1.495978707e11             # m
PC = 3.0857e16                  # m
C_LIGHT = 2.99792458e8          # m/s
YEAR = 365.25 * 86400.0         # s, the Julian year
R_S = 2 * GM_SUN * M_S2 / C_LIGHT ** 2    # m
UAS = math.radians(1 / 3600) * 1e-6       # one microarcsecond in radians
RS_UAS = R_S / (D_PC * PC) / UAS
assert abs(M_S2 / 1e6 - 4.36) < 0.005 and abs(R_S / 1e10 - 1.29) < 0.005 and abs(R_S / AU - 0.086) < 0.0005
assert abs(RS_UAS - 10.4) < 0.05


def stars() -> dict:
    """The rows of Table 3 of gillessen2017, by the name of the star."""
    return {r["star"]: r for r in rows(os.path.join(S2_DIR, "s-stars.csv"))}


def astrometry() -> list[dict]:
    """The 145 positions of S2 (gillessen2017, Table 5)."""
    return rows(os.path.join(S2_DIR, "s2-astrometry.csv"))


def velocities() -> list[dict]:
    """The 44 radial velocities of S2 (gillessen2017, Table 5)."""
    return rows(os.path.join(S2_DIR, "s2-rv.csv"))


def elements(star: dict) -> tuple:
    """(a in mas, e, i, Omega, omega in radians, the time of pericentre, P in yr) of a row of stars()."""
    return (1000.0 * star["a_arcsec"], star["e"], math.radians(star["i_deg"]), math.radians(star["Omega_deg"]),
            math.radians(star["omega_deg"]), star["tperi_yr"], star["P_yr"])


def kepler(m, e: float) -> np.ndarray:
    """The eccentric anomaly E of the mean anomaly m (radians): the root of E - e sin E = m, by Newton's method from
    the start m + 0.85 e sign(sin m) of Danby, which converges for every e < 1."""
    m = np.asarray(m, dtype=float)
    m = np.mod(m + math.pi, 2 * math.pi) - math.pi
    E = m + 0.85 * e * np.sign(np.sin(m))
    for _ in range(50):
        E = E - (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    assert np.all(np.abs(E - e * np.sin(E) - m) < 1e-12)
    return E


def thiele_innes(i: float, Om: float, om: float) -> tuple:
    A = math.cos(om) * math.cos(Om) - math.sin(om) * math.sin(Om) * math.cos(i)
    B = math.cos(om) * math.sin(Om) + math.sin(om) * math.cos(Om) * math.cos(i)
    F = -math.sin(om) * math.cos(Om) - math.cos(om) * math.sin(Om) * math.cos(i)
    G = -math.sin(om) * math.sin(Om) + math.cos(om) * math.cos(Om) * math.cos(i)
    return A, B, F, G


def sky_E(el: tuple, E) -> np.ndarray:
    """The points (RA offset, Dec offset) in mas of the orbit of the elements el at the eccentric anomalies E."""
    a, e, i, Om, om, _, _ = el
    A, B, F, G = thiele_innes(i, Om, om)
    E = np.asarray(E, dtype=float)
    X, Y = np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)
    return np.stack([a * (B * X + G * Y), a * (A * X + F * Y)], axis=-1)


def sky(el: tuple, t) -> np.ndarray:
    """The points (RA offset, Dec offset) in mas at the times t (yr)."""
    _, e, _, _, _, tp, P = el
    return sky_E(el, kepler(2 * math.pi * (np.asarray(t, dtype=float) - tp) / P, e))


def ellipse(el: tuple, n: int = 721) -> np.ndarray:
    """The whole orbit on the sky, n points evenly in the eccentric anomaly."""
    return sky_E(el, np.linspace(0, 2 * math.pi, n))


def radial_velocity(el: tuple, t, dist_pc: float) -> np.ndarray:
    """The velocity along the line of sight in km/s (positive away from us) at the times t, for the distance
    dist_pc (which turns mas into au)."""
    a, e, i, _, om, tp, P = el
    E = kepler(2 * math.pi * (np.asarray(t, dtype=float) - tp) / P, e)
    Ed = 2 * math.pi / P / (1 - e * np.cos(E))                         # dE/dt, per yr
    vz = a * math.sin(i) * (math.sin(om) * -np.sin(E) + math.cos(om) * math.sqrt(1 - e * e) * np.cos(E)) * Ed
    return vz / 1000.0 * dist_pc * AU / YEAR / 1000.0                   # mas/yr to km/s


def dist_to_curve(pts, curve: np.ndarray) -> np.ndarray:
    """The distance of each point to the nearest point of a finely sampled curve."""
    return np.array([np.min(np.hypot(curve[:, 0] - x, curve[:, 1] - y)) for x, y in pts])


def sgra(c, p, s: float, color: str = "ink"):
    """The mark of Sgr A*: a small asterisk of three strokes, s across (units of the canvas), at p."""
    p = np.asarray(p, dtype=float)
    for k in range(3):
        a = math.radians(90 + 60 * k)
        d = 0.5 * s * np.array([math.cos(a), math.sin(a)])
        c.segment(p - d, p + d, color=color, width=0.9)


def sky_box(c, box, xr, yr, xticks, yticks, unit: str = r"\mathrm{mas}"):
    """The frame of a map of the sky: the drawing box (x0, y0, x1, y1) shows the RA offsets xr = (left, right),
    larger on the left (east), and the Dec offsets yr = (bottom, top), with ticks inside and the numbers outside, the
    left and the bottom ones labelled. Gives back the map from (RA, Dec) to the drawing."""
    x0, y0, x1, y1 = box
    kx, ky = (x1 - x0) / (xr[1] - xr[0]), (y1 - y0) / (yr[1] - yr[0])

    def T(ra, dec):
        return np.stack([x0 + (np.asarray(ra, float) - xr[0]) * kx, y0 + (np.asarray(dec, float) - yr[0]) * ky],
                        axis=-1)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.5, closed=True)
    for t in xticks:
        p = T(t, yr[0])
        c.tick(p, (0, 1))
        c.tick(T(t, yr[1]), (0, 1))
        c.label(p, fmt(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    for t in yticks:
        p = T(xr[0], t)
        c.tick(p, (1, 0))
        c.tick(T(xr[1], t), (1, 0))
        c.label(p, fmt(t), pos="left", size="footnotesize", gap=2.6, tick=True)
    return T


def fmt(v: float) -> str:
    """A tick number, with the minus sign of math."""
    s = f"{v:g}"
    return s
