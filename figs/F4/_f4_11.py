"""Shared numbers of F4, Chapter 11: Green's functions.

The cord (sections 1 and 2): L = 1.20 m, the tension FT = 6.0 N, bags of 50 g, g = 9.81 m/s^2.
cord_g(x, xp)    the tent x_<(L - x_>)/L in metres; the dip under a weight F at xp is F G / FT.
cord_dip(x, bags) the dip in metres under bags given as (position, mass in kg), by adding their tents.

The wire (section 2): copper, 1.0 mm across, k = 400 W/(m K), h = 20 W/(m^2 K), 30 cm between the blocks,
the heater 0.20 W. m^2 = hP/(kA) = 200 per m^2, mL = 4.24.
wire_g(x, xp)    sinh(m x_<) sinh(m(L - x_>))/(kA m sinh mL) in K/W.

The car corner (section 3): m = 350 kg, f0 = 1.2 Hz, the damping 0.30 of critical, the passenger 75 kg.
car_h(t)         the impulse response exp(-gamma t) sin(wd t)/(m wd) in m/(N s), zero for t < 0.
car_step(t)      the response to a unit force switched on at t = 0, in m/N.
car_ramp(t, tau) the response to F0 put on steadily over tau, in m (tau = 0 is the sudden load).

The rod (section 5): copper, 4.0 mm across, k = 401 W/(m K), rho = 8960 kg/m^3, cp = 385 J/(kg K), so
D = 1.162e-4 m^2/s and rho cp A = 43.35 J/(K m); the touch of the soldering iron is Q = 10 J.
rod_t(x, t)      the rise Q G(x, t; 0, 0) of eq:grn-heat in kelvin, zero for t <= 0.

The flick and the pop (section 5): the cord weighs 6.0 g/m, so c = sqrt(FT/mu) = 31.62 m/s; the flick is 2.0 mN s
at 30 cm, a step J/(2 mu c) = 5.27 mm high. Sound runs at 343 m/s; the phones are at 2.0 m and 5.0 m.

The modes (section 6): mode_g(x, xp, n) is the sum of the first n terms of eq:grn-modes, in metres; the shaker
pushes the middle with 0.10 N, and shake_mid(f) is the swing of the middle, F0 tan(kL/2)/(2 FT k), in metres.

Drawing: bag(c, p) hangs a small bag under the point p of a cord; post(c, p, side) is a short hatched post that holds
the end p of a cord, hatched on its side.
"""

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib import physics as ph

G0 = 9.81

# the cord
L, FT, BAG = 1.20, 6.0, 0.050


def cord_g(x, xp):
    x = np.asarray(x, float)
    return np.minimum(x, xp) * (L - np.maximum(x, xp)) / L


def cord_dip(x, bags):
    return sum(mass * G0 * cord_g(x, xp) for xp, mass in bags) / FT


# the wire
WK, WD, WH, WL, WQ = 400.0, 1.0e-3, 20.0, 0.30, 0.20
WA = math.pi * WD ** 2 / 4
KA = WK * WA
WM = math.sqrt(WH * math.pi * WD / KA)


def wire_g(x, xp):
    x = np.asarray(x, float)
    lo, hi = np.minimum(x, xp), np.maximum(x, xp)
    return np.sinh(WM * lo) * np.sinh(WM * (WL - hi)) / (KA * WM * math.sinh(WM * WL))


# the car corner
CM, CF0, CZ = 350.0, 1.2, 0.30
W0 = 2 * math.pi * CF0
GAM = CZ * W0
WDAMP = math.sqrt(W0 ** 2 - GAM ** 2)
CK = CM * W0 ** 2
F0 = 75 * G0
TD = 2 * math.pi / WDAMP
T0 = 2 * math.pi / W0


def car_h(t):
    t = np.asarray(t, float)
    return np.where(t > 0, np.exp(-GAM * t) * np.sin(WDAMP * t) / (CM * WDAMP), 0.0)


def car_step(t):
    t = np.asarray(t, float)
    v = 1 - np.exp(-GAM * t) * (np.cos(WDAMP * t) + GAM / WDAMP * np.sin(WDAMP * t))
    return np.where(t > 0, v / CK, 0.0)


def _step_integral(t):
    t = np.asarray(t, float)
    e = np.exp(-GAM * t) * (-2 * GAM * np.cos(WDAMP * t) + (WDAMP - GAM ** 2 / WDAMP) * np.sin(WDAMP * t))
    return np.where(t > 0, (t - (e + 2 * GAM) / W0 ** 2) / CK, 0.0)


def car_ramp(t, tau):
    if tau == 0:
        return F0 * car_step(t)
    return F0 / tau * (_step_integral(t) - _step_integral(np.asarray(t, float) - tau))


# the rod
RK, RRHO, RCP, RDIAM, RQ = 401.0, 8960.0, 385.0, 4.0e-3, 10.0
RD = RK / (RRHO * RCP)
RCA = RRHO * RCP * math.pi * RDIAM ** 2 / 4


def rod_t(x, t):
    x, t = np.asarray(x, float), np.asarray(t, float)
    tt = np.where(t > 0, t, 1.0)
    v = RQ / (RCA * np.sqrt(4 * math.pi * RD * tt)) * np.exp(-x ** 2 / (4 * RD * tt))
    return np.where(t > 0, v, 0.0)


# the flick and the pop
MU = 6.0e-3
CW = math.sqrt(FT / MU)
FLICK, FLICK_X = 2.0e-3, 0.30
STEP = FLICK / (2 * MU * CW)
CS, PHONES = 343.0, (2.0, 5.0)

# the modes and the shaker
SHAKE = 0.10
F1 = CW / (2 * L)


def mode_g(x, xp, n):
    x = np.asarray(x, float)
    return sum(2 / L * np.sin(k * math.pi * x / L) * math.sin(k * math.pi * xp / L) / (k * math.pi / L) ** 2
               for k in range(1, n + 1))


def shake_mid(f):
    f = np.asarray(f, float)
    k = 2 * math.pi * np.where(f > 0, f, 1e-9) / CW
    return SHAKE * np.tan(k * L / 2) / (2 * FT * k)


assert abs(cord_dip(0.30, [(0.30, BAG)]) - 0.0184) < 5e-5
assert round(RD * 1e7) == 1162 and round(RCA, 2) == 43.35
assert round(CW, 2) == 31.62 and round(1e3 * STEP, 2) == 5.27 and round(F1, 2) == 13.18
assert abs(BAG * G0 / FT * float(mode_g(0.6, 0.6, 1)) / (BAG * G0 * L / (4 * FT)) - 8 / math.pi ** 2) < 1e-12
assert round(1e3 * float(shake_mid(F1 / 2)), 2) == 6.37 and abs(float(shake_mid(2 * F1))) < 1e-9
assert round(WM * WL, 2) == 4.24 and round(WQ * float(wire_g(0.15, 0.15)), 1) == 21.9
assert round(100 * F0 / CK, 2) == 3.70 and round(TD, 2) == 0.87 and round(T0, 2) == 0.83


def bag(c, p, s=0.11, drop=0.07, label=None, pos="right"):
    x, y = float(p[0]), float(p[1])
    c.path([(x, y), (x, y - drop)], color="ink", width=style.CONSTR)
    box = [(x - s / 2, y - drop), (x + s / 2, y - drop), (x + s / 2, y - drop - s), (x - s / 2, y - drop - s)]
    c.path(box, color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.7))
    if label:
        c.label((x + s / 2, y - drop - s / 2), label, pos=pos, size="small", gap=3)


def post(c, p, side="left", h=0.14):
    x, y = float(p[0]), float(p[1])
    ph.wall(c, x, y - h, y + h, side=side)
