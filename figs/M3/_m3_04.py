"""M3, Chapter 4: the shared numbers and motions of the figures of symmetry and conservation.

The marble of @ex:noe-bowl slides without friction in a round bowl of radius R = 0.15 m. It starts at half height,
0.075 m above the bottom (theta = 60 degrees from the lowest point), moving level and round the bowl at 0.60 m/s. The
bead of @ex:noe-cone slides on a cone of half angle 30 degrees, tip down, and starts 0.10 m above the tip at 0.80
m/s. The bead of @ex:noe-hoop-energy, of 5.0 g, sits on a hoop of radius 0.12 m turned at 12 rad/s and is let go at
rest on the hoop 20 degrees from the bottom. The motions are found here with a fourth-order Runge-Kutta rule, in
numpy only. The asserts check the numbers of the text.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81                          # m/s^2, the g of the book

# the bowl
R = 0.15                          # m
TH0 = math.radians(60.0)          # the start, at half height
V0 = 0.60                         # m/s, level and round the bowl
RHO0 = R * math.sin(TH0)          # m, the distance from the axis at the start
H0 = R * (1 - math.cos(TH0))      # m, the height above the bottom
LZ = RHO0 * V0                    # m^2/s, p_phi / m

# the cone
ALPHA = math.radians(30.0)
Z0C = 0.10                        # m above the tip
V0C = 0.80                        # m/s

# the turning hoop
RH = 0.12                         # m
OM = 12.0                         # rad/s
MB = 0.005                        # kg
TH1 = math.radians(20.0)


def rk4(f, y0, t1, n):
    """Integrate y' = f(y) from 0 to t1 in n steps; returns the times and the states."""
    y = np.asarray(y0, dtype=float)
    h = t1 / n
    ts = np.linspace(0.0, t1, n + 1)
    out = np.empty((n + 1, y.size))
    out[0] = y
    for i in range(n):
        k1 = f(y)
        k2 = f(y + 0.5 * h * k1)
        k3 = f(y + 0.5 * h * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out[i + 1] = y
    return ts, out


def bisect(f, a, b, tol=1e-13):
    """A root of f between a and b, where f changes sign."""
    fa = f(a)
    for _ in range(200):
        c = 0.5 * (a + b)
        fc = f(c)
        if (fc > 0) == (fa > 0):
            a, fa = c, fc
        else:
            b = c
        if b - a < tol:
            break
    return 0.5 * (a + b)


# --- the bowl: theta from the lowest point, phi round the axis
def bowl_rhs(y, lz=LZ):
    th, thd, ph = y
    s, c = math.sin(th), math.cos(th)
    return np.array([thd, lz * lz * c / (R ** 4 * s ** 3) - G / R * s, lz / (R * R * s * s)])


def bowl_path(t1=2.0, n=8000, lz=LZ, th0=TH0):
    """The motion of the marble: times, theta, theta dot, phi."""
    ts, ys = rk4(lambda y: bowl_rhs(y, lz), [th0, 0.0, 0.0], t1, n)
    return ts, ys[:, 0], ys[:, 1], ys[:, 2]


def bowl_speeds(h):
    """The speed round the bowl and the whole speed at the height h above the bottom, from p_phi and the energy."""
    c = 1 - h / R
    rho = R * math.sqrt(1 - c * c)
    return LZ / rho, math.sqrt(V0 ** 2 + 2 * G * (H0 - h))


def bowl_ueff(th, lz=LZ):
    """The effective potential of the marble per unit mass, in J/kg."""
    return 0.5 * lz * lz / (R * math.sin(th)) ** 2 - G * R * math.cos(th)


TH_LOW = bisect(lambda th: bowl_ueff(th) - bowl_ueff(TH0), 0.05, TH0 - 1e-6)
H_LOW = R * (1 - math.cos(TH_LOW))

# --- the cone: z is the height above the tip
Z_LOW = (0.5 * V0C ** 2 + math.sqrt(0.25 * V0C ** 4 + 2 * G * V0C ** 2 * Z0C)) / (2 * G)


def cone_rhs(y, lz):
    """The cone in s, the distance from the tip along the surface: s'' = s sin^2(a) phi'^2 - g cos(a)."""
    s, sd, ph = y
    sa = math.sin(ALPHA)
    phd = lz / (s * sa) ** 2
    return np.array([sd, s * sa * sa * phd * phd - G * math.cos(ALPHA), phd])


def cone_path(t1=1.5, n=6000):
    s0 = Z0C / math.cos(ALPHA)
    lz = Z0C * math.tan(ALPHA) * V0C
    ts, ys = rk4(lambda y: cone_rhs(y, lz), [s0, 0.0, 0.0], t1, n)
    return ts, ys[:, 0], ys[:, 1], ys[:, 2]


# --- the turning hoop
def hoop_f(th):
    """0.5 R Omega^2 sin^2 + g cos, per m R: the energy function is - m R times this when the bead is still."""
    return 0.5 * RH * OM ** 2 * math.sin(th) ** 2 + G * math.cos(th)


TH_B = math.acos(G / (RH * OM ** 2))
TH2 = bisect(lambda th: hoop_f(th) - hoop_f(TH1), TH_B, math.pi / 2 + 0.5)


def hoop_energy(th, thd):
    """The energy K + U of the bead, in J."""
    return 0.5 * MB * RH ** 2 * (thd ** 2 + OM ** 2 * math.sin(th) ** 2) - MB * G * RH * math.cos(th)


def hoop_h(th, thd):
    """The energy function h of the bead, in J."""
    return 0.5 * MB * RH ** 2 * (thd ** 2 - OM ** 2 * math.sin(th) ** 2) - MB * G * RH * math.cos(th)


def hoop_path(t1=1.0, n=10000, th1=TH1, om=OM):
    f = lambda y: np.array([y[1], om * om * math.sin(y[0]) * math.cos(y[0]) - G / RH * math.sin(y[0])])
    ts, ys = rk4(f, [th1, 0.0], t1, n)
    return ts, ys[:, 0], ys[:, 1]


assert abs(RHO0 - 0.1299) < 1e-4 and abs(H0 - 0.075) < 1e-12
