"""M2, Chapter 4: the shared physics and parts of the figures of Two coupled oscillators.

The motions are the exact solutions of the linear equations of the chapter: a sum of the two normal modes, with the
normal frequencies from the eigenvalue problem. House style (docs/plan/volumes/M2.md, section 3): a displacement in
ink, its envelope dashed and grey, a drive or a force in the accent, a spring a zigzag with a fixed number of turns,
the position of equilibrium a thin dotted line.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import tint
from phb.figlib import physics as ph

G = 9.80665          # m/s^2, standard gravity (constants.yaml, g)


# ------------------------------------------------------------------------------------------ motions
def modes(k: float, kc: float, m: float) -> tuple[float, float]:
    """The normal angular frequencies of two equal blocks with outer springs k and a coupling spring kc."""
    return math.sqrt(k / m), math.sqrt((k + 2 * kc) / m)


def pendulum_modes(L: float, eps: float) -> tuple[float, float]:
    """The normal angular frequencies of two equal pendulums of length L with the coupling ratio eps."""
    w1 = math.sqrt(G / L)
    return w1, w1 * math.sqrt(1 + 2 * eps)


def motion(t, x10: float, x20: float, w1: float, w2: float):
    """x1(t), x2(t) of two equal oscillators that start at rest at x10, x20 (eq:cpl-general)."""
    t = np.asarray(t, float)
    q1, q2 = (x10 + x20) * np.cos(w1 * t), (x10 - x20) * np.cos(w2 * t)
    return (q1 + q2) / 2, (q1 - q2) / 2


def velocity(t, x10: float, x20: float, w1: float, w2: float):
    t = np.asarray(t, float)
    q1, q2 = -(x10 + x20) * w1 * np.sin(w1 * t), -(x10 - x20) * w2 * np.sin(w2 * t)
    return (q1 + q2) / 2, (q1 - q2) / 2


# ------------------------------------------------------------------------------------------ parts
def equilibrium(c, x: float, y0: float, y1: float):
    """The thin dotted line of a position of equilibrium."""
    c.path([(x, y0), (x, y1)], color="muted", width=0.4, dash="dotted")


def track(c, x0: float, x1: float, y: float, h: float = 1.0):
    """Two walls at x0 and x1 and the floor between them."""
    ph.wall(c, x0, y, y + h, side="left")
    ph.wall(c, x1, y, y + h, side="right")
    ph.ground(c, x0, x1, y)


def blocks(c, x0: float, x1: float, y: float, d1: float, d2: float, w: float = 0.7, h: float = 0.55,
           labels=("m", "m"), springs=("k", r"k_\mathrm{c}", "k"), coils: int = 7, walls: bool = True,
           eq: bool = True, fill="muted"):
    """Two blocks between walls at x0 and x1 on a floor at y, joined by three springs. d1 and d2 are the
    displacements of the blocks from their places at equilibrium, at a third and two thirds of the way. Gives back
    the centres of the blocks at equilibrium."""
    L = x1 - x0
    e1, e2 = x0 + L / 3, x0 + 2 * L / 3
    if walls:
        track(c, x0, x1, y, h + 0.35)
    ym = y + h / 2
    if eq:
        equilibrium(c, e1, y + 0.02, y + h + 0.45)
        equilibrium(c, e2, y + 0.02, y + h + 0.45)
    b1, b2 = e1 + d1, e2 + d2
    ph.spring(c, (x0, ym), (b1 - w / 2, ym), coils=coils, label=springs[0])
    ph.spring(c, (b1 + w / 2, ym), (b2 - w / 2, ym), coils=coils, label=springs[1])
    ph.spring(c, (b2 + w / 2, ym), (x1, ym), coils=coils, label=springs[2])
    ph.block(c, (b1, ym), w, h, label=labels[0], fill=fill)
    ph.block(c, (b2, ym), w, h, label=labels[1], fill=fill)
    return e1, e2


def pendulum(c, pivot, x: float, L: float, r: float = 0.13, label: str | None = None, pos="center",
             thread: str = "ink"):
    """A pendulum from `pivot` whose bob is displaced sideways by x, with the thread of length L. Gives the centre of
    the bob."""
    px, py = pivot
    dy = math.sqrt(max(L * L - x * x, 0.0))
    bob = (px + x, py - dy)
    c.path([pivot, bob], color=thread, width=0.6)
    ph.ball(c, bob, r, label=label, pos=pos)
    return bob


def bottle(c, base, h: float = 0.5, w: float = 0.22, angle: float = 0.0, fill: str = "muted"):
    """A small bottle hung by its neck: the top of the neck at `base`, the body below, turned by `angle` degrees
    about the top. Gives the top of the neck."""
    bx, by = base
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)

    def T(x, y):
        return (bx + ca * x - sa * y, by + sa * x + ca * y)

    n, s = 0.06, 0.22 * h
    outline = [(-n / 2, 0), (n / 2, 0), (n / 2, -s), (w / 2, -s - 0.12 * h), (w / 2, -h), (-w / 2, -h),
               (-w / 2, -s - 0.12 * h), (-n / 2, -s)]
    pts = [T(*p) for p in outline]
    c.polygon(pts, fill=tint(fill, 0.8), color="ink", width=0.6)
    return T(0, -0.6 * h)


def chair(c, x: float, y: float, h: float = 1.6, w: float = 0.55, facing: int = 1):
    """A chair seen from the side, standing on the floor at y, with its back at x and its seat toward `facing`."""
    seat = y + 0.48 * h
    c.path([(x, y), (x, y + h)], color="ink", width=0.8)
    c.path([(x + facing * w, y), (x + facing * w, seat)], color="ink", width=0.8)
    c.path([(x, seat), (x + facing * w, seat)], color="ink", width=1.4)
    return (x, y + h)


def sag(p, q, depth: float, n: int = 40):
    """The points of a slack string from p to q that sags by `depth` in the middle (a parabola)."""
    s = np.linspace(0, 1, n + 1)
    x = p[0] + (q[0] - p[0]) * s
    y = p[1] + (q[1] - p[1]) * s - 4 * depth * s * (1 - s)
    return np.stack([x, y], axis=1)


def peaks(f, t0: float, t1: float, w: float, phase: float = 0.0):
    """The times of the crests and troughs of cos(w t - phase) from t0 to t1, with t0 and t1: a fast oscillation
    under a slow envelope drawn through its turning points, which shows it at any scale."""
    k0 = math.ceil((w * t0 - phase) / math.pi)
    k1 = math.floor((w * t1 - phase) / math.pi)
    ts = [t0] + [(k * math.pi + phase) / w for k in range(k0, k1 + 1)] + [t1]
    return np.array(sorted(set(ts)))
