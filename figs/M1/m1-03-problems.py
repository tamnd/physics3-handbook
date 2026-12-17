"""M1, Chapter 3, fig:exr-two-forces, fig:exr-block-angle, fig:exr-lift-rope. The figures of the problems."""

from __future__ import annotations

import math

from _m1_03 import block, ground

from phb.figlib import HALF, WIDE, figure, tint

ALT_TWO = "Top view of a body on a table with two forces: 6.0 newtons along x and 8.0 newtons at 60 degrees to x."
ALT_BLOCK = "A block on a level floor pulled by a rope at 30 degrees above the horizontal with a force of 20 newtons."
ALT_LIFT = "A lift car hangs from a cable with a tension of 5.5 kilonewtons; inside, a person stands on a scale."


@figure("m1-03-exr-two-forces", size=(HALF + 0.6, 1.9), alt=ALT_TWO)
def two_forces(c):
    """M1, Chapter 3, fig:exr-two-forces. F1 = 6.0 N along x, F2 = 8.0 N at 60 degrees; 0.25 units per N."""
    k = 0.25
    c.segment((-0.6, 0), (2.0, 0), color="light", width=0.4)
    c.arrow((0, 0), (6.0 * k, 0), width=1.0, label=r"\mathbf{F}_1 = 6.0\ \text{N}", pos="below")
    tip = (8.0 * k * math.cos(math.radians(60)), 8.0 * k * math.sin(math.radians(60)))
    c.arrow((0, 0), tip, width=1.0, label=r"\mathbf{F}_2 = 8.0\ \text{N}", pos="right")
    c.angle((0, 0), (1, 0), tip, label="60^\\circ", r=28)
    c.rounded_rect(-0.25, -0.18, 0.25, 0.18, 0.05, color="ink", width=0.8, fill=tint("accent", 0.8))
    c.label((2.0, 0), "x", pos="right")


@figure("m1-03-exr-block-angle", size=(WIDE * 0.8, 1.5), alt=ALT_BLOCK)
def block_angle(c):
    """M1, Chapter 3, fig:exr-block-angle. A rope at 30 degrees pulls with 20 N."""
    ground(c, -0.3, 3.2, 0)
    block(c, 0.3, 0, 0.9, 0.6, r"5.0\ \text{kg}")
    p = (1.2, 0.3)
    q = (p[0] + 1.6 * math.cos(math.radians(30)), p[1] + 1.6 * math.sin(math.radians(30)))
    c.segment(p, q, color="ink", width=0.6)
    c.arrow(q, (q[0] + 0.35 * math.cos(math.radians(30)), q[1] + 0.35 * math.sin(math.radians(30))), width=1.0,
            label=r"20\ \text{N}", pos="right")
    c.helper(p, (p[0] + 1.4, p[1]))
    c.angle(p, (p[0] + 1.0, p[1]), q, label="30^\\circ", r=24)


@figure("m1-03-exr-lift-rope", size=(HALF, 2.6), alt=ALT_LIFT)
def lift_rope(c):
    """M1, Chapter 3, fig:exr-lift-rope. Car 440 kg, person 60 kg, cable 5.5 kN."""
    c.polygon([(0, 0), (1.4, 0), (1.4, 2.0), (0, 2.0)], color="ink", width=1.0)
    c.segment((0.7, 2.0), (0.7, 2.8), color="ink", width=0.8)
    c.arrow((0.7, 2.0), (0.7, 2.7), color="accent", width=1.0, label=r"F_T = 5.5\ \text{kN}", pos="right")
    block(c, 0.4, 0.0, 0.6, 0.1, fill="muted", k=0.6)
    c.circle((0.7, 1.45), 0.13, color="ink", width=0.8, fill=tint("accent", 0.8))
    c.polygon([(0.55, 0.1), (0.85, 0.1), (0.85, 1.27), (0.55, 1.27)], fill=tint("accent", 0.8), color="ink",
              width=0.8)
    c.label((0.7, 0.05), r"\text{scale}", pos="below")
    c.label((1.4, 1.0), r"440\ \text{kg}", pos="right")
    c.label((0.85, 0.8), r"60\ \text{kg}", pos="right", size="footnotesize")
