"""E1, Chapter 11: the shared numbers and tools of the figures of Inductance and AC circuits.

The circuit parts and the frames of the plots come from the physics kit (phb.figlib.physics). This module adds:

- the complete elliptic integrals K(k) and E(k) by the arithmetic-geometric mean, for arrays;
- the coefficient of Nagaoka (1909) for the inductance of a solenoid of finite length [@nagaoka1909];
- the flux function psi = r A_phi of a circular loop of current, and of a coil made of loops. The field lines of a
  field with an axis of symmetry are the curves of constant psi, and equal steps of psi between the lines make the
  density of the lines proportional to the field;
- the currents and charges of the LR, LC and RLC circuits of the text;
- the cut of a wire (a dot for a current toward you, a cross for a current away from you), a diode, an iron core.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style

MU0 = 1.25663706127e-6      # T m/A, constants.yaml (CODATA 2022)
EPS0 = 8.8541878188e-12     # F/m
EB = 3e6                    # V/m, the breakdown field of dry air [purcell2013]


# ------------------------------------------------------------------------------------------ elliptic integrals
def ellip_ke(m):
    """K and E of the parameter m = k^2 (arrays), by the arithmetic-geometric mean."""
    m = np.asarray(m, float)
    a = np.ones_like(m)
    b = np.sqrt(1.0 - m)
    s = 0.5 * m
    p = 0.5
    for _ in range(40):
        an, bn, cn = (a + b) / 2, np.sqrt(a * b), (a - b) / 2
        p *= 2
        s = s + p * cn * cn
        a, b = an, bn
        if np.all(np.abs(cn) < 1e-16):
            break
    K = math.pi / (2 * a)
    return K, K * (1 - s)


def nagaoka(x: float) -> float:
    """The factor of Nagaoka for a current sheet of diameter d and length l, with x = d/l: the inductance of the
    finite solenoid divided by mu0 N^2 A / l. It goes to 1 for a long coil."""
    a = x / 2
    m = 4 * a * a / (1 + 4 * a * a)
    k, kp = math.sqrt(m), math.sqrt(1 - m)
    K, E = (float(v) for v in ellip_ke(m))
    return 4 / (3 * math.pi * kp) * ((kp * kp / (k * k)) * (K - E) + E - k)


assert abs(float(ellip_ke(0.25)[0]) - 1.685750) < 1e-6 and abs(float(ellip_ke(0.25)[1]) - 1.467462) < 1e-6
assert round(nagaoka(0.2), 4) == 0.9201 and round(nagaoka(1.0), 4) == 0.6884


# ------------------------------------------------------------------------------------------ fields of loops
def loop_psi(a: float, z0: float, r, z):
    """The flux function r A_phi of a loop of radius a in the plane z = z0, for a current mu0 I = 1. The field lines
    are the curves of constant psi; 2 pi psi is the flux through the circle of radius r at height z."""
    r = np.abs(np.asarray(r, float)) + 1e-9
    dz = np.asarray(z, float) - z0
    m = 4 * a * r / ((a + r) ** 2 + dz * dz)
    m = np.minimum(m, 1 - 1e-12)
    K, E = ellip_ke(m)
    k = np.sqrt(m)
    return r * np.sqrt(a / r) / (math.pi * k) * ((1 - m / 2) * K - E)


def coil_psi(a: float, zs, r, z, current: float = 1.0):
    """The flux function of a coil: loops of radius a at the heights zs, each with the current `current`."""
    return current * sum(loop_psi(a, z0, r, z) for z0 in zs)


# ------------------------------------------------------------------------------------------ circuits
def lr_rise(t, tau):
    """I / I_final after the switch connects the battery at t = 0."""
    return 1 - np.exp(-np.asarray(t, float) / tau)


def rlc_charge(t, gamma: float, w0: float):
    """q / q0 of a series RLC circuit that starts at rest (I = 0) with the charge q0, for the damping rate gamma =
    R/(2L) and the natural frequency w0 = 1/sqrt(LC): under, critically or over damped."""
    t = np.asarray(t, float)
    if abs(gamma - w0) < 1e-12 * w0:
        return (1 + gamma * t) * np.exp(-gamma * t)
    if gamma < w0:
        wd = math.sqrt(w0 * w0 - gamma * gamma)
        return np.exp(-gamma * t) * (np.cos(wd * t) + gamma / wd * np.sin(wd * t))
    s1 = -gamma + math.sqrt(gamma * gamma - w0 * w0)
    s2 = -gamma - math.sqrt(gamma * gamma - w0 * w0)
    return (s1 * np.exp(s2 * t) - s2 * np.exp(s1 * t)) / (s1 - s2)


# ------------------------------------------------------------------------------------------ parts of drawings
def wire_cut(c, p, out: bool | None, r: float = 0.09, color: str = "ink"):
    """The cut of a wire: a circle with a dot (the current comes toward you), a cross (it goes away from you), or
    empty (out=None: no current)."""
    x, y = p
    c.circle((x, y), r, color=color, width=style.CTRL, fill="white")
    if out is None:
        return
    if out:
        c.point((x, y), color=color, r=1.0)
    else:
        d = 0.62 * r
        c.segment((x - d, y - d), (x + d, y + d), color=color, width=style.CTRL)
        c.segment((x - d, y + d), (x + d, y - d), color=color, width=style.CTRL)


def diode(c, p, q, label: str | None = None, size: float = 0.32, color: str = "ink"):
    """A diode from p to q: a triangle that points from p to q (the way it lets the current pass) and a bar at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.hypot(*d))
    u = d / L
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    a, b = m - size / 2 * u, m + size / 2 * u
    h = 0.55 * size
    c.path([p, a], color=color, width=style.CURVE * 0.75)
    c.path([b, q], color=color, width=style.CURVE * 0.75)
    c.path([a + h * n, a - h * n, b], color=color, width=style.CURVE * 0.75, closed=True, fill="white")
    c.path([b + h * n, b - h * n], color=color, width=style.CURVE * 0.75)
    if label:
        c.label(m + (h + 0.08) * n, label, pos="auto", color=color)


def core(c, x0: float, y0: float, x1: float, y1: float):
    """An iron core: a grey bar, under the wires."""
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", k=0.75, edge="muted", width=style.CONSTR)


def psi_lines(c, psi, box, levels, n: int = 200, color: str = "accent", width: float = style.VECTOR,
              arrow_x: float | None = None, axis_r: float = 1.0):
    """Draw the field lines psi(x, y) = level of a field with its axis along x (x is z, y is the signed r), for each
    level. psi is a function of arrays. The grid is computed once, for all the levels. With arrow_x, each line gets
    an arrow head where it crosses x = arrow_x: to the right inside the coil (|y| < axis_r), to the left outside.
    Gives back the lines of each level."""
    from phb.figlib import physics as ph
    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, n + 1)
    ys = np.linspace(y0, y1, n + 1)
    X, Y = np.meshgrid(xs, ys)
    F = psi(X, Y)
    dx, dy = (x1 - x0) / n, (y1 - y0) / n

    def look(x, y):
        return F[int(round((y - y0) / dy)), int(round((x - x0) / dx))]

    out = {}
    for lev in levels:
        out[lev] = ph.contour(look, box, lev, n)
        for pts in out[lev]:
            if len(pts) < 2:
                continue
            c.path(pts, color=color, width=width)
            if arrow_x is None:
                continue
            for k in range(len(pts) - 1):
                (xa, ya), (xb, yb) = pts[k], pts[k + 1]
                if (xa - arrow_x) * (xb - arrow_x) <= 0 and xa != xb:
                    y = ya + (arrow_x - xa) / (xb - xa) * (yb - ya)
                    s = 1.0 if abs(y) < axis_r else -1.0
                    h = 0.05 * (x1 - x0)
                    c.path([(arrow_x - s * h / 2, y), (arrow_x + s * h / 2, y)], color=color, width=width,
                           arrow="->")
    return out
