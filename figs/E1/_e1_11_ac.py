"""E1, Chapter 11: the shared numbers and parts of the figures of the AC sections (AC circuits and impedance, power in
AC circuits).

- the series RLC circuit of ex:lac-driven: V0 = 1.0 V, R = 10 ohm, L = 10 mH, C = 1.0 uF, so w0 = 1.00e4 rad/s,
  f0 = 1.59 kHz and Q = 10;
- its impedance Z(w) and the current amplitude of eq:lac-resonance;
- an alternating source drawn as a circle with one period of a sine wave in it (the physics kit has no such part).
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style

V0, R, L, C = 1.0, 10.0, 10e-3, 1.0e-6
W0 = 1 / math.sqrt(L * C)
F0 = W0 / (2 * math.pi)
Q = W0 * L / R
assert abs(W0 - 1e4) < 1e-6 and round(F0) == 1592 and abs(Q - 10) < 1e-9


def z_series(w, r: float = R, l: float = L, cap: float = C) -> complex:
    """The impedance R + i(wL - 1/(wC)) of the series circuit, eq:lac-z-series."""
    return complex(r, w * l - 1 / (w * cap))


def i_ratio(x, q: float):
    """I0 / (V0/R) against x = w/w0, eq:lac-resonance."""
    x = np.asarray(x, float)
    return 1 / np.sqrt(1 + q * q * (x - 1 / x) ** 2)


def lag_deg(x, q: float):
    """The lag phi of the current in degrees, tan phi = X/R = Q (x - 1/x)."""
    x = np.asarray(x, float)
    return np.degrees(np.arctan(q * (x - 1 / x)))


def ac_source(c, p, q, label: str | None = None, r: float = 0.24, side: int = 1, color: str = "ink",
              words: bool = False):
    """An alternating source from p to q: the leads, a circle of radius r in the middle and one period of a sine
    wave inside it, with the label on the left side (side=1) or the right (side=-1) of the direction p to q. With
    words=True the label is words, not math."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    c.path([p, m - r * u], color=color, width=style.CURVE * 0.75)
    c.path([m + r * u, q], color=color, width=style.CURVE * 0.75)
    c.circle(m, r, color=color, width=style.CURVE * 0.75, fill="white")
    # the wave runs across the circle, perpendicular to the leads, so it reads the same way on a vertical source
    pts = [m + (-0.6 * r + 1.2 * r * k / 40) * n * -1 + 0.3 * r * math.sin(2 * math.pi * k / 40) * u
           for k in range(41)]
    c.path(pts, color=color, width=style.CTRL)
    if label:
        c.label(m + side * (r + 0.06) * n, label, pos=math.degrees(math.atan2(*(side * n)[::-1])), color=color,
                math=not words)
