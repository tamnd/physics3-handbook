"""R1, Chapter 4: the numbers and the drawings that several figures of the chapter share.

- The boost of the chapter: beta = 0.6, so gamma = 1.25 and beta gamma = 0.75.
- The flash of ex:lrt-flash and fig:lrt-flash: x = 1200 m and t = 10.0 us on the Earth. The rocket has moved on to
  vt = 1799 m (1798.7 m with c = 299.79 m/us, as in the text), and in its frame the flash is at x' = -748 m and t' = 9.50 us (eq:lrt-boost). There the Earth has
  moved back to -1708 m, and the lamp is 1200/1.25 = 960 m from the Earth. Both frames agree on
  c^2 t^2 - x^2 = 7.55e6 m^2 (eq:lrt-invariant).
- The light rays of fig:lrt-light-rays: an event on each light ray is scaled by gamma(1 - beta) = 0.5 and
  gamma(1 + beta) = 2 (eq:lrt-light-rays).
- Two boosts of 0.5c make one of 0.8c (eq:lrt-two-boosts, ex:lrt-two-halves), and the probe of 0.6c from a rocket
  of 0.6c moves at 1.2/1.36 = 0.88c.
"""

import math

from _r1_02 import C, gamma

from phb.figlib import style, tint

BETA = 0.6
G = gamma(BETA)
assert abs(G - 1.25) < 1e-12 and abs(BETA * G - 0.75) < 1e-12


def boost(beta: float, ct: float, x: float) -> tuple[float, float]:
    """The coordinates (ct', x') of the event (ct, x) in a frame that moves at beta c along x (eq:lrt-matrix)."""
    g = gamma(beta)
    return g * (ct - beta * x), g * (x - beta * ct)


def compose(b1: float, b2: float) -> float:
    """The speed in units of c of two boosts along one line, b1 and then b2 (eq:lrt-two-boosts)."""
    return (b1 + b2) / (1 + b1 * b2)


# the flash
X_F = 1200.0                      # m, on the Earth
T_F = 10.0e-6                     # s, on the Earth
CT_P, X_P = boost(BETA, C * T_F, X_F)
T_P = CT_P / C
X_ROCKET = BETA * C * T_F         # m, where the rocket is in the frame of the Earth at the flash
X_EARTH = -BETA * C * T_P         # m, where the Earth is in the frame of the rocket at the flash
assert round(X_ROCKET) == 1799 and round(X_P) == -748 and round(T_P * 1e6, 2) == 9.50
assert round(X_EARTH) == -1708 and abs(X_P - X_EARTH - X_F / G) < 1e-9
assert round(((C * T_F) ** 2 - X_F ** 2) / 1e6, 2) == 7.55
assert abs(CT_P ** 2 - X_P ** 2 - ((C * T_F) ** 2 - X_F ** 2)) < 1e-3

# the light rays
assert abs(G * (1 - BETA) - 0.5) < 1e-12 and abs(G * (1 + BETA) - 2.0) < 1e-12

# two boosts
assert abs(compose(0.5, 0.5) - 0.8) < 1e-12 and round(compose(0.6, 0.6), 2) == 0.88
assert round(gamma(0.5) ** 2 * (1 + 0.25), 3) == round(gamma(0.8), 3) == 1.667


def rocket(c, x, y, length=0.7, h=0.22, color="ink"):
    """A rocket pointing along +x with its nose at (x, y): a body, a nose cone and two fins."""
    x0 = x - length
    xb = x - 0.3 * length
    c.polygon([(x0, y - h / 2), (xb, y - h / 2), (x, y), (xb, y + h / 2), (x0, y + h / 2)], color=color,
              width=style.VECTOR, fill=tint("muted", 0.85))
    for s in (1, -1):
        c.polygon([(x0, y + s * h / 2), (x0 + 0.22 * length, y + s * h / 2), (x0 - 0.05, y + s * 0.95 * h)],
                  color=color, width=style.VECTOR, fill=tint("muted", 0.6))


def probe(c, x, y, length=0.32, h=0.1, color="accent"):
    """A small probe pointing along +x with its nose at (x, y)."""
    c.polygon([(x - length, y - h / 2), (x - 0.35 * length, y - h / 2), (x, y), (x - 0.35 * length, y + h / 2),
               (x - length, y + h / 2)], color=color, width=style.VECTOR, fill=tint("accent", 0.7))


def lamp(c, p, r=0.07, flash=True):
    """A lamp at p; when it flashes, short rays around it."""
    c.point(p, color="accent", r=3.2)
    if flash:
        for k in range(8):
            a = k * math.pi / 4
            c.segment((p[0] + r * math.cos(a), p[1] + r * math.sin(a)),
                      (p[0] + 2.1 * r * math.cos(a), p[1] + 2.1 * r * math.sin(a)), color="accent",
                      width=style.CTRL)


def axis(c, x0, x1, y, name, color="ink"):
    """A horizontal x axis from x0 to x1 at height y, with an arrow head and the label name at its end."""
    c.arrow((x0, y), (x1, y), color=color, width=style.CONSTR)
    c.label((x1, y), name, pos="right", color=color, gap=3)
