"""B1, Chapter 1: the numbers and the path solvers that the figures of the chapter share.

The air has the density RHO = 1.2 kg/m^3 and the viscosity ETA = 1.8e-5 Pa s, the values of the text for air near
20 degrees Celsius at sea level. g is the value of constants.yaml, 9.81 m/s^2. Each ball has a mass, a diameter, the
model drag coefficient of the text and a game speed. The paths are computed by fourth-order Runge-Kutta, so that each
figure draws numbers that it computed itself.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81          # m/s^2
RHO = 1.2         # kg/m^3, air
ETA = 1.8e-5      # Pa s, air

# name: (mass in kg, diameter in m, model C_D, game speed in m/s)
BALLS = {
    "shot": (7.26, 0.12, 0.5, 13.0),
    "football": (0.43, 0.22, 0.25, 25.0),
    "ping-pong": (0.0027, 0.040, 0.5, 10.0),
    "beach": (0.10, 0.40, 0.5, 8.0),
}


def area(d: float) -> float:
    return math.pi * d * d / 4


def terminal_speed(m: float, d: float, cd: float) -> float:
    return math.sqrt(2 * m * G / (RHO * cd * area(d)))


def drag_length(m: float, d: float, cd: float) -> float:
    return 2 * m / (RHO * cd * area(d))


def reynolds(v: float, d: float) -> float:
    return RHO * v * d / ETA


def morrison_cd(re):
    """The drag coefficient of a smooth sphere from the fit of Morrison (2016), for Re up to 1e6."""
    re = np.asarray(re, dtype=float)
    return (24 / re + 2.6 * (re / 5.0) / (1 + (re / 5.0) ** 1.52)
            + 0.411 * (re / 2.63e5) ** -7.94 / (1 + (re / 2.63e5) ** -8.0)
            + 0.25 * (re / 1e6) / (1 + re / 1e6))


def path3(v0: float, elev_deg: float, azim_deg: float, m: float, d: float, cd: float, cl: float = 0.0,
          spin_axis=(0.0, 0.0, 1.0), dt: float = 1e-3, x_stop: float | None = None, every: int = 1):
    """The 3D path of a ball with gravity, quadratic drag and the Magnus force 1/2 rho C_L A v^2 (w x v)/v, with a
    fixed unit spin axis w and constant C_D and C_L. x is along the ground toward the target, y to the left and z up.
    The path stops when z < 0 or when x passes x_stop (the last point is put on that plane). Returns the points (N, 3)
    and the velocities (N, 3)."""
    k = RHO * area(d) / (2 * m)
    w = np.asarray(spin_axis, dtype=float)
    w = w / np.linalg.norm(w)
    e, a = math.radians(elev_deg), math.radians(azim_deg)
    s = np.array([0.0, 0.0, 0.0, v0 * math.cos(e) * math.cos(a), v0 * math.cos(e) * math.sin(a), v0 * math.sin(e)])

    def f(u):
        v = u[3:]
        sp = float(np.linalg.norm(v))
        acc = np.array([0.0, 0.0, -G]) - k * cd * sp * v + k * cl * sp * np.cross(w, v)
        return np.concatenate([v, acc])

    pts, vel, i = [s[:3].copy()], [s[3:].copy()], 0
    while True:
        k1 = f(s)
        k2 = f(s + 0.5 * dt * k1)
        k3 = f(s + 0.5 * dt * k2)
        k4 = f(s + dt * k3)
        new = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        i += 1
        if new[2] < 0 and i > 1:
            fr = s[2] / (s[2] - new[2])
            new = s + fr * (new - s)
            pts.append(new[:3].copy())
            vel.append(new[3:].copy())
            break
        if x_stop is not None and new[0] >= x_stop:
            fr = (x_stop - s[0]) / (new[0] - s[0])
            new = s + fr * (new - s)
            pts.append(new[:3].copy())
            vel.append(new[3:].copy())
            break
        s = new
        if i % every == 0:
            pts.append(s[:3].copy())
            vel.append(s[3:].copy())
    return np.array(pts), np.array(vel)


def range_2d(v0: float, theta_deg: float, vt: float | None, dt: float = 1e-4) -> float:
    """The range on flat ground of a ball under quadratic drag with the terminal speed vt (None for no air)."""
    th = math.radians(theta_deg)
    if vt is None:
        return v0 * v0 * math.sin(2 * th) / G
    k = G / (vt * vt)
    s = np.array([0.0, 0.0, v0 * math.cos(th), v0 * math.sin(th)])

    def f(u):
        sp = math.hypot(u[2], u[3])
        return np.array([u[2], u[3], -k * sp * u[2], -G - k * sp * u[3]])

    i = 0
    while True:
        k1 = f(s)
        k2 = f(s + 0.5 * dt * k1)
        k3 = f(s + 0.5 * dt * k2)
        k4 = f(s + dt * k3)
        new = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        i += 1
        if new[1] < 0 and i > 1:
            return float(s[0] + s[1] / (s[1] - new[1]) * (new[0] - s[0]))
        s = new


def range_loss(ratio: float, theta_deg: float, v0: float = 20.0, dt: float = 2e-4) -> float:
    """The fraction of the range on flat ground that quadratic drag takes away, for the ratio (v0/vt)^2."""
    vt = v0 / math.sqrt(ratio)
    return 1 - range_2d(v0, theta_deg, vt, dt) / range_2d(v0, theta_deg, None)


def kick_rhs(m: float, d: float, cd: float, cl: float, spin_axis=(0.0, 0.0, 1.0), v_ref: float | None = None):
    """The right side f(u) of the equations of motion of the text for the state u = (x, y, z, vx, vy, vz): gravity,
    quadratic drag and the Magnus force with a fixed unit spin axis. With v_ref None the lift coefficient is the
    constant cl. With a speed v_ref the spin is fixed and C_L grows as the spin parameter, C_L = cl v_ref/v, the model
    of Dupeux et al. (2010)."""
    k = RHO * area(d) / (2 * m)
    w = np.asarray(spin_axis, dtype=float)
    w = w / np.linalg.norm(w)

    def f(u):
        v = u[3:]
        sp = float(np.linalg.norm(v))
        c = cl if v_ref is None else cl * v_ref / sp
        acc = np.array([0.0, 0.0, -G]) - k * cd * sp * v + k * c * sp * np.cross(w, v)
        return np.concatenate([v, acc])
    return f


def rk4_step(f, u, h: float):
    """One step of the fourth-order Runge-Kutta method of the text."""
    a1 = f(u)
    a2 = f(u + 0.5 * h * a1)
    a3 = f(u + 0.5 * h * a2)
    a4 = f(u + h * a3)
    return u + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)


def euler_step(f, u, h: float):
    """One step of the Euler method: the slope at the start of the step only."""
    return u + h * f(u)


def start(v0: float, elev_deg: float, azim_deg: float = 0.0, z0: float = 0.0):
    """The state at the start: at (0, 0, z0) with the speed v0, the elevation and the azimuth in degrees."""
    e, a = math.radians(elev_deg), math.radians(azim_deg)
    return np.array([0.0, 0.0, z0, v0 * math.cos(e) * math.cos(a), v0 * math.cos(e) * math.sin(a),
                     v0 * math.sin(e)])


def fly(f, u, h: float = 1e-3, x_stop: float | None = None, t_max: float = 30.0):
    """The points of the path from the state u by RK4 steps of h, until z < 0 (the last point on the ground) or x
    passes x_stop (the last point on that plane, found by a straight line inside the last step)."""
    pts, t = [u.copy()], 0.0
    while t < t_max:
        new = rk4_step(f, u, h)
        t += h
        if new[2] < 0:
            fr = u[2] / (u[2] - new[2])
            pts.append(u + fr * (new - u))
            break
        if x_stop is not None and new[0] >= x_stop:
            fr = (x_stop - u[0]) / (new[0] - u[0])
            pts.append(u + fr * (new - u))
            break
        u = new
        pts.append(u.copy())
    return np.array(pts)
