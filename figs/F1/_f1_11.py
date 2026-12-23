"""F1, Chapter 11: the shared numbers of the figures of estimation with physics.

The drops are solutions of the equation of Young and Laplace for a drop that sits on a flat solid, integrated here
along the surface from the top of the drop to the line of contact. The mountains come from data/F1/planet-peaks, and
the masses and the radii of the large bodies from data/F1/nasa-planets through _f1_02. The atom is the estimate of
the hydrogen atom from the uncertainty principle. The asserts hold the numbers of the text.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_02 import BODIES

HERE = os.path.dirname(os.path.abspath(__file__))
PEAKS_DIR = os.path.join(HERE, "..", "..", "data", "F1", "planet-peaks", "extract")

G_N = 9.80665                    # m/s^2, standard gravity
G = 6.67430e-11                  # m^3/(kg s^2)
HBAR = 1.054571817e-34           # J s
M_E = 9.1093837015e-31           # kg
E_CH = 1.602176634e-19           # C
EPS0 = 8.8541878128e-12          # F/m
M_U = 1.66053906660e-27          # kg
EV = E_CH                        # J


def lg(x: float) -> float:
    return math.log10(x)


# ------------------------------------------------------------------------------------------ the capillary length
GAMMA_W, RHO_W = 0.0728, 998.0       # water at 20 C: N/m, kg/m^3 (the values of B1 Chapter 8)
GAMMA_HG, RHO_HG = 0.465, 13600.0    # mercury
GAMMA_SOAP = 0.030                   # water with washing-up liquid, N/m, a round value


def cap_length(gamma: float, rho: float, g: float = G_N) -> float:
    """The capillary length sqrt(gamma / (rho g)) in m."""
    return math.sqrt(gamma / (rho * g))


LC_W = cap_length(GAMMA_W, RHO_W)
LC_HG = cap_length(GAMMA_HG, RHO_HG)
assert round(LC_W * 1e3, 2) == 2.73 and round(LC_HG * 1e3, 2) == 1.87


def bond(length: float, gamma: float = GAMMA_W, rho: float = RHO_W, g: float = G_N) -> float:
    """The Bond number rho g L^2 / gamma."""
    return rho * g * length**2 / gamma


assert abs(bond(LC_W) - 1) < 1e-12 and round(bond(1e-3), 3) == 0.134 and round(bond(1e-2), 1) == 13.4

# ------------------------------------------------------------------------------------------ a drop on a flat solid
THETA_WAX = math.radians(105)        # the contact angle of water on wax, a round value


def drop(b: float, theta: float = THETA_WAX, lc: float = LC_W, n: int = 4000):
    """The profile of a drop with the radius of curvature b at its top, from the equation of Young and Laplace:
    dx/ds = cos phi, dz/ds = sin phi, dphi/ds = 2/b + z/lc^2 - sin(phi)/x, with z measured down from the top.
    Integrated by Runge-Kutta from the top to the angle theta of the line of contact. Returns the points (x, z)."""
    def rhs(st):
        x, z, phi = st
        k = 2 / b + z / lc**2 - (math.sin(phi) / x if x > 0 else 1 / b)
        return (math.cos(phi), math.sin(phi), k)

    # the step: small next to b and lc; 20 n steps make a path long enough for a puddle of 30 lc half width
    ds = (math.pi * min(b, 2 * lc) + 40 * lc) / n
    x0 = 1e-9 * min(b, lc)
    st = (x0, 0.0, x0 / b)
    pts = [(0.0, 0.0)]
    for _ in range(20 * n):
        k1 = rhs(st)
        k2 = rhs(tuple(s + ds / 2 * k for s, k in zip(st, k1)))
        k3 = rhs(tuple(s + ds / 2 * k for s, k in zip(st, k2)))
        k4 = rhs(tuple(s + ds * k for s, k in zip(st, k3)))
        nxt = tuple(s + ds / 6 * (a + 2 * bb + 2 * c + d) for s, a, bb, c, d in zip(st, k1, k2, k3, k4))
        if nxt[2] >= theta:
            f = (theta - st[2]) / (nxt[2] - st[2])
            nxt = tuple(s + f * (t - s) for s, t in zip(st, nxt))
            pts.append((nxt[0], nxt[1]))
            return pts
        st = nxt
        pts.append((st[0], st[1]))
    raise RuntimeError("the drop did not reach the angle of contact")


def drop_size(b: float, theta: float = THETA_WAX, lc: float = LC_W):
    """(radius of the wetted base, height, widest half width) of the drop with the top curvature radius b."""
    pts = drop(b, theta, lc)
    base = pts[-1][1]
    return pts[-1][0], base, max(x for x, _ in pts)


def drop_of_width(a: float, theta: float = THETA_WAX, lc: float = LC_W):
    """The profile of the drop whose widest half width is a (in m), by bisection on b."""
    lo, hi = a / 10, a * 1e30
    for _ in range(45):                            # hi / lo ends below 1 + 1e-12
        mid = math.sqrt(lo * hi)
        if drop_size(mid, theta, lc)[2] > a:
            hi = mid
        else:
            lo = mid
    return drop(math.sqrt(lo * hi), theta, lc)


def height(pts):
    return pts[-1][1]


def half_width(pts):
    return max(x for x, _ in pts)


PUDDLE = 2 * LC_W * math.sin(THETA_WAX / 2)        # the thickness of a wide puddle (de Gennes)
assert round(PUDDLE * 1e3, 2) == 4.33

DROP_A = (0.5e-3, 2e-3, 5e-3, 20e-3)                # half widths of the drops of fig:phe-drops, m
DROPS = [drop_of_width(a) for a in DROP_A]
DROP_H = [height(p) for p in DROPS]
# a small drop is a cap of a sphere; for theta > 90 degrees its widest half width a is the radius of the sphere
CAP = 1 - math.cos(THETA_WAX)                       # height / half width of a cap of a sphere with theta > 90
assert abs(DROP_H[0] / DROP_A[0] / CAP - 1) < 0.05
# a wide drop is a little higher than the flat puddle: the curve of its edge round the vertical axis pulls in
assert 0 < DROP_H[-1] / PUDDLE - 1 < 0.08
assert [round(h * 1e3, 2) for h in DROP_H] == [0.62, 2.18, 3.79, 4.57]

# the height against the half width, for fig:phe-height
CURVE_A = [10 ** (-4.3 + 0.05 * i) for i in range(67)]          # 0.05 mm to 10 cm
CURVE_H = [height(drop_of_width(a)) for a in CURVE_A]

# ------------------------------------------------------------------------------------------ Tate's law
R_TIP = 1e-3                                       # m, the outer radius of the tip of a dropper


def tate_mass(r: float = R_TIP, gamma: float = GAMMA_W, g: float = G_N) -> float:
    """The mass in kg of the drop that falls when its weight equals 2 pi r gamma."""
    return 2 * math.pi * r * gamma / g


M_TATE = tate_mass()
V_TATE = M_TATE / RHO_W
R_DROP = (3 * V_TATE / (4 * math.pi)) ** (1 / 3)
assert round(M_TATE * 1e3, 4) == 0.0466 and round(R_DROP * 1e3, 2) == 2.23
assert round(tate_mass(gamma=GAMMA_SOAP) / M_TATE, 2) == 0.41

# a pond skater: legs in contact with the water over 4 cm in all, a body of 10 mg
SKATER_L, SKATER_M = 0.04, 10e-6
SKATER_F = 2 * GAMMA_W * SKATER_L                   # the most that the surface can hold up, both sides of each leg
assert round(SKATER_F * 1e3, 1) == 5.8 and round(SKATER_F / (SKATER_M * G_N)) == 59

# ------------------------------------------------------------------------------------------ mountains
SIGMA_Y = 3e8                                      # Pa, the strength of granite held in from the sides, a round value
RHO_ROCK = 2700.0                                  # kg/m^3, granite


def h_max(g: float, sigma: float = SIGMA_Y, rho: float = RHO_ROCK) -> float:
    """The highest column of rock that does not crush its base, sigma / (rho g), in m."""
    return sigma / (rho * g)


H_EARTH = h_max(G_N)
assert round(H_EARTH / 1e3, 2) == 11.33


def peaks():
    """The rows of planet-peaks: body -> (peak, height, low, high, kind, origin), heights in m."""
    out = {}
    with open(os.path.join(PEAKS_DIR, "peaks.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            lo = float(r["low_km"]) * 1e3 if r["low_km"] else None
            hi = float(r["high_km"]) * 1e3 if r["high_km"] else None
            out[r["body"]] = (r["peak"], float(r["height_km"]) * 1e3, lo, hi, r["kind"], r["origin"])
    return out


def small_bodies():
    """The rows of planet-peaks/bodies.csv: body -> (mass in kg, radius in m, density in kg/m^3)."""
    out = {}
    with open(os.path.join(PEAKS_DIR, "bodies.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            out[r["body"]] = (float(r["mass_kg"]), float(r["radius_km"]) * 1e3, float(r["density_kg_m3"]))
    return out


PEAKS = peaks()
SMALL = small_bodies()
assert len(PEAKS) == 11 and set(SMALL) == {"Vesta", "Ceres", "Iapetus"}


def mass_radius(body: str):
    if body in SMALL:
        return SMALL[body][0], SMALL[body][1]
    return BODIES[body][1], BODIES[body][2]


def gravity(body: str) -> float:
    m, r = mass_radius(body)
    return G * m / r**2


GRAV = {b: gravity(b) for b in PEAKS}
assert {b: round(g, 2) for b, g in GRAV.items()} == {
    "Mercury": 3.7, "Venus": 8.87, "Earth": 9.8, "Moon": 1.61, "Mars": 3.72, "Vesta": 0.25, "Ceres": 0.28,
    "Io": 1.8, "Titan": 1.35, "Iapetus": 0.22, "Pluto": 0.61}, {b: round(g, 2) for b, g in GRAV.items()}
assert round(h_max(GRAV["Mars"]) / 1e3, 1) == 29.9 and round(GRAV["Earth"] / GRAV["Mars"], 2) == 2.64
ROCKY = ("Mercury", "Venus", "Earth", "Moon", "Mars", "Vesta", "Io")
ICY = ("Ceres", "Titan", "Iapetus", "Pluto")
# every peak lies below the line of the rock, and the Earth and Mars come nearest to it
RATIO = {b: PEAKS[b][1] / h_max(GRAV[b]) for b in PEAKS}
assert max(RATIO.values()) < 1 and sorted(RATIO, key=RATIO.get)[-2:] == ["Mars", "Earth"]
assert round(RATIO["Earth"], 2) == 0.9 and round(RATIO["Mars"], 2) == 0.73, RATIO

# the radius at which the highest mountain is as high as the body is wide: sigma/(rho g) = R, g = 4/3 pi G rho R
R_ROUND = math.sqrt(3 * SIGMA_Y / (4 * math.pi * G * RHO_ROCK**2))
assert round(R_ROUND / 1e3) == 384


def h_over_r(r: float, sigma: float = SIGMA_Y, rho: float = RHO_ROCK) -> float:
    """h_max / R for a body of rock of radius r: 3 sigma / (4 pi G rho^2 r^2)."""
    return 3 * sigma / (4 * math.pi * G * rho**2 * r**2)


# ------------------------------------------------------------------------------------------ the atom
K_E = E_CH**2 / (4 * math.pi * EPS0)              # e^2/(4 pi eps0), J m


def atom_energy(r: float) -> float:
    """The energy of the electron of hydrogen held in the size r: hbar^2/(2 m r^2) - e^2/(4 pi eps0 r), in J."""
    return HBAR**2 / (2 * M_E * r**2) - K_E / r


A0 = HBAR**2 / (M_E * K_E)
RY = K_E / (2 * A0)
assert round(A0 * 1e9, 4) == 0.0529 and round(RY / EV, 1) == 13.6
assert abs(atom_energy(A0) + RY) < 1e-25

# iron (Kittel 2005): the cohesive energy, the bulk modulus, the density
FE_A, FE_COH, FE_B, FE_RHO = 55.85, 4.28, 1.683e11, 7874.0
D_ATOM = 0.25e-9                                   # m, the spacing of the atoms, about 5 a0
assert round(D_ATOM / A0, 1) == 4.7
RHO_EST = FE_A * M_U / D_ATOM**3
B_EST = FE_COH * EV / D_ATOM**3
C_EST = math.sqrt(B_EST / RHO_EST)
C_FE = math.sqrt(FE_B / FE_RHO)
assert round(RHO_EST) == 5935 and round(B_EST / 1e10, 1) == 4.4 and round(C_EST) == 2719 and round(C_FE) == 4623

# ------------------------------------------------------------------------------------------ the exercises
# exr:phe-puddle: made-up heights of drops of glycerol on a plastic with the contact angle 90 degrees, from the
# solutions of Young and Laplace with the capillary length of glycerol, rounded to 0.05 mm as a reader would read them
GAMMA_GLY, RHO_GLY = 0.063, 1260.0
LC_GLY = cap_length(GAMMA_GLY, RHO_GLY)
THETA_GLY = math.radians(90)
EXR_PUDDLE_A = (0.5e-3, 1e-3, 2e-3, 4e-3, 8e-3, 16e-3, 32e-3)
EXR_PUDDLE_H = [round(height(drop_of_width(a, THETA_GLY, LC_GLY)) * 2e4) / 2e4 for a in EXR_PUDDLE_A]
PUDDLE_GLY = 2 * LC_GLY * math.sin(THETA_GLY / 2)
assert round(LC_GLY * 1e3, 2) == 2.26 and round(PUDDLE_GLY * 1e3, 2) == 3.19
assert [round(h * 1e3, 2) for h in EXR_PUDDLE_H] == [0.5, 0.95, 1.75, 2.7, 3.35, 3.4, 3.3], EXR_PUDDLE_H



# exr:phe-tate-fit: made-up masses of 20 drops of water from five tips, with the factor 0.62 of real drops and a
# small scatter written here by hand
EXR_TATE_R = (0.5e-3, 1.0e-3, 1.5e-3, 2.0e-3, 2.5e-3)
EXR_TATE_SCATTER = (1.02, 0.98, 1.01, 0.99, 1.00)
EXR_TATE_M20 = [round(20 * 0.62 * tate_mass(r) * s * 1e3, 2) for r, s in zip(EXR_TATE_R, EXR_TATE_SCATTER)]  # g
assert EXR_TATE_M20 == [0.29, 0.57, 0.88, 1.15, 1.45], EXR_TATE_M20
# the fit through the origin of the mass of one drop against r: m = k r, k = sum(m r) / sum(r^2)
_m1 = [m / 20 * 1e-3 for m in EXR_TATE_M20]
TATE_K = sum(m * r for m, r in zip(_m1, EXR_TATE_R)) / sum(r * r for r in EXR_TATE_R)
TATE_GAMMA_APP = TATE_K * G_N / (2 * math.pi)
assert round(TATE_K, 4) == 0.0289 and round(TATE_GAMMA_APP, 4) == 0.0452 and round(TATE_GAMMA_APP / GAMMA_W, 2) == 0.62


# exr:phe-pair-curve: a made-up energy of a pair of atoms, the curve of Morse with the depth 2 eV, the spacing
# 0.25 nm and the width 1/a = 0.125 nm
MORSE_D, MORSE_R0, MORSE_A = 2.0, 0.25, 8.0         # eV, nm, 1/nm


def morse(r_nm: float) -> float:
    return MORSE_D * ((1 - math.exp(-MORSE_A * (r_nm - MORSE_R0))) ** 2 - 1)


MORSE_K = 2 * MORSE_D * MORSE_A**2                  # eV/nm^2, the curvature at the bottom
B_DEPTH = MORSE_D / MORSE_R0**3 * EV * 1e27         # Pa
B_CURVE = MORSE_K / MORSE_R0 * EV * 1e27            # Pa
assert round(B_DEPTH / 1e10, 2) == 2.05 and round(B_CURVE / 1e11, 2) == 1.64 and round(B_CURVE / B_DEPTH) == 8
