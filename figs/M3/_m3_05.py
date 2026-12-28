"""M3, Chapter 5: the shared numbers and orbits of the figures of central forces.

Two bodies: the Sun and Jupiter (mass ratio 1047.348644, a = 5.20288700 au), and the Earth and the Moon (mass ratio
0.012300). One body: a body let go at rest at 1 au falls into the Sun. Orbits under a force -k r^n are found from the
orbit equation u'' + u = u^(-n-2) / l^2 (units with mu = k = 1), and the angle from a near point to the next far
point from its integral. A satellite on the equator at about 7000 km feels the J2 term of the Earth. The planets
pull on Mercury as rings of matter. The motions are found with a fourth-order Runge-Kutta rule, in numpy only.
Scattering: alphas of 7.7 MeV on gold, the push between two charges, bare and screened, the angles in the lab, and the
counts of Geiger and Marsden (1913) from the data set data/Q1/geiger-marsden1913. The asserts check the numbers of
the text.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MERCURY_CSV = os.path.join(ROOT, "data", "M3", "mercury-perihelion", "extract", "clemence1947.csv")

GM_SUN = 1.3271244e20             # m^3/s^2, IAU 2015 B3
AU = 149597870700.0               # m
GM_E = 3.986004e14                # m^3/s^2, IAU 2015 B3
R_E = 6.3781e6                    # m, equatorial radius, IAU 2015 B3
J2 = 1.08263e-3                   # GRS80 (moritz2000)
C = 299792458.0                   # m/s
DAY = 86400.0
CENTURY = 36525 * DAY
ARCSEC = math.pi / (180 * 3600)

# ---------------------------------------------------------------- two bodies
MOON = 0.012300                   # m_Moon / M_E (pitjeva2009)
MU_MOON = 1 / (1 + MOON)          # mu / m_Moon
JUP = 1047.348644                 # M_sun / m_Jupiter (jplplanphys2026)
A_JUP = 5.20288700 * AU
MU_JUP = JUP / (JUP + 1)          # mu / m_Jupiter
V_REL = math.sqrt(GM_SUN * (1 + 1 / JUP) / A_JUP)   # m/s, Jupiter seen from the Sun, circular orbit
V_SUN = V_REL / (JUP + 1)         # m/s, the Sun round the barycentre
D_SUN = A_JUP / (JUP + 1)         # m, the Sun's centre from the barycentre
T_JUP = 2 * math.pi * A_JUP / V_REL
assert round(MU_MOON, 4) == 0.9878 and round(MU_JUP, 5) == 0.99905
assert round(V_REL) == 13064 and round(V_SUN, 1) == 12.5 and round(D_SUN / 6.957e8, 2) == 1.07
assert round(T_JUP / (365.25 * DAY), 1) == 11.9

# ---------------------------------------------------------------- the fall into the Sun
T_FALL = math.pi / 2 * math.sqrt(AU**3 / (2 * GM_SUN))
assert round(T_FALL / DAY, 1) == 64.6


def fall_time(x):
    """The time to fall from rest at 1 au to the distance x au: t = sqrt(r0^3/2GM) (sqrt(s(1-s)) + acos sqrt(s))."""
    return math.sqrt(AU**3 / (2 * GM_SUN)) * (math.sqrt(x * (1 - x)) + math.acos(math.sqrt(x)))


assert abs(fall_time(0.0) - T_FALL) < 1e-6 * T_FALL and abs(fall_time(1.0)) < 1e-9
T_HALF = fall_time(0.5)
assert round(T_HALF / DAY, 1) == 52.8

# ---------------------------------------------------------------- power laws
def u_pot(n, r):
    """The potential energy of the force -r^n, with mu = k = 1."""
    return np.log(r) if n == -1 else r ** (n + 1) / (n + 1)


def ell2(n, r1, r2):
    """The square of l for an orbit of the force -r^n with apses r1 and r2."""
    return 2 * (u_pot(n, r2) - u_pot(n, r1)) / (1 / r1**2 - 1 / r2**2)


def psi_circle(n):
    """The angle from a near point to the next far point for a nearly circular orbit: pi / sqrt(n + 3)."""
    return math.pi / math.sqrt(n + 3)


def psi(n, r1, r2, m=4000):
    """The angle from the near point r1 to the far point r2 of an orbit of the force -r^n, by the integral of
    l dr / (r^2 sqrt(2(E - U) - l^2/r^2)), with r = (r1 + r2)/2 - (r2 - r1)/2 cos s to smooth the ends."""
    l2 = ell2(n, r1, r2)
    e = u_pot(n, r1) + l2 / (2 * r1**2)
    s = (np.arange(m) + 0.5) * math.pi / m
    r = 0.5 * (r1 + r2) - 0.5 * (r2 - r1) * np.cos(s)
    f = 2 * (e - u_pot(n, r)) - l2 / r**2
    return float(np.sum(math.sqrt(l2) / r**2 / np.sqrt(f) * 0.5 * (r2 - r1) * np.sin(s)) * math.pi / m)


assert abs(psi(-2, 1.0, 3.0) - math.pi) < 1e-6 and abs(psi(1, 1.0, 3.0) - math.pi / 2) < 1e-6
assert round(math.degrees(psi_circle(-1)), 1) == 127.3 and round(math.degrees(psi_circle(0)), 1) == 103.9
assert round(math.degrees(psi_circle(-2.5)), 1) == 254.6
# a force a little steeper or less steep than 1/r^2: the turn of the near point in each orbit
assert round(math.degrees(2 * psi_circle(-2.1) - 2 * math.pi), 1) == 19.5
assert round(math.degrees(2 * psi_circle(-1.9) - 2 * math.pi), 1) == -16.8
# the power for 120 degrees
assert abs(psi_circle(-0.75) - 2 * math.pi / 3) < 1e-12


def rk4(f, y0, x1, n):
    """Integrate y' = f(x, y) from 0 to x1 in n steps; returns the x values and the states."""
    y = np.asarray(y0, dtype=float)
    h = x1 / n
    xs = np.linspace(0.0, x1, n + 1)
    out = np.empty((n + 1, y.size))
    out[0] = y
    for i in range(n):
        x = xs[i]
        k1 = f(x, y)
        k2 = f(x + 0.5 * h, y + 0.5 * h * k1)
        k3 = f(x + 0.5 * h, y + 0.5 * h * k2)
        k4 = f(x + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out[i + 1] = y
    return xs, out


def rosette(n, r1, r2, turns, steps=720):
    """The orbit r(phi) of the force -r^n that starts at its near point r1 on the x axis and reaches out to r2,
    from the orbit equation u'' + u = u^(-n-2)/l^2, for the given number of turns."""
    l2 = ell2(n, r1, r2)
    _, ys = rk4(lambda p, y: np.array([y[1], y[0] ** (-n - 2) / l2 - y[0]]), [1 / r1, 0.0], 2 * math.pi * turns,
                int(steps * turns))
    phi = np.linspace(0.0, 2 * math.pi * turns, len(ys))
    r = 1 / ys[:, 0]
    return np.stack([r * np.cos(phi), r * np.sin(phi)], axis=1)


# ---------------------------------------------------------------- the satellite and J2
RP_SAT, RA_SAT = 6.90e6, 7.10e6   # m, the near and far points of the satellite on the equator
A_SAT = 0.5 * (RP_SAT + RA_SAT)
E_SAT = (RA_SAT - RP_SAT) / (RA_SAT + RP_SAT)
P_SAT = A_SAT * (1 - E_SAT**2)
T_SAT = 2 * math.pi * math.sqrt(A_SAT**3 / GM_E)
DW_SAT = 3 * math.pi * J2 * (R_E / P_SAT) ** 2          # rad in each orbit
assert round(math.degrees(DW_SAT), 3) == 0.486 and round(T_SAT) == 5829
assert round(DAY / T_SAT, 2) == 14.82 and round(math.degrees(DW_SAT) * DAY / T_SAT, 1) == 7.2


def satellite(days=1.0, steps=400):
    """The satellite on the equator with the J2 force: u'' + u = (GM/l^2)(1 + 3/2 J2 R^2 u^2), with t' = 1/(l u^2).
    Gives the time of each near point (days) and the direction of the near point (degrees)."""
    l = math.sqrt(GM_E * P_SAT)
    # start at the near point of the Kepler ellipse with these apses
    def f(p, y):
        u, du, _ = y
        return np.array([du, GM_E / l**2 * (1 + 1.5 * J2 * R_E**2 * u**2) - u, 1 / (l * u**2)])
    turns = days * DAY / T_SAT + 1
    n = int(steps * turns)
    phi, ys = rk4(f, [1 / RP_SAT, 0.0, 0.0], 2 * math.pi * turns, n)
    u, du, t = ys[:, 0], ys[:, 1], ys[:, 2]
    k = np.where((du[:-1] > 0) & (du[1:] <= 0))[0]       # u largest: a near point
    # the place of the top of u between the steps, by a parabola through three points
    tops = []
    for i in k:
        if i == 0:
            continue
        y0, y1, y2 = u[i - 1], u[i], u[i + 1]
        d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
        tops.append((np.interp(i + d, np.arange(len(t)), t) / DAY, math.degrees(np.interp(i + d, np.arange(len(phi)),
                                                                                           phi))))
    tops = [(0.0, 0.0)] + tops
    ts = np.array([a for a, _ in tops])
    ws = np.array([b for _, b in tops]) - 360 * np.arange(len(tops))
    return ts, ws


# ---------------------------------------------------------------- Mercury
A_MER = 0.38709927 * AU
E_MER = 0.20563593
T_MER = 2 * math.pi * math.sqrt(A_MER**3 / GM_SUN)
ORBITS = CENTURY / T_MER                               # orbits of Mercury in a century
DW_GR = 6 * math.pi * GM_SUN / (C**2 * A_MER * (1 - E_MER**2))
assert round(T_MER / DAY, 2) == 87.97 and round(ORBITS, 1) == 415.2
assert round(DW_GR, 9) == 5.02e-7 and round(DW_GR * ORBITS / ARCSEC, 1) == 43.0

# the planets as rings: name, M_sun / m (jplplanphys2026), a (au), e (standish1992)
PLANETS = [("Venus", 408523.719, 0.72333566, 0.00677672), ("Earth", 328900.56, 1.00000261, 0.01671123),
           ("Mars", 3098703.59, 1.52371034, 0.09339410), ("Jupiter", 1047.348644, 5.20288700, 0.04838624),
           ("Saturn", 3497.9018, 9.53667594, 0.05386179)]


def ring_leading(ratio, ap):
    """The turn of the near point of Mercury in a century from a ring outside it, to the leading order:
    (3 pi / 2)(m / M)(a / a_p)^3 in each orbit, in arcseconds."""
    return 1.5 * math.pi / ratio * (A_MER / AU / ap) ** 3 * ORBITS / ARCSEC


def ring_force(r, ap, k=4000):
    """The pull outward (in units of G m / au^2, r and ap in au) at the distance r inside a ring of radius ap, in
    its plane: the ring cut into k equal masses."""
    th = (np.arange(k) + 0.5) * 2 * math.pi / k
    dx = ap * np.cos(th)[None, :] - np.asarray(r, float)[:, None]
    dy = ap * np.sin(th)[None, :]
    return np.mean(dx / (dx * dx + dy * dy) ** 1.5, axis=1)


def ring_exact(ratio, ap, orbits=6, steps=1500):
    """The turn of the near point of Mercury in a century under the Sun and one ring of the mass of a planet, found
    by following Mercury and the direction of its Runge-Lenz vector, in arcseconds. Units: au, GM_sun = 1."""
    a, e = A_MER / AU, E_MER
    rs = np.linspace(a * (1 - e) * 0.98, a * (1 + e) * 1.02, 801)
    fr = ring_force(rs, ap) / ratio
    t1 = 2 * math.pi * a**1.5

    def f(_, y):
        x, z, vx, vz = y
        r = math.hypot(x, z)
        g = -1 / r**3 + np.interp(r, rs, fr) / r
        return np.array([vx, vz, g * x, g * z])

    _, ys = rk4(f, [a * (1 - e), 0.0, 0.0, math.sqrt((1 + e) / (a * (1 - e)))], orbits * t1, orbits * steps)
    x, z, vx, vz = ys.T
    r = np.hypot(x, z)
    lz = x * vz - z * vx
    ang = np.unwrap(np.arctan2(-vx * lz - z / r, vz * lz - x / r))
    means = np.array([ang[k * steps:(k + 1) * steps].mean() for k in range(orbits)])
    return np.polyfit(np.arange(orbits), means, 1)[0] * ORBITS / ARCSEC


def mercury_table():
    """The rows of the data set data/M3/mercury-perihelion: part, value and uncertainty in arcseconds a century."""
    with open(MERCURY_CSV, newline="") as fh:
        rows = [r for r in csv.reader(line for line in fh if not line.startswith("#"))]
    head, body = rows[0], rows[1:]
    i, j, k = head.index("part"), head.index("arcsec_per_century"), head.index("uncertainty")
    return {r[i]: (float(r[j]), float(r[k]) if r[k] else 0.0) for r in body}


# ---------------------------------------------------------------- scattering: alphas of radium C on gold
# Masses in u (atomic masses, as the text uses them); e^2 / (4 pi eps0) in MeV fm.
M_ALPHA, M_AU, M_AG, M_H = 4.0026, 196.97, 107.87, 1.00794
Z_AU, Z_AG = 79, 47
E2 = 1.439964                      # MeV fm
K_ALPHA = 7.7                      # MeV, the kinetic energy of the alphas in the lab
E_CM = M_AU / (M_AU + M_ALPHA) * K_ALPHA
D_AU = 2 * Z_AU * E2 / E_CM        # fm, the distance of closest approach head on, frame of the centre of mass
D_FIX = 2 * Z_AU * E2 / K_ALPHA    # fm, the same for a fixed nucleus
A_SCR = 0.88534 * 52917.721 / Z_AU ** (1 / 3)   # fm, the screening radius 0.88534 a_0 / Z^(1/3)
assert round(E_CM, 3) == 7.547 and round(D_AU, 2) == 30.15 and round(D_AU / 2, 2) == 15.07
assert round(D_FIX, 2) == 29.55 and round(A_SCR / 1e6, 3) == 0.011 and round(A_SCR / D_AU) == 362


def coulomb_path(b, d, n=600, eps=1e-3):
    """The path past a repelling centre at the origin, coming in from the left at the height b > 0, for the distance
    d of closest approach head on: 1/r = sin(psi)/b + d (cos(psi) - 1)/(2 b^2), where psi = pi - phi is the angle
    turned by the radius since far away. Gives the points (x, y) as an array n x 2."""
    psi_end = 2 * math.atan(2 * b / d)
    psi = np.linspace(eps, psi_end - eps, n)
    u = np.sin(psi) / b + d * (np.cos(psi) - 1) / (2 * b * b)
    r = 1 / u
    return np.stack([-r * np.cos(psi), r * np.sin(psi)], axis=1)


def coulomb_angle(b, d):
    """The scattering angle (radians) of the push between two charges: tan(Theta/2) = d / (2 b)."""
    return 2 * math.atan(d / (2 * b))


def rmin_coulomb(b, d):
    """The nearest distance of the push between two charges: (d/2)(1 + 1/sin(Theta/2))."""
    return 0.5 * d * (1 + 1 / math.sin(coulomb_angle(b, d) / 2))


assert round(rmin_coulomb(D_AU / 2, D_AU), 1) == 36.4
_P = coulomb_path(15.0, D_AU, 4000)
assert abs(np.min(np.hypot(_P[:, 0], _P[:, 1])) - rmin_coulomb(15.0, D_AU)) < 0.01


def clip_box(pts, x0, x1, y0, y1):
    """The part of a path inside the box (the path is assumed to cross the box once)."""
    pts = np.asarray(pts)
    m = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    idx = np.where(m)[0]
    return pts[idx[0]:idx[-1] + 1] if len(idx) else pts[:0]


_GL_N = 2000
_GL_S = (np.arange(_GL_N) + 0.5) / _GL_N    # the midpoint rule in s; the integrand is smooth on [0, 1]


def screened_angle(b, d=D_AU, a=A_SCR):
    """The scattering angle (radians) for U/E = (d/r) exp(-r/a) at the impact parameter b, from the integral for the
    angle with r = r_min / (1 - s^2), which takes away the root at the near point. a = None gives the bare push."""
    def g(r):
        return d / r if a is None else d / r * np.exp(-r / a)
    lo, hi = 1e-9, b + d + 10.0
    for _ in range(200):
        m = 0.5 * (lo + hi)
        if 1 - b * b / (m * m) - g(m) > 0:
            hi = m
        else:
            lo = m
    rm = hi
    x = 1 - _GL_S**2
    f = 1 - (b / rm) ** 2 * x**2 - g(rm / x)
    return math.pi - 2 * float(np.sum(2 * _GL_S * (b / rm) / np.sqrt(f))) / _GL_N


assert abs(screened_angle(15.0, a=None) - coulomb_angle(15.0, D_AU)) < 1e-6


def rutherford(theta, d=D_AU):
    """The Rutherford cross section (d/4)^2 / sin^4(Theta/2), in barns per steradian for d in fm."""
    return (d / 4) ** 2 / np.sin(np.asarray(theta) / 2) ** 4 / 100


def screened_table(bmin=5.0, bmax=2.0e5, n=700):
    """Impact parameters (fm), angles (radians) and the cross section (b/sr) of the screened push for gold."""
    bs = np.geomspace(bmin, bmax, n)
    th = np.array([screened_angle(b) for b in bs])
    ds = bs / np.sin(th) * np.abs(np.gradient(bs, th)) / 100
    return bs, th, ds


assert round(float(rutherford(math.radians(90))), 2) == 2.27 and round(float(rutherford(math.radians(10))), -1) == 9840
assert round((D_AU / 4) ** 2 / 100, 3) == 0.568


def lab_angle(theta, ratio):
    """The angle of the beam particle in the lab for the angle Theta of the relative motion and m1/m2 = ratio."""
    return np.arctan2(np.sin(theta), np.cos(theta) + ratio)


assert round(math.degrees(lab_angle(math.radians(150), M_ALPHA / M_AU)), 1) == 149.4
assert round(math.degrees(lab_angle(math.radians(90), M_ALPHA / M_AU)), 1) == 88.8
assert round(math.degrees(math.asin(M_H / M_ALPHA)), 1) == 14.6


# ---------------------------------------------------------------- the counts of Geiger and Marsden (1913)
GM_CSV = os.path.join(ROOT, "data", "Q1", "geiger-marsden1913", "extract", "table2-angle.csv")


def gm_series1():
    """Table II of Geiger and Marsden (1913), first series: the angles (degrees) and the counts per minute of gold
    and silver, from the data set data/Q1/geiger-marsden1913."""
    with open(GM_CSV, newline="") as fh:
        rows = [r for r in csv.DictReader(line for line in fh if not line.startswith("#")) if r["series"] == "1"]
    th = np.array([float(r["phi_deg"]) for r in rows])
    return th, np.array([float(r["Au_N"]) for r in rows]), np.array([float(r["Ag_N"]) for r in rows])


def gm_fit(th, n, lo=45.0):
    """The fit of N = A / sin^4(Theta/2) in the logarithm to the points at lo degrees and more: A, its standard error,
    the scatter s of the residuals and the residuals of all the points (natural logarithms)."""
    y = np.log(n * np.sin(np.radians(th) / 2) ** 4)
    m = th >= lo
    la = float(np.mean(y[m]))
    s = float(np.std(y[m], ddof=1))
    a = math.exp(la)
    return a, a * s / math.sqrt(int(m.sum())), s, y - la


_TH, _AU, _AG = gm_series1()
_A1, _E1, _S1, _R1 = gm_fit(_TH, _AU)
_A2, _E2, _S2, _R2 = gm_fit(_TH, _AG)
assert len(_TH) == 11 and round(_A1, 1) == 29.5 and round(_E1, 1) == 0.5 and round(_S1, 3) == 0.043
assert round(_A2, 1) == 19.5 and round(_E2, 1) == 0.4 and round(_S2, 3) == 0.049
assert [round(100 * (math.exp(r) - 1)) for r in _R1[_TH < 45]] == [20, 19, 34, 30]
assert round(100 * (math.exp(min(_R1[_TH >= 45])) - 1), 1) == -6.6
assert round(100 * (math.exp(max(_R1[_TH >= 45])) - 1), 1) == 6.3
