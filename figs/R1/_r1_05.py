"""R1, Chapter 5: the numbers and the drawings that the spacetime diagrams of the chapter share.

All diagrams have x across and ct up with one scale on both axes, so that light runs at 45 degrees. The data units
are the units of the drawing (a Frame with no box), so the scale is the same on both axes by construction.

- The ship and the star of fig:std-opening and ex:std-star: the ship leaves at 0.8c (gamma = 5/3), the star is 5 light
  years away and explodes at ct = 3 years. In the frame of the ship the explosion has ct' = -5/3 and x' = 13/3; the
  frame in which the two events happen at once moves at 0.6c; both give c^2t^2 - x^2 = -16.
- The chase of ex:std-chase: a signal at ct = 1 year meets the ship at x = 4, ct = 5, when its clock reads 3; the
  answer reaches the Earth at ct = 9.
- The flash of ex:std-flash-diagram in km: x = 1.20, ct = 3.00 (2.9979), read in a frame at 0.6c as ct' = 2.85 and
  x' = -0.75.
- The unit events at 0.6c: (x, ct) = (0.75, 1.25) on the ct' axis and (1.25, 0.75) on the x' axis, 1.46 from the
  origin on the paper (eq:std-hyperbola).
"""

import math

from _r1_02 import gamma

from phb.figlib import style


def boost(beta: float, x: float, ct: float) -> tuple[float, float]:
    """The coordinates (x', ct') of the event (x, ct) in a frame that moves at beta c along x (eq:lrt-boost)."""
    g = gamma(beta)
    return g * (x - beta * ct), g * (ct - beta * x)


def unboost(beta: float, xp: float, ctp: float) -> tuple[float, float]:
    """The coordinates (x, ct) in S of the event (x', ct') of a frame that moves at beta c (eq:lrt-inverse)."""
    return boost(-beta, xp, ctp)


# the ship and the star
B_SHIP = 0.8
X_STAR, CT_E = 5.0, 3.0
_xp, _ctp = boost(B_SHIP, X_STAR, CT_E)
assert abs(_ctp + 5 / 3) < 1e-12 and abs(_xp - 13 / 3) < 1e-12
assert abs(_ctp ** 2 - _xp ** 2 + 16) < 1e-9 and abs(CT_E ** 2 - X_STAR ** 2 + 16) < 1e-12
B_ONCE = CT_E / X_STAR
assert abs(B_ONCE - 0.6) < 1e-12 and abs(boost(B_ONCE, X_STAR, CT_E)[1]) < 1e-12

# the chase
CT_MEET = 1.0 / (1 - B_SHIP)
assert abs(CT_MEET - 5) < 1e-12 and abs(CT_MEET / gamma(B_SHIP) - 3) < 1e-12
assert abs(CT_MEET + B_SHIP * CT_MEET - 9) < 1e-12

# the flash, in km
C_KM_US = 0.299792458
X_FL, CT_FL = 1.20, C_KM_US * 10.0
_xf, _ctf = boost(0.6, X_FL, CT_FL)
assert round(_ctf, 2) == 2.85 and round(_xf, 2) == -0.75

# the unit events at 0.6c
assert max(abs(a - b) for a, b in zip(unboost(0.6, 0.0, 1.0), (0.75, 1.25))) < 1e-12
assert round(math.hypot(0.75, 1.25), 2) == 1.46


def light(c, p, q):
    """A ray of light from p to q, dashed and grey."""
    c.path([p, q], color="muted", width=style.CTRL, dash="dashed")


def axes_st(c, x0, x1, y0, y1, xname="x", yname="ct", over=0.25):
    """The axes of S through the origin: x from x0 to x1, ct from y0 to y1, with arrows and names."""
    c.path([(x0, 0.0), (x1 + over, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, y0), (0.0, y1 + over)], color="ink", width=style.AXIS, arrow="->")
    if xname:
        c.label((x1 + over, 0.0), xname, pos="right", gap=3)
    if yname:
        c.label((0.0, y1 + over), yname, pos="right", gap=4)


def ticks_st(c, xs=(), ys=(), xlabels=True, ylabels=True):
    """Ticks with numbers on the axes of S through the origin."""
    for x in xs:
        c.tick((x, 0.0), (0, 1))
        if xlabels:
            c.label((x, 0.0), f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for y in ys:
        c.tick((0.0, y), (1, 0))
        if ylabels:
            c.label((0.0, y), f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)


def axes_moving(c, beta, ct0, ct1, x0, x1, color="accent", names=("ct'", "x'"), tmarks=(), xmarks=(), arrows=True):
    """The axes of a frame at beta c on the diagram of S (eq:std-axes): the ct' axis x = beta ct from ct0 to ct1, and
    the x' axis ct = beta x from x0 to x1. tmarks are the values of ct' that get a short tick across the ct' axis, at
    the events (beta gamma k, gamma k); xmarks the values of x', at (gamma k, beta gamma k)."""
    arrow = "->" if arrows else None
    c.path([(beta * ct0, ct0), (beta * ct1, ct1)], color=color, width=style.CURVE, arrow=arrow)
    c.path([(x0, beta * x0), (x1, beta * x1)], color=color, width=style.CURVE, arrow=arrow)
    if names[0]:
        c.label((beta * ct1, ct1), names[0], pos="above", color=color, gap=3)
    if names[1]:
        c.label((x1, beta * x1), names[1], pos="right", color=color, gap=3)
    g = gamma(beta)
    nt = (1.0, -beta) if beta else (1.0, 0.0)
    nx = (-beta, 1.0) if beta else (0.0, 1.0)
    for k in tmarks:
        c.tick((beta * g * k, g * k), nt, color=color)
    for k in xmarks:
        c.tick((g * k, beta * g * k), nx, color=color)


def hyperbola_up(c, x0, x1, s=1.0, n=120, **kw):
    """The upper branch of c^2t^2 - x^2 = s^2 from x = x0 to x1."""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    c.path([(x, math.sqrt(s * s + x * x)) for x in xs], **kw)


def hyperbola_side(c, ct0, ct1, s=1.0, sign=1.0, n=120, **kw):
    """The branch of x^2 - c^2t^2 = s^2 on the side sign (+1 right, -1 left), from ct = ct0 to ct1."""
    ts = [ct0 + (ct1 - ct0) * i / n for i in range(n + 1)]
    c.path([(sign * math.sqrt(s * s + t * t), t) for t in ts], **kw)
