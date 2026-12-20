"""M2, Chapter 5: the shared physics and parts of the figures of Many coupled oscillators.

The modes are the exact sine modes of a uniform chain with fixed ends, y_0 = y_{N+1} = 0 (eq:chn-fixed-ends):
u_{nj} = sin(j n pi/(N + 1)) and omega_n = 2 omega_0 sin(n pi/(2(N + 1))) (eq:chn-sine-shape, eq:chn-omega-n). The
numbers that come from the program `chain` are read from its output, sims/M2/chain/out. House style
(docs/plan/volumes/M2.md, section 3): a displacement in ink, a helper curve thin and grey, the position of equilibrium
a thin dotted line, a series of data in the series colours.
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import style, tint
from phb.figlib import physics as ph

S1, S2, S3, S4, S5 = "series1", "series2", "series3", "series4", "series5"

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M2", "chain", "out")


def table(name: str) -> dict[str, np.ndarray]:
    """A CSV file of the program `chain`."""
    return ph.read_table(os.path.join(OUT, name))


# ------------------------------------------------------------------------------------------ modes
def omega(n: int, N: int) -> float:
    """omega_n/omega_0 of a chain of N masses with fixed ends (eq:chn-omega-n)."""
    return 2 * math.sin(n * math.pi / (2 * (N + 1)))


def shape(n: int, N: int) -> np.ndarray:
    """u_{nj} = sin(j n pi/(N + 1)) for j = 1 to N (eq:chn-sine-shape)."""
    j = np.arange(1, N + 1)
    return np.sin(j * n * math.pi / (N + 1))


def dispersion(ka):
    """omega/omega_0 = 2 |sin(ka/2)| (eq:chn-dispersion)."""
    return 2 * np.abs(np.sin(np.asarray(ka, float) / 2))


# ------------------------------------------------------------------------------------------ parts
def mode_panel(c, f, N: int, n: int, amp: float = 1.0, curve: bool = True, color: str = "ink", r: float = 2.0,
               walls: bool = True):
    """Mode n of a chain of N masses in the Frame f, whose x range is 0 to N + 1 (in spacings) and y range holds
    +-amp: the axis, a short wall mark at each end, the thin curve amp sin(n pi x/L) and a dot at each block."""
    L = N + 1
    c.path([f(0, 0), f(L, 0)], color="muted", width=style.CONSTR, dash="dotted")
    if walls:
        for x in (0, L):
            c.path([f(x, -amp * 0.55), f(x, amp * 0.55)], color="ink", width=style.AXIS)
    if curve:
        xs = np.linspace(0, L, 161)
        f.curve((xs, amp * np.sin(n * math.pi * xs / L)), color="muted", width=style.CONSTR)
    u = shape(n, N)
    for j in range(1, N + 1):
        f.point(j, amp * u[j - 1], color=color, r=r)


def bars(c, f, xs, ys, w: float = 0.5, color: str = S1, k: float = 0.65):
    """Bars of height ys at xs in the Frame f, from zero, w wide in the units of x."""
    for x, y in zip(xs, ys):
        if abs(y) < 1e-12:
            c.path([f(x - w / 2, 0), f(x + w / 2, 0)], color=color, width=style.CURVE)
            continue
        pts = [f(x - w / 2, 0), f(x + w / 2, 0), f(x + w / 2, y), f(x - w / 2, y)]
        c.path(pts, color=color, width=style.CTRL, closed=True, fill=tint(color, k))


def cord(c, xs, ys, color: str = "ink", width: float = 0.8):
    """A beaded cord: straight pieces between the beads and the posts."""
    c.path(list(zip(xs, ys)), color=color, width=width)


def post(c, x: float, y0: float, y1: float, w: float = 0.25):
    """A fixed post: a thick vertical bar on a short ground, w on each side."""
    c.path([(x, y0), (x, y1)], color="ink", width=2.0)
    ph.ground(c, x - w, x + w, y0)
