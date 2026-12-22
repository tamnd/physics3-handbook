"""B1, Chapter 5: the drawings and the models that the figures of the chapter share.

A bicycle and its rider from behind (rear) and from above (top), in metres, with the contact at the point o.
A lean phi in degrees is positive to the left, so the drawing from behind turns counterclockwise.

The two tracks: the back contact runs along the curve y(x), the frame points along the tangent of this curve in the
direction of travel, and the front contact is the wheelbase w ahead along the frame (sec:bik-balance-by-steering).

The countersteer model: h phi'' = g phi - (v^2 / w) delta (eq:bik-steer-lean), with phi and delta positive to the
left, and the rider's rule delta = (w / v^2) (g phi + K1 (phi - PHI_REF) + K2 phi'). The rule makes
h phi'' = -K1 (phi - PHI_REF) - K2 phi', a lean that moves to PHI_REF with no overshoot (K2^2 = 4 h K1). The heading
psi of the frame changes as psi' = v delta / w, and the back contact moves along the heading at the speed v.
g is the value of constants.yaml, 9.81 m/s^2.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import physics as ph

G = 9.81
H = 1.1                      # m, the height of the centre of mass, a model value
W = 1.0                      # m, the wheelbase, a model value
V = 20 / 3.6                 # m/s, 20 km/h
K1, K2 = 6.875, 5.5          # m/s^2 per rad and m/s per rad
PHI_REF = math.radians(17.5)  # the lean of a turn of 10 m at 20 km/h, ex:bik-lean-20
assert abs(K2 ** 2 - 4 * H * K1) < 1e-12
assert abs(math.degrees(math.atan(V ** 2 / (G * 10))) - 17.5) < 0.05


def rot(v, deg: float) -> np.ndarray:
    a = math.radians(deg)
    return np.array([math.cos(a) * v[0] - math.sin(a) * v[1], math.sin(a) * v[0] + math.cos(a) * v[1]])


def rear(c, o=(0.0, 0.0), phi: float = 0.0, s: float = 1.0, rider: bool = True, color: str = "ink",
         cm: bool = True, cm_at: float = H) -> dict:
    """A bicycle and its rider from behind, leaning by phi degrees about the contact o. Gives back the points."""
    o = np.asarray(o, float)

    def P(x, y):
        return o + s * rot((x, y), phi)

    c.path([P(-0.022, 0.0), P(0.022, 0.0), P(0.022, 0.66), P(-0.022, 0.66)], color=color, closed=True,
           fill="white", width=0.8)
    c.path([P(0, 0.66), P(0, 0.93)], color=color, width=1.2)
    c.path([P(-0.07, 0.95), P(0.07, 0.95)], color=color, width=2.0)
    c.path([P(-0.24, 1.07), P(0.24, 1.07)], color=color, width=1.2)
    if rider:
        for k in (-1, 1):
            c.path([P(0.08 * k, 0.98), P(0.15 * k, 0.62), P(0.14 * k, 0.32)], color=color, width=1.0)
            c.path([P(0.15 * k, 1.38), P(0.23 * k, 1.07)], color=color, width=1.0)
        c.path([P(-0.1, 0.96), P(0.1, 0.96), P(0.16, 1.41), P(-0.16, 1.41)], color=color, closed=True,
               fill="white", width=0.8)
        c.circle(P(0, 1.53), 0.085 * s, color=color, fill="white", width=0.8)
    pts = {"o": o, "cm": P(0, cm_at), "top": P(0, 1.62), "up": rot((0, 1), phi)}
    if cm:
        ph.cm_mark(c, pts["cm"], r=0.05 * s)
    return pts


def top(c, p=(0.0, 0.0), psi: float = 0.0, delta: float = 0.0, s: float = 1.0, w: float = W, color: str = "ink"):
    """A bicycle from above with the back contact at p, the frame at the heading psi (degrees from straight up,
    positive to the left) and the front wheel turned by delta degrees. Gives back the front contact."""
    p = np.asarray(p, float)
    u = rot((0, 1), psi)
    f = p + s * w * u
    uf = rot((0, 1), psi + delta)
    for q, d in ((p, u), (f, uf)):
        c.path([q - 0.33 * s * d, q + 0.33 * s * d], color=color, width=2.2)
    c.path([p, f - 0.12 * s * u], color=color, width=1.0)
    bar = f - 0.12 * s * u
    n = rot(uf, 90)
    c.path([bar - 0.24 * s * n, bar + 0.24 * s * n], color=color, width=1.2)
    c.circle(p + 0.3 * s * w * u, 0.1 * s, color=color, fill="white", width=0.8)
    return f


# ------------------------------------------------------------------------------------------------- the two tracks
def tracks(xs, y, dy, w: float = W, sign: float = 1.0):
    """The back track (x, y(x)) and the front track, for travel toward +x (sign 1) or -x (sign -1)."""
    xs = np.asarray(xs, float)
    yb, d = y(xs), dy(xs)
    n = np.hypot(1.0, d)
    back = np.stack([xs, yb], axis=1)
    front = back + sign * w * np.stack([1.0 / n, d / n], axis=1)
    return back, front


# ------------------------------------------------------------------------------------------------- countersteering
def countersteer(t_end: float = 3.0, dt: float = 0.001):
    """The model of the turn: arrays of t, phi, phi', psi, x, y and delta (angles in radians)."""

    def rhs(s):
        phi, dphi, psi, x, y = s
        delta = (W / V ** 2) * (G * phi + K1 * (phi - PHI_REF) + K2 * dphi)
        return np.array([dphi, (G * phi - V ** 2 * delta / W) / H, V * delta / W,
                         -V * math.sin(psi), V * math.cos(psi)]), delta

    s = np.zeros(5)
    rows = []
    for i in range(int(round(t_end / dt)) + 1):
        f, delta = rhs(s)
        rows.append((i * dt, *s, delta))
        k2 = rhs(s + dt / 2 * f)[0]
        k3 = rhs(s + dt / 2 * k2)[0]
        k4 = rhs(s + dt * k3)[0]
        s = s + dt / 6 * (f + 2 * k2 + 2 * k3 + k4)
    return np.array(rows).T


# ------------------------------------------------------------------------------------------------- the side view
def side(c, w: float = 1.02, rr: float = 0.30, rf: float = 0.35, head: float = 72.0, trail: float = 0.08,
         color: str = "ink", rider: bool = True, rider_color: str = "muted") -> dict:
    """A bicycle from the side, the front to the right, with the back contact at (0, 0) and the front contact at
    (w, 0), in metres. The steering axis makes the head angle with the ground and meets it the trail ahead of the
    front contact. The rider is a stick figure in rider_color. Gives back the points."""
    th = math.radians(head)
    u = np.array([-math.cos(th), math.sin(th)])          # along the steering axis, up and back
    gp = np.array([w + trail, 0.0])

    def ax(y):
        return gp + (y / math.sin(th)) * u

    a, f = np.array([0.0, rr]), np.array([w, rf])
    for q, r in ((a, rr), (f, rf)):
        c.circle(q, r, color=color, width=1.4)
        c.circle(q, r - 0.03, color="muted", width=0.6)
        c.point(q, r=1.4, color=color)
    bb, seat = np.array([0.41 * w, 0.28]), np.array([0.28 * w, 0.86])
    hb, ht = ax(0.66), ax(0.86)
    for p, q in ((a, bb), (a, seat), (bb, seat), (seat, ht), (bb, hb)):
        c.path([p, q], color=color, width=1.2)
    c.path([hb, ht], color=color, width=2.6)
    c.path([hb, ax(rf + 0.12), f], color=color, width=1.4, smooth=True)
    stem = ax(1.0)
    bar = stem + (0.07, -0.01)
    c.path([ht, stem, bar], color=color, width=1.2)
    c.path([seat + (-0.08, 0.03), seat + (0.07, 0.03)], color=color, width=2.4)
    pts = {"a": a, "f": f, "bb": bb, "seat": seat, "bar": bar, "gp": gp, "u": u, "front": np.array([w, 0.0])}
    if rider:
        hip = seat + (0.0, 0.06)
        sh = hip + (0.29 * w, 0.44)
        c.circle(sh + (0.10, 0.11), 0.085, color=rider_color, width=0.9, fill="white")
        c.path([hip, sh], color=rider_color, width=1.6)
        d = (bar - sh) / np.hypot(*(bar - sh))
        c.path([sh, sh + 0.5 * (bar - sh) + 0.04 * np.array([-d[1], d[0]]), bar], color=rider_color, width=1.1)
        c.path([hip, bb + (0.16, 0.36), bb + (0.06, -0.06)], color=rider_color, width=1.3)
        pts["hip"], pts["shoulder"] = hip, sh
    return pts
