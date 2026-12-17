"""M1, Chapter 3, fig:spring-scale-calibration, fig:force-sum, fig:mass-by-acceleration, fig:kibble-balance. The
figures of section 3.2, force and mass."""

from __future__ import annotations

import math

import numpy as np
from _m1_03 import block, cart, ground, spring

from phb.figlib import FULL, WIDE, figure, tint

ALT_SPRING = ("A scale spring pulls a ring against reference springs; the stretch of the scale spring against the "
              "number of reference springs is a straight line through the origin.")
ALT_FORCE_SUM = ("Three forces on a ring drawn from one point, and the same forces head to tail with their sum of "
                 "3.03 newtons at 31.5 degrees.")
ALT_MASS = ("The same spring at the same stretch pulls a standard cart of 1.00 kilogram and an unknown cart; the "
            "accelerations are 0.60 and 0.40 metres per second squared.")
ALT_KIBBLE = ("A Kibble balance: a test mass on one side of a beam and a coil in a magnet on the other, in the "
              "weighing mode and in the moving mode.")

# 3.2 numbers
F1, F2, F3 = np.array([4.0, 0.0]), np.array([0.0, 3.0]), 2.0 * np.array([math.cos(math.radians(225)),
                                                                        math.sin(math.radians(225))])
FNET = F1 + F2 + F3
assert abs(np.hypot(*FNET) - 3.03) < 0.005 and abs(math.degrees(math.atan2(FNET[1], FNET[0])) - 31.5) < 0.05
M0, A0, A1 = 1.00, 0.60, 0.40
assert abs(M0 * A0 / A1 - 1.50) < 1e-12


@figure("m1-03-spring-scale-calibration", size=(FULL, 2.4), panels=2, ratios=(1, 1.9), share=False, alt=ALT_SPRING)
def spring_scale_calibration(a, b):
    """M1, Chapter 3, fig:spring-scale-calibration. Computed points: 2.0 cm per unit, error 0.2 cm."""
    # (a) the scale spring above the ring, three reference springs below it
    a.segment((-0.9, 3.0), (0.9, 3.0), color="ink", width=1.2)
    for x in np.arange(-0.85, 0.9, 0.15):
        a.segment((x, 3.0), (x + 0.1, 3.1), color="muted", width=0.4)
    spring(a, (0, 3.0), (0, 1.6), coils=7, amp=0.09, color="accent", width=1.0)
    a.circle((0, 1.48), 0.12, color="ink", width=0.8)
    a.label((0.15, 2.3), r"\text{scale}", pos="right")
    for x in (-0.6, 0.0, 0.6):
        a.segment((0, 1.36), (x, 1.2), color="ink", width=0.5)
        spring(a, (x, 1.2), (x, 0.1), coils=5, amp=0.07)
    a.segment((-0.9, 0.1), (0.9, 0.1), color="ink", width=1.2)
    for x in np.arange(-0.85, 0.9, 0.15):
        a.segment((x, 0.1), (x + 0.1, 0.0), color="muted", width=0.4)
    a.label((0.75, 0.65), "n = 3", pos="right")
    a.caption = "scale and reference springs"
    # (b) the stretch against n, with error bars
    n = np.arange(0, 6)
    rng = np.random.default_rng(7)
    s = 2.0 * n + np.round(rng.normal(0, 0.2, n.size), 2)
    s[0] = 0.0
    assert np.all(np.abs(s - 2.0 * n) < 0.4)
    b.axes(0, 5.5, 0, 11.5, xlabel=r"n\ (\text{units})", ylabel=r"\text{stretch (cm)}", xticks=range(0, 6),
           yticks=range(0, 12, 2), grid=True)
    b.segment((0, 0), (5.5, 11.0), color="accent", width=1.0)
    for x, y in zip(n, s):
        b.segment((x, y - 0.2), (x, y + 0.2), color="ink", width=0.6)
        b.segment((x - 0.07, y - 0.2), (x + 0.07, y - 0.2), color="ink", width=0.6)
        b.segment((x - 0.07, y + 0.2), (x + 0.07, y + 0.2), color="ink", width=0.6)
        b.point((x, y), r=1.2)
    b.caption = "calibration"


@figure("m1-03-force-sum", size=(FULL, 2.3), panels=2, alt=ALT_FORCE_SUM)
def force_sum(a, b):
    """M1, Chapter 3, fig:force-sum. F1 = 4.0 N along x, F2 = 3.0 N along y, F3 = 2.0 N at 225 degrees."""
    o = np.zeros(2)
    for c in (a, b):
        c.view(-1.8, 4.6, -1.8, 3.4)
    a.segment((-1.6, 0), (4.4, 0), color="light", width=0.4)
    a.segment((0, -1.6), (0, 3.3), color="light", width=0.4)
    a.arrow(o, F1, width=1.0, label=r"\mathbf{F}_1", pos="above")
    a.arrow(o, F2, width=1.0, label=r"\mathbf{F}_2", pos="right")
    a.arrow(o, F3, width=1.0, label=r"\mathbf{F}_3", pos="left")
    a.circle(o, 0.12, color="ink", width=0.8, fill="white")
    a.angle(o, (1, 0), F3, label="225^\\circ", r=18)
    a.caption = "three forces on a ring"
    p1, p2, p3 = F1, F1 + F2, F1 + F2 + F3
    b.arrow(o, p1, width=1.0, label=r"\mathbf{F}_1", pos="below")
    b.arrow(p1, p2, width=1.0, label=r"\mathbf{F}_2", pos="right", at=0.5)
    b.arrow(p2, p3, width=1.0, label=r"\mathbf{F}_3", pos="above right", at=0.5)
    b.arrow(o, p3, color="accent", width=1.4, label=r"\mathbf{F}_\text{net}", pos="above left", at=0.55)
    b.angle(o, (1, 0), p3, label="31.5^\\circ", r=16)
    b.caption = "head to tail"


@figure("m1-03-mass-by-acceleration", size=(FULL, 2.0), alt=ALT_MASS)
def mass_by_acceleration(c):
    """M1, Chapter 3, fig:mass-by-acceleration. Same force; a0 = 0.60 m/s^2 for 1.00 kg, a = 0.40 m/s^2."""
    k = 2.0  # drawing units per m/s^2
    for y0, w, lab, acc, alab in ((1.3, 1.0, r"1.00\ \text{kg}", A0, r"a_0 = 0.60\ \text{m/s}^2"),
                                  (0.0, 1.5, r"m = ?", A1, r"a = 0.40\ \text{m/s}^2")):
        ground(c, -0.2, 4.4, y0)
        x0 = 2.2
        cart(c, x0, y0, w=w, h=0.45, label=lab)
        spring(c, (x0 - 1.2, y0 + 0.4), (x0, y0 + 0.4), coils=5, amp=0.07)
        c.rounded_rect(x0 - 1.55, y0 + 0.3, x0 - 1.2, y0 + 0.5, 0.06, color="ink", width=0.8,
                       fill=tint("muted", 0.8))
        c.text((x0 - 1.38, y0 + 0.62), "hand", pos="above", size="footnotesize")
        c.arrow((x0, y0 + 0.95), (x0 + k * acc, y0 + 0.95), color="accent", width=1.2, label=alab, pos="right")


@figure("m1-03-kibble-balance", size=(WIDE, 2.4), panels=2, alt=ALT_KIBBLE)
def kibble_balance(a, b):
    """M1, Chapter 3, fig:kibble-balance. A schematic, not to scale."""
    for c, mode in ((a, "weigh"), (b, "move")):
        # beam on a pivot
        c.polygon([(-0.15, 0), (0.15, 0), (0, 0.25)], fill=tint("muted", 0.7), color="ink", width=0.6)
        c.segment((-1.3, 0.25), (1.3, 0.25), color="ink", width=1.4)
        # left: the test mass
        c.segment((-1.2, 0.25), (-1.2, -0.6), color="ink", width=0.5)
        block(c, -1.45, -1.1, 0.5, 0.5, "m")
        # right: the coil in a ring magnet (drawn as two pole pieces)
        c.segment((1.2, 0.25), (1.2, -0.7), color="ink", width=0.5)
        for x in (0.8, 1.45):
            block(c, x, -1.5, 0.15, 0.9, fill="muted", k=0.6)
        c.rounded_rect(1.0, -0.95, 1.4, -0.75, 0.05, color="accent", width=1.4)
        if mode == "weigh":
            c.arrow((-1.2, -1.1), (-1.2, -1.75), width=1.0, label="mg", pos="right")
            c.arrow((1.2, -0.95), (1.2, -0.35), color="accent", width=1.0, label=r"F = BLI", pos="above right")
            c.label((1.2, -0.85), "I", pos="center", size="footnotesize")
            c.caption = "weighing mode"
        else:
            c.arrow((1.2, -1.0), (1.2, -1.6), color="accent", width=1.0, label="v", pos="right")
            c.label((1.62, -0.85), "U = BLv", pos="right")
            c.caption = "moving mode"
