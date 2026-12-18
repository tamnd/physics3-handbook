"""M1, Chapter 7: the numbers and the shared drawings of the figures of Collisions.

The graph box `Frame` and the drawings of surfaces, blocks and bars come from the helper of Chapter 6 (_m1_06.py), so
that the two chapters look the same. This file adds carts, balls, velocity arrows and the model of a bouncing ball.
"""

import math

from _m1_06 import Frame, bars, box, dot, force, ground, roots, spring, wall  # noqa: F401  (shared with Chapter 6)

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the text and the figures of the chapter


# ---------------------------------------------------------------------------------------------- physics
def collide(m1, m2, u1, u2, e=1.0):
    """The velocities after a collision on a line with the coefficient of restitution e (eq:collision-e)."""
    p = m1 * u1 + m2 * u2
    return (p - e * m2 * (u1 - u2)) / (m1 + m2), (p + e * m1 * (u1 - u2)) / (m1 + m2)


def bounce_times(h0, e, n):
    """The times of the first n bounces of a ball dropped from rest at h0 with the coefficient e, from the drop."""
    t0 = math.sqrt(2 * h0 / G)
    out, t = [t0], t0
    for k in range(1, n):
        t += 2 * e ** k * t0
        out.append(t)
    return out


def bounce_path(h0, e, nmax=40, step=0.004):
    """Samples (t, y) of the height of the bouncing ball, one list for each arc (the first fall is the first)."""
    t0 = math.sqrt(2 * h0 / G)
    arcs = [[(t0 * i / 60, h0 - 0.5 * G * (t0 * i / 60) ** 2) for i in range(61)]]
    t = t0
    for k in range(1, nmax):
        v = e ** k * G * t0
        tau = 2 * v / G
        m = max(4, int(tau / step))
        arcs.append([(t + tau * i / m, v * tau * i / m - 0.5 * G * (tau * i / m) ** 2) for i in range(m + 1)])
        t += tau
    return arcs


# ---------------------------------------------------------------------------------------------- drawings
def cart(c, x, y, w=0.7, h=0.36, label=None, fill=None, r=0.07):
    """A cart on a track at height y, centred at x: a body on two wheels. Returns the centre of the body."""
    yb = y + 2 * r
    c.polygon([(x - w / 2, yb), (x + w / 2, yb), (x + w / 2, yb + h), (x - w / 2, yb + h)],
              fill=fill or tint("muted", 0.85), color="ink", width=style.VECTOR)
    for dx in (-w / 3, w / 3):
        c.circle((x + dx, y + r), r, color="ink", width=style.CTRL, fill="white")
    if label:
        c.label((x, yb + h / 2), label, pos="center")
    return (x, yb + h / 2)


def car(c, x, y, w=1.2, h=0.42, label=None, fill=None, facing=1):
    """A side view of a car at height y, centred at x, with its bonnet toward +x (facing=1) or -x."""
    r = 0.11
    yb = y + r
    s = facing
    body = [(x - w / 2, yb), (x + w / 2, yb), (x + w / 2, yb + h * 0.55), (x + s * w * 0.22, yb + h * 0.6),
            (x + s * w * 0.08, yb + h), (x - s * w * 0.3, yb + h), (x - s * w * 0.45, yb + h * 0.6),
            (x - w / 2, yb + h * 0.55)]
    if s < 0:
        body = [(x - w / 2, yb), (x + w / 2, yb), (x + w / 2, yb + h * 0.55), (x + w * 0.45, yb + h * 0.6),
                (x + w * 0.3, yb + h), (x - w * 0.08, yb + h), (x - w * 0.22, yb + h * 0.6), (x - w / 2, yb + h * 0.55)]
    c.polygon(body, fill=fill or tint("muted", 0.85), color="ink", width=style.VECTOR)
    for dx in (-w * 0.3, w * 0.3):
        c.circle((x + dx, y + r), r, color="ink", width=style.CTRL, fill="white")
    if label:
        c.label((x, yb + h * 0.3), label, pos="center")
    return (x, yb + h / 2)


def ball(c, p, r, label=None, fill=None, color="ink"):
    """A ball of radius r at p, with an optional label inside."""
    c.circle(p, r, color=color, width=style.VECTOR, fill=fill or tint("muted", 0.8))
    if label:
        c.label(p, label, pos="center")


def vel(c, p, v, k=0.25, label=None, color="accent", pos="above", dy=0.0, rest="at rest", size=""):
    """A horizontal velocity arrow from p of length k*v; for v = 0 the words `rest` (if any)."""
    q = (p[0], p[1] + dy)
    if abs(v) < 1e-9:
        if rest:
            c.text(q, rest, pos=pos, size=size or "footnotesize", color="mutedtext")
        return
    c.arrow(q, (q[0] + k * v, q[1]), color=color, width=style.CURVE, label=label, pos=pos)


def floor(c, x0, x1, y=0.0):
    """A hard floor from x0 to x1."""
    ground(c, x0, x1, y)


def click(c, x, y, amp, width=0.05, n=7, color="ink"):
    """The trace of one click of sound at x: a short oscillation that decays, of height amp, drawn as a path."""
    pts = [(x - width * 0.2, y)]
    for i in range(n):
        a = amp * math.exp(-1.6 * i / n) * (1 if i % 2 == 0 else -1)
        pts.append((x + width * (i + 0.5) / n, y + a))
    pts.append((x + width * 1.1, y))
    c.path(pts, color=color, width=style.CTRL)


def num(v, d=1):
    """A number with d decimals for a label, in the English form (the vi file swaps the point for a comma)."""
    return f"{v:.{d}f}"
