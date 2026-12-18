"""M1, Chapter 3, fig:exr-two-forces, fig:exr-block-angle, fig:exr-lift-rope, fig:exr-three-blocks,
fig:exr-atwood-rider, fig:exr-chain-table, fig:exr-tow-rope. The figures of the problems."""

from __future__ import annotations

import math

import numpy as np
from _m1_03 import block, ground, pulley, rope

from phb.figlib import HALF, WIDE, figure, tint

ALT_TWO = "Top view of a body on a table with two forces: 6.0 newtons along x and 8.0 newtons at 60 degrees to x."
ALT_BLOCK = "A block on a level floor pulled by a rope at 30 degrees above the horizontal with a force of 20 newtons."
ALT_THREE = "Three blocks of 1, 2 and 3 kilograms in a row joined by two strings; 12 newtons pull the 3 kilogram block."
ALT_RIDER = "An Atwood machine with two masses of 1.0 kilogram, a rider of 0.10 kilogram on the right mass, and a ring below."
ALT_CHAIN = "A chain on a table with a length y over the edge, of total length L."
ALT_TOW = "A car tows a second car up a road at 10 degrees with a rope."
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


@figure("m1-03-exr-three-blocks", size=(WIDE, 1.2), alt=ALT_THREE)
def three_blocks(c):
    """M1, Chapter 3, fig:exr-three-blocks. 1.0, 2.0 and 3.0 kg; 12 N on the 3.0 kg block."""
    ground(c, -0.3, 5.6, 0)
    xs = [(0.0, 0.6, 0.45, r"1.0\ \text{kg}"), (1.3, 0.8, 0.6, r"2.0\ \text{kg}"), (2.8, 1.0, 0.75, r"3.0\ \text{kg}")]
    for x, w, h, lab in xs:
        block(c, x, 0, w, h)
        c.label((x + w / 2, h + 0.02), lab, pos="above", size="footnotesize")
    rope(c, (0.6, 0.22), (1.3, 0.22))
    rope(c, (2.1, 0.3), (2.8, 0.3))
    c.arrow((3.8, 0.37), (4.9, 0.37), width=1.0, label=r"12\ \text{N}", pos="right")


@figure("m1-03-exr-atwood-rider", size=(HALF, 2.6), alt=ALT_RIDER)
def atwood_rider(c):
    """M1, Chapter 3, fig:exr-atwood-rider. Two 1.0 kg masses, a 0.10 kg rider, a ring 0.40 m lower."""
    c.segment((-0.9, 3.0), (0.9, 3.0), color="ink", width=0.8)
    for x in np.arange(-0.8, 0.9, 0.2):
        c.segment((x, 3.0), (x + 0.12, 3.12), color="muted", width=0.4)
    c.segment((0, 3.0), (0, 2.6), color="ink", width=0.8)
    pulley(c, (0, 2.6), r=0.35)
    rope(c, (-0.35, 2.6), (-0.35, 1.0))
    rope(c, (0.35, 2.6), (0.35, 2.0))
    # the masses are narrower than the rider, so the ring lets the right mass pass and stops the rider
    block(c, -0.5, 0.5, 0.3, 0.5)
    c.label((-0.5, 0.75), r"1.0\ \text{kg}", pos="left", size="footnotesize")
    block(c, 0.2, 1.5, 0.3, 0.5)
    c.label((0.5, 1.75), r"1.0\ \text{kg}", pos="right", size="footnotesize")
    block(c, 0.0, 2.0, 0.7, 0.08, fill="muted", k=0.3)
    c.label((0.7, 2.04), r"0.10\ \text{kg}", pos="right", size="footnotesize")
    # the ring: two short bars with a gap wider than the mass and narrower than the rider
    c.segment((-0.1, 0.6), (0.17, 0.6), color="ink", width=2.0)
    c.segment((0.53, 0.6), (0.8, 0.6), color="ink", width=2.0)
    c.label((0.66, 0.6), r"\text{ring}", pos="below", size="footnotesize")
    c.arrow((1.35, 2.0), (1.35, 0.6), color="muted", width=0.6, both=True, label=r"0.40\ \text{m}", pos="right",
            at=0.5)


@figure("m1-03-exr-chain-table", size=(HALF + 0.4, 1.8), alt=ALT_CHAIN)
def chain_table(c):
    """M1, Chapter 3, fig:exr-chain-table. A chain of length L with y over the edge."""
    block(c, -2.4, -1.4, 2.4, 1.4, fill="muted", k=0.8)
    xs = np.arange(-1.9, -0.05, 0.15)
    c.points([(x, 0.05) for x in xs], r=1.6)
    ys = np.arange(-0.1, -1.0, -0.15)
    c.points([(0.08, y) for y in ys], r=1.6)
    c.arrow((0.5, 0.0), (0.5, -0.95), color="ink", width=0.6, both=True, label="y", pos="right", at=0.5)
    c.brace((-1.9, 0.25), (0.15, 0.25), label=r"L - y", size="footnotesize")


@figure("m1-03-exr-tow-rope", size=(WIDE, 1.7), alt=ALT_TOW)
def tow_rope(c):
    """M1, Chapter 3, fig:exr-tow-rope. A road at 10 degrees, the tow car in front and the car of 1.5 t behind."""
    th = np.radians(10)
    u = np.array([np.cos(th), np.sin(th)])
    n = np.array([-np.sin(th), np.cos(th)])
    c.segment((0, 0), tuple(5.5 * u), color="ink", width=0.8)
    c.segment((0, 0), (5.5 * np.cos(th), 0), color="muted", width=0.4, dash="dashed")
    c.angle((0, 0), (1.0, 0), tuple(u), r=45)
    c.label((1.25, 0.1), "10^\\circ", pos="center", size="footnotesize")
    c.view(-0.3, 5.6, -0.25, 2.1)

    def car(s, label):
        pts = [s * u, (s + 1.4) * u, (s + 1.4) * u + 0.45 * n, (s + 1.0) * u + 0.75 * n, (s + 0.3) * u + 0.75 * n,
               s * u + 0.45 * n]
        c.polygon([tuple(p + 0.1 * n) for p in pts], fill=tint("accent", 0.8), color="ink", width=0.8)
        for f in (0.3, 1.1):
            c.circle(tuple((s + f) * u + 0.1 * n), 0.1, color="ink", width=0.8, fill="white")
        c.label(tuple((s + 0.7) * u + 1.05 * n), label, pos="center", size="footnotesize")

    car(0.6, r"1.5\ \text{t}")
    car(3.4, r"\text{tow car}")
    rope(c, tuple(2.0 * u + 0.35 * n), tuple(3.4 * u + 0.35 * n))
