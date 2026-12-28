"""E2, Chapter 1: the shared numbers and tools of the figures of Circuits as models.

The circuit parts (wire, resistor, battery, switch, meter, lamp, current, junction) and the plots (Frame) come from
the physics kit, phb.figlib.physics. This module adds the numbers of the chapter, the two symbols that the kit does
not have (an ideal current source, a diode and the ground of the reference node), a closed box with two terminals,
the model of the lamp of Example ex:ckt-lamp, the simulated record of the lab, and a log axis drawn on a Frame.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import FILL, tint

PART = 0.9                                   # the width (pt) of wires and parts, as in the physics kit

# The simulated 9 V battery of fig:ckt-opening (the data sheet gives no internal resistance)
EMF, R_INT = 9.40, 4.0                       # V, ohm
LOADS = (1000.0, 470.0, 220.0, 100.0, 47.0)  # ohm

# The charge of the Energizer 522 down to 4.8 V at 21 degC, read from the curves of its data sheet [energizer2019]
CAPACITY = ((10.0, 600.0), (25.0, 560.0), (50.0, 440.0))   # (mA, mA h)

# The lamp of Example ex:ckt-lamp: rated 6.0 V and 0.30 A, I = 0.30 A (V / 6.0 V)^0.6
LAMP_V, LAMP_I, LAMP_N = 6.0, 0.30, 0.6

# The simulated record of lab:ckt-battery-thevenin: the readings of the battery (V) with no load and the loads LOADS,
# new and after ten minutes on 220 ohm (the model with E = 9.28 V and r = 4.3 ohm), rounded to the 0.01 V step of
# the meter; and the box of the friend, read on 1.0 kohm and 470 ohm, and on 220 ohm to test the prediction.
LAB_NEW = (9.40, 9.36, 9.32, 9.23, 9.04, 8.66)
LAB_OLD = (9.28, 9.24, 9.20, 9.10, 8.90, 8.50)
LAB_BOX = ((1000.0, 3.821), (470.0, 2.617), (220.0, 1.561))   # (ohm, V)

# The box of the prediction and of Example ex:ckt-box
BOX_V, BOX_R = 6.0, 0.5                      # V, kohm


def lamp_current(v: float) -> float:
    """The current (A) of the lamp model at the voltage v (V)."""
    return LAMP_I * (max(v, 0.0) / LAMP_V) ** LAMP_N


def lamp_voltage(i: float) -> float:
    """The voltage (V) of the lamp model at the current i (A), the inverse of lamp_current."""
    return LAMP_V * (max(i, 0.0) / LAMP_I) ** (1 / LAMP_N)


def operating_point(vs: float, r: float) -> tuple[float, float]:
    """The crossing (V, I) of the lamp with the load line V = vs - I r, by bisection on V."""
    lo, hi = 0.0, vs
    for _ in range(200):
        v = (lo + hi) / 2
        if lamp_current(v) > (vs - v) / r:
            hi = v
        else:
            lo = v
    v = (lo + hi) / 2
    return v, lamp_current(v)


def current_source(c, p, q, label: str | None = None, r: float = 0.2, color: str = "ink", side: int = 1):
    """An ideal current source from p to q: a circle with an arrow inside that points from p to q (the current
    leaves at the q end), and its label on the left side (side=1) or the right (side=-1)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.hypot(*d))
    u = d / L
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    c.path([p, m - r * u], color=color, width=PART)
    c.path([m + r * u, q], color=color, width=PART)
    c.circle(m, r, color=color, width=PART)
    c.path([m - 0.65 * r * u, m + 0.65 * r * u], color=color, width=PART, arrow="->")
    if label:
        c.label(m + side * (r + 0.04) * n, label, pos=math.degrees(math.atan2(side * n[1], side * n[0])),
                color=color)


def diode(c, p, q, label: str | None = None, light: bool = False, size: float = 0.3, color: str = "ink",
          side: int = 1):
    """A diode from p to q: a triangle that points from the anode at p to the cathode at q, and a bar at q. light=True
    adds the two arrows of the light that falls on a photodiode, on the side opposite the label."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    h, w = size / 2, 0.55 * size
    c.path([p, m - h * u], color=color, width=PART)
    c.path([m + h * u, q], color=color, width=PART)
    c.path([m - h * u + w * n, m - h * u - w * n, m + h * u], color=color, width=PART, closed=True)
    c.path([m + h * u + w * n, m + h * u - w * n], color=color, width=PART)
    if light:
        for k in (-0.5, 0.5):
            tip = m + k * size * u - side * (w + 0.05) * n
            c.path([tip - 0.32 * (u + side * n), tip], color=color, width=PART, arrow="->")
    if label:
        c.label(m + side * (w + 0.04) * n, label, pos=math.degrees(math.atan2(side * n[1], side * n[0])),
                color=color)


def ground(c, p, w: float = 0.22, color: str = "ink"):
    """The ground symbol of the reference node below the point p: a short lead and three bars."""
    x, y = float(p[0]), float(p[1])
    c.path([(x, y), (x, y - 0.12)], color=color, width=PART)
    for k, f in enumerate((1.0, 0.62, 0.28)):
        yy = y - 0.12 - 0.07 * k
        c.path([(x - w / 2 * f, yy), (x + w / 2 * f, yy)], color=color, width=PART)


def terminal(c, p, label: str | None = None, pos="right", color: str = "ink"):
    """A terminal: a small open circle, with its name."""
    c.point(p, label, pos=pos, color=color, hollow=True, r=2.0)


def black_box(c, x0: float, y0: float, x1: float, y1: float, words: str | None = None):
    """A closed box, filled light grey, with words inside."""
    box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    c.path(box, color=None, closed=True, fill=tint("muted", 0.8), layer=FILL)
    c.path(box, color="ink", width=PART, closed=True)
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center", size="footnotesize")


def log_axis(c, f, lo: int, hi: int, at: float, names=None):
    """Decade ticks 10^lo .. 10^hi on the x axis of a Frame f whose data are log10 of the values, at the y `at`, with
    minor ticks at 2..9 of each decade. names maps a decade to its label (default 10^k)."""
    for k in range(lo, hi + 1):
        p = f(k, at)
        c.tick(p, (0, 1), length=3.0)
        name = names[k] if names and k in names else f"10^{{{k}}}"
        c.label(p, name, pos="below", size="footnotesize", gap=2.6, tick=True)
        if k < hi:
            for m in range(2, 10):
                c.tick(f(k + math.log10(m), at), (0, 1), length=1.6)
