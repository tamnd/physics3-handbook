"""M1, Chapter 2: the numbers and the drawing helpers that the figures of the chapter share.

The worked examples of the text use g = 9.81 m/s^2. The helpers compute paths in vacuum from the formulas of
Section 2.3 and paths in air by fourth-order Runge-Kutta, so that each figure draws numbers it computed itself.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81    # m/s^2, the value of g in the worked examples


def vacuum_path(v0: float, theta_deg: float, h0: float = 0.0, n: int = 160):
    """The points (x, y) of a path in vacuum from (0, h0) at speed v0 and angle theta, up to y = 0."""
    th = math.radians(theta_deg)
    vx, vy = v0 * math.cos(th), v0 * math.sin(th)
    tf = (vy + math.sqrt(vy * vy + 2 * G * h0)) / G
    t = np.linspace(0.0, tf, n)
    return np.stack([vx * t, h0 + vy * t - 0.5 * G * t * t], axis=1), tf


def range_flat(v0: float, theta_deg: float) -> float:
    return v0 * v0 * math.sin(2 * math.radians(theta_deg)) / G


def drag_path(v0: float, theta_deg: float, vt: float, law: str = "quadratic", h0: float = 0.0,
              dt: float = 1e-3, every: int = 10):
    """A path in air by RK4 with a = g - (g/vt) v (linear) or a = g - (g/vt^2) |v| v (quadratic), so that vt is the
    terminal speed. Returns the points up to the ground (the last point is put on y = 0) and the time of flight."""
    th = math.radians(theta_deg)
    s = np.array([0.0, h0, v0 * math.cos(th), v0 * math.sin(th)])

    def f(u):
        vx, vy = u[2], u[3]
        if law == "linear":
            k = G / vt
        else:
            k = G / (vt * vt) * math.hypot(vx, vy)
        return np.array([vx, vy, -k * vx, -G - k * vy])

    pts, t, i = [s[:2].copy()], 0.0, 0
    while True:
        k1 = f(s)
        k2 = f(s + 0.5 * dt * k1)
        k3 = f(s + 0.5 * dt * k2)
        k4 = f(s + dt * k3)
        new = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += dt
        i += 1
        if new[1] < 0 and new[3] < 0:
            q = s[1] / (s[1] - new[1])
            land = s[:2] + q * (new[:2] - s[:2])
            pts.append(land)
            return np.array(pts), t - dt + q * dt
        s = new
        if i % every == 0:
            pts.append(s[:2].copy())


def ball(c, p, r: float, color="accent", k: float = 0.55, edge=None):
    """A ball of radius r (in the units of the canvas), filled with a tint and outlined."""
    c.circle(p, r, color=edge or color, width=0.6, fill=_tint(color, k))


def _tint(color: str, k: float):
    from phb.figlib import tint
    return tint(color, k)


def ground(c, x0: float, x1: float, y: float = 0.0, step: float | None = None, depth: float | None = None):
    """A ground line with short hatches under it."""
    c.segment((x0, y), (x1, y), color="ink", width=0.8)
    step = step or (x1 - x0) / 24
    depth = depth or step * 0.7
    x = x0 + step * 0.5
    while x < x1:
        c.segment((x, y), (x - depth, y - depth), color="muted", width=0.4)
        x += step


def table(c, x0: float, x1: float, h: float, top: float | None = None):
    """A table seen from the side: a top from x0 to x1 at height h and two legs."""
    top = top or 0.04 * h
    c.polygon([(x0, h - top), (x1, h - top), (x1, h), (x0, h)], color="ink", width=0.6, fill=_tint("muted", 0.8))
    for x in (x0 + 0.06 * (x1 - x0), x1 - 0.06 * (x1 - x0)):
        c.segment((x, h - top), (x, 0), color="ink", width=0.8)


def errbar(c, x: float, y: float, dy: float, cap: float, color="ink", dx: float = 0.0, capy: float | None = None):
    """A vertical error bar y +- dy with caps of half width cap (and a horizontal one x +- dx)."""
    c.segment((x, y - dy), (x, y + dy), color=color, width=0.5)
    c.segment((x - cap, y - dy), (x + cap, y - dy), color=color, width=0.5)
    c.segment((x - cap, y + dy), (x + cap, y + dy), color=color, width=0.5)
    if dx:
        capy = capy or cap
        c.segment((x - dx, y), (x + dx, y), color=color, width=0.5)
        c.segment((x - dx, y - capy), (x - dx, y + capy), color=color, width=0.5)
        c.segment((x + dx, y - capy), (x + dx, y + capy), color=color, width=0.5)


# Galileo, Ms. Gal. 72, folio 116v: the release heights h above the table and the landing distances d from the foot of
# the table, in punti (about 0.94 mm). The table is H = 828 punti high; the height 828 is not written on the folio and
# is the reading of the historians (Drake 1973, Naylor 1976, Breiland 2022, Table 1).
GALILEO_H = (300, 600, 800, 828, 1000)
GALILEO_D = (800, 1172, 1328, 1340, 1500)
GALILEO_TABLE = 828


def galileo_fit():
    """The least-squares fit of d = A sqrt(h) through the origin, the residuals, and their standard deviation (the
    error bar of each point, since Galileo gave none)."""
    hs, ds = np.array(GALILEO_H, float), np.array(GALILEO_D, float)
    a = float(np.sum(ds * np.sqrt(hs)) / np.sum(hs))
    res = ds - a * np.sqrt(hs)
    sd = float(np.sqrt(np.sum(res * res) / (len(hs) - 1)))
    return a, res, sd


def galileo_rolling(h: float) -> float:
    """The landing distance of a sphere that rolls without slipping from height h and leaves the table horizontally:
    v^2 = (10/7) g h and d = v sqrt(2H/g) = 2 sqrt((5/7) h H)."""
    return 2 * math.sqrt(5 / 7 * h * GALILEO_TABLE)


def flight(v0: float, theta_deg: float, vt: float, law: str = "quadratic", dt: float = 1e-3):
    """The range and the time of flight of a path in air from level ground."""
    pts, tf = drag_path(v0, theta_deg, vt, law, dt=dt, every=10 ** 9)
    return float(pts[-1, 0]), tf


def best_angle(v0: float, vt: float, law: str = "quadratic", lo: float = 10.0, hi: float = 46.0,
               tol: float = 0.01, dt: float = 1e-3) -> float:
    """The launch angle in degrees that gives the largest range in air, by golden-section search."""
    k = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - k * (b - a), a + k * (b - a)
    fc, fd = flight(v0, c, vt, law, dt)[0], flight(v0, d, vt, law, dt)[0]
    while b - a > tol:
        if fc > fd:
            b, d, fd = d, c, fc
            c = b - k * (b - a)
            fc = flight(v0, c, vt, law, dt)[0]
        else:
            a, c, fc = c, d, fd
            d = a + k * (b - a)
            fd = flight(v0, d, vt, law, dt)[0]
    return (a + b) / 2


# The two balls of Section 2.4, with C_D = 0.5 and an air density of 1.2 kg/m^3: a table tennis ball (2.7 g, 40 mm,
# ITTF Handbook 2022, Law 2.3) and a golf ball at the limits of the Rules of Equipment (45.93 g, 42.67 mm).
CD, RHO_AIR = 0.5, 1.2


def terminal_speed(m: float, d: float) -> float:
    return math.sqrt(2 * m * G / (CD * RHO_AIR * math.pi * d * d / 4))


VT_TT = terminal_speed(2.7e-3, 0.040)       # 8.38 m/s
VT_GOLF = terminal_speed(45.93e-3, 0.04267)  # 32.4 m/s
