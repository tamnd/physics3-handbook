"""Shared helpers for M2, Chapter 11 (Waves in two and three dimensions), Sections 11.3 and 11.4 (worker E).

The numbers of the text: the speed of sound v = 343 m/s in dry air at 20 C (Cramer 1993), the Doppler formula
f' = f (v + v_obs)/(v - v_src) with v_obs > 0 toward the source and v_src > 0 toward the observer, the passing car
(30 m/s, horn 400 Hz), the absorption of sound in air from ISO 9613-1 (20 C, 50 % humidity, sea level)."""

import math

import numpy as np

V = 343.0                    # m/s, speed of sound in dry air at 20 C
F_HORN, V_CAR = 400.0, 30.0  # Hz, m/s: the car of the worked example


def doppler(f, v_src=0.0, v_obs=0.0, v=V):
    """The frequency the observer measures: f (v + v_obs)/(v - v_src), speeds relative to the air, positive toward
    the other."""
    return f * (v + v_obs) / (v - v_src)


def car_heard(t, d, f=F_HORN, u=V_CAR, v=V):
    """The frequency that a listener at the closest distance d from a straight road hears at the time t, for a car at
    the speed u. The car is nearest at t = 0. The sound heard at t left the car at the time te < t with
    te + sqrt((u te)^2 + d^2)/v = t (solved exactly: a quadratic in te). The shift uses the part of the velocity
    along the line from the car to the listener, u cos(theta) with cos(theta) = -u te/R. Gives (f', te)."""
    t = np.asarray(t, float)
    # (v (t - te))^2 = u^2 te^2 + d^2  ->  (v^2 - u^2) te^2 - 2 v^2 t te + v^2 t^2 - d^2 = 0, the root with te < t
    a = v * v - u * u
    b = -2 * v * v * t
    c = v * v * t * t - d * d
    te = (-b - np.sqrt(b * b - 4 * a * c)) / (2 * a)
    R = np.hypot(u * te, d)
    cos = -u * te / R
    return f / (1 - u * cos / v), te


def iso9613_alpha(f, T=293.15, hr=50.0, pa=101.325):
    """The absorption of sound in air (ISO 9613-1, 1993) as a coefficient of the intensity in 1/m: I falls by
    exp(-alpha r). f in Hz, T in K, hr the relative humidity in percent, pa in kPa."""
    pr, T0, T01 = 101.325, 293.15, 273.16
    C = -6.8346 * (T01 / T) ** 1.261 + 4.6151
    h = hr * 10 ** C * (pr / pa)
    frO = (pa / pr) * (24 + 4.04e4 * h * (0.02 + h) / (0.391 + h))
    frN = (pa / pr) * (T / T0) ** -0.5 * (9 + 280 * h * math.exp(-4.170 * ((T / T0) ** (-1 / 3) - 1)))
    db_per_m = 8.686 * f * f * (1.84e-11 * (pa / pr) ** -1 * (T / T0) ** 0.5 + (T / T0) ** -2.5 * (
        0.01275 * math.exp(-2239.1 / T) / (frO + f * f / frO) + 0.1068 * math.exp(-3352.0 / T) / (frN + f * f / frN)))
    return db_per_m / (10 * math.log10(math.e))


def circle_pts(c0, r, n=144):
    a = np.linspace(0, 2 * math.pi, n + 1)
    return np.stack([c0[0] + r * np.cos(a), c0[1] + r * np.sin(a)], axis=1)


def clip_poly(pts, box):
    """The pieces of a polyline inside the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    out, cur = [], []
    for p in pts:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
            cur.append(p)
        elif cur:
            if len(cur) > 1:
                out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
