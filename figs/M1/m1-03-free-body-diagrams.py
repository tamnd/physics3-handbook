"""M1, Chapter 3, fig:fbd-method, fig:fbd-block-on-table, fig:connected-blocks, fig:atwood-machine,
fig:atwood-a-vs-mass-ratio. The figures of section 3.5, free-body diagrams and systems."""

from __future__ import annotations

import numpy as np
from _m1_03 import (ATWOOD_PAIRS, BLOCK_A, BLOCK_F, BLOCK_M1, BLOCK_M2, BLOCK_P, G, atwood, block, fbd, ground,
                    Frame, pulley, rope)

from phb.figlib import FULL, WIDE, figure, style, tint

ALT_METHOD = ("Five small panels for the five steps of a free-body diagram of a block pulled along a table by a "
              "string.")
ALT_BLOCK = ("A correct free-body diagram of a block pulled along a table, and a wrong one with two extra arrows "
             "crossed out.")
ALT_CONNECTED = ("Two blocks of 3 and 1 kilograms pushed together by a hand with 8 newtons, and the free-body "
                 "diagram of each block.")
ALT_ATWOOD = ("An Atwood machine with masses of 1.0 and 1.2 kilograms, the free-body diagrams of the two masses, "
              "and the tension between the two weights for three pairs of masses.")
ALT_RATIO = ("The acceleration over g and the tension over m1 g of an Atwood machine against the mass ratio, from "
             "1 to 10.")

# The block of the method: 2.0 kg, string 10 N, friction 4.0 N.
M_BLOCK, T_BLOCK, F_BLOCK = 2.0, 10.0, 4.0
assert abs((T_BLOCK - F_BLOCK) / M_BLOCK - 3.0) < 1e-12


def _block_scene(c):
    ground(c, -1.2, 1.9, 0)
    block(c, -0.5, 0, 1.0, 0.6, fill="muted")
    rope(c, (0.5, 0.3), (1.6, 0.3))
    c.arrow((1.6, 0.3), (1.85, 0.3), width=0.8)


def _block_forces(scale: float = 0.05):
    fg = M_BLOCK * G
    return [((0, -scale * fg), r"\mathbf{F}_g", "right"), ((0, scale * fg), r"\mathbf{F}_N", "right"),
            ((scale * T_BLOCK * 1.6, 0), r"\mathbf{F}_T", "above"), ((-scale * F_BLOCK * 1.6, 0), r"\mathbf{F}_f",
                                                                  "above")]


@figure("m1-03-fbd-method", size=(FULL, 1.7), panels=5, share=False, alt=ALT_METHOD)
def fbd_method(p1, p2, p3, p4, p5):
    """M1, Chapter 3, fig:fbd-method. The five steps for a block of 2.0 kg, a string with 10 N and a friction of
    4.0 N. The horizontal forces are drawn 1.6 times larger than the vertical ones."""
    _block_scene(p1)
    p1.rounded_rect(-0.65, -0.12, 0.65, 0.75, 0.12, color="ink", width=0.6, dash="dashed")
    p1.view(-1.2, 1.9, -1.1, 1.1)
    p1.caption = "the body"
    block(p2, -0.5, 0, 1.0, 0.6, fill="muted")
    p2.rounded_rect(-0.65, -0.12, 0.65, 0.75, 0.12, color="ink", width=0.6, dash="dashed")
    p2.point((0.5, 0.3), color="series1", r=2.4)
    p2.point((0.0, 0.0), color="series1", r=2.4)
    p2.text((0.75, 0.3), "string", pos="right", size="footnotesize", color="series1")
    p2.text((0.0, -0.2), "table", pos="below", size="footnotesize", color="series1")
    p2.view(-1.2, 1.9, -1.1, 1.1)
    p2.caption = "the contacts"
    fbd(p3, (0, 0), _block_forces())
    p3.view(-1.2, 1.2, -1.1, 1.1)
    p3.caption = "the forces"
    p4.arrow((-1.15, -0.9), (-0.55, -0.9), color="muted", width=0.6, label="x", pos="right")
    p4.arrow((-1.15, -0.9), (-1.15, -0.3), color="muted", width=0.6, label="y", pos="above")
    fbd(p4, (0, 0), _block_forces())
    p4.view(-1.2, 1.2, -1.1, 1.1)
    p4.caption = "the axes"
    p5.label((0, 0.35), r"x:\ F_T - F_f = ma", pos="center")
    p5.label((0, -0.35), r"y:\ F_N - F_g = 0", pos="center")
    p5.view(-1.2, 1.2, -1.1, 1.1)
    p5.caption = "the law"


@figure("m1-03-fbd-block-on-table", size=(WIDE, 2.2), panels=2, alt=ALT_BLOCK)
def fbd_block_on_table(a, b):
    """M1, Chapter 3, fig:fbd-block-on-table. The same block as fig:fbd-method; T - f = 6.0 N, a = 3.0 m/s^2."""
    fbd(a, (0, 0), _block_forces())
    a.label((0.8, 0), r"10\ \text{N}", pos="below", size="footnotesize")
    a.label((-0.32, 0), r"4.0\ \text{N}", pos="below", size="footnotesize")
    a.view(-1.6, 1.6, -1.2, 1.2)
    a.caption = "correct"
    fbd(b, (0, 0), _block_forces())
    b.arrow((0, 0.12), (0.9, 0.75), color="series5", width=1.0, dash="dashed", label=r"m\mathbf{a}", pos="right")
    b.arrow((0, -0.12), (1.0, -0.6), color="series5", width=1.0, dash="dashed")
    b.text((1.2, -0.62), "force of motion", pos="below", color="series5", size="footnotesize")
    for (x, y) in ((0.55, 0.5), (0.6, -0.4)):
        b.segment((x - 0.12, y - 0.12), (x + 0.12, y + 0.12), color="series5", width=1.4)
        b.segment((x - 0.12, y + 0.12), (x + 0.12, y - 0.12), color="series5", width=1.4)
    b.view(-1.0, 2.2, -1.2, 1.2)
    b.caption = "two errors"


@figure("m1-03-connected-blocks", size=(FULL, 2.0), panels=3, ratios=(1.6, 1, 1), share=False, alt=ALT_CONNECTED)
def connected_blocks(a, b, c):
    """M1, Chapter 3, fig:connected-blocks. 3.0 kg and 1.0 kg, F = 8.0 N: a = 2.0 m/s^2, F_c = 2.0 N. The vertical
    forces use 0.02 drawing units per newton and the horizontal forces 0.12; panel (c) is drawn at twice the scale of
    panel (b)."""
    assert abs(BLOCK_F - BLOCK_P - BLOCK_M1 * BLOCK_A) < 1e-12
    ground(a, -1.2, 2.4, 0)
    block(a, 0.0, 0, 1.2, 0.8, r"1", fill="muted")
    block(a, 1.2, 0, 0.6, 0.5, r"2", fill="muted")
    a.arrow((-1.0, 0.4), (0.0, 0.4), width=1.1, label=r"\mathbf{F}", pos="above", at=0.4)
    a.label((0.6, -0.3), r"3.0\ \text{kg}", pos="center", size="footnotesize")
    a.label((1.5, -0.3), r"1.0\ \text{kg}", pos="center", size="footnotesize")
    a.arrow((0.4, 1.15), (1.2, 1.15), color="muted", width=0.8, label=r"\mathbf{a}", pos="right")
    a.view(-1.2, 2.4, -0.6, 1.4)
    a.caption = "set-up"
    sv, sh = 0.02, 0.12
    w1, w2 = BLOCK_M1 * G, BLOCK_M2 * G
    fbd(b, (0, 0), [((0, -sv * w1), r"\mathbf{F}_{g1}", "right"), ((0, sv * w1), r"\mathbf{F}_{N1}", "right"),
                    ((sh * BLOCK_F, 0), r"\mathbf{F}", "above"),
                    ((-sh * BLOCK_P, 0), r"-\mathbf{F}_\text{c}", "above", "series1")])
    b.label((sh * BLOCK_F, 0), r"8.0\ \text{N}", pos="below", size="footnotesize")
    b.label((-sh * BLOCK_P - 0.12, 0), r"2.0\ \text{N}", pos="below", size="footnotesize")
    b.view(-0.8, 1.4, -0.85, 0.85)
    b.caption = "block 1"
    fbd(c, (0, 0), [((0, -sv * w2), r"\mathbf{F}_{g2}", "left"), ((0, sv * w2), r"\mathbf{F}_{N2}", "left"),
                    ((sh * BLOCK_P, 0), r"\mathbf{F}_\text{c}", "above", "series1")])
    c.label((sh * BLOCK_P, 0), r"2.0\ \text{N}", pos="below", size="footnotesize")
    c.view(-0.4, 0.7, -0.425, 0.425)
    c.caption = "block 2"


@figure("m1-03-atwood-machine", size=(FULL, 2.6), panels=3, ratios=(1, 1, 1.3), share=False, alt=ALT_ATWOOD)
def atwood_machine(a, b, c):
    """M1, Chapter 3, fig:atwood-machine. 1.0 kg and 1.2 kg: a = 0.892 m/s^2, T = 10.70 N; panel (c) for the
    three pairs of ATWOOD_PAIRS, 0.05 drawing units per newton."""
    m1, m2 = ATWOOD_PAIRS[0]
    acc, ten = atwood(m1, m2)
    # (a) the machine
    a.segment((-1.0, 3.0), (1.0, 3.0), color="ink", width=0.8)
    for x in np.arange(-0.9, 1.0, 0.2):
        a.segment((x, 3.0), (x + 0.12, 3.12), color="muted", width=0.4)
    a.segment((0, 3.0), (0, 2.5), color="ink", width=0.8)
    pulley(a, (0, 2.5), r=0.35)
    rope(a, (-0.35, 2.5), (-0.35, 1.2))
    rope(a, (0.35, 2.5), (0.35, 0.8))
    block(a, -0.65, 0.7, 0.6, 0.5, r"m_1")
    block(a, 0.05, 0.2, 0.6, 0.6, r"m_2")
    a.arrow((-0.85, 0.8), (-0.85, 1.4), color="accent", width=1.0, label=r"\mathbf{a}", pos="left")
    a.arrow((0.85, 0.8), (0.85, 0.2), color="accent", width=1.0, label=r"\mathbf{a}", pos="right")
    a.label((-0.35, 0.5), r"1.0\ \text{kg}", pos="center", size="footnotesize")
    a.label((0.35, -0.05), r"1.2\ \text{kg}", pos="center", size="footnotesize")
    a.view(-1.3, 1.3, -0.3, 3.2)
    a.caption = "the machine"
    # (b) the two free-body diagrams, 0.08 drawing units per newton
    s = 0.08
    # the labels of the left diagram stand on its left and those of the right diagram on its right, each value
    # beside the shaft next to its symbol, so that no label sits in the gap between the two diagrams
    fbd(b, (-0.5, 1.4), [((0, s * ten), r"\mathbf{F}_T", "left"), ((0, -s * m1 * G), r"m_1\mathbf{g}", "left")])
    fbd(b, (0.5, 1.4), [((0, s * ten), r"\mathbf{F}_T", "right"), ((0, -s * m2 * G), r"m_2\mathbf{g}", "right")])
    b.label((-0.55, 1.4 + s * ten - 0.4), r"10.70\ \text{N}", pos="left", size="footnotesize")
    b.label((0.55, 1.4 + s * ten - 0.4), r"10.70\ \text{N}", pos="right", size="footnotesize")
    b.label((-0.55, 1.4 - s * m1 * G + 0.4), r"9.81\ \text{N}", pos="left", size="footnotesize")
    b.label((0.55, 1.4 - s * m2 * G + 0.4), r"11.77\ \text{N}", pos="right", size="footnotesize")
    b.view(-1.65, 1.65, -0.3, 3.2)
    b.caption = "free-body diagrams"
    # (c) the tension between the two weights, for three pairs
    k = 0.07
    c.segment((0, 0), (0, 45 * k), color="ink", width=0.5)
    for f in (0, 10, 20, 30, 40):
        c.segment((-0.06, f * k), (0, f * k), color="ink", width=0.5)
        c.label((-0.06, f * k), str(f), pos="left", size="footnotesize")
    c.text((-0.1, 46 * k), "force (N)", pos="right", size="footnotesize")
    for i, (p, q) in enumerate(ATWOOD_PAIRS):
        x = 0.7 + 0.8 * i
        _, t = atwood(p, q)
        assert p * G < t < q * G
        c.segment((x, p * G * k), (x, q * G * k), color="muted", width=1.6)
        c.point((x, p * G * k), hollow=True, r=2.2)
        c.point((x, q * G * k), hollow=True, r=2.2)
        c.point((x, t * k), color="accent", r=2.4)
        c.label((x, -0.05), rf"{q:.1f}\ \text{{kg}}", pos="below", size="footnotesize")
    c.label((1.5, -0.55), r"m_2,\ \text{with}\ m_1 = 1.0\ \text{kg}", pos="center", size="footnotesize")
    c.point((1.0, 3.85), hollow=True, r=2.2)
    c.text((1.12, 3.85), "weights", pos="right", size="footnotesize")
    c.point((1.0, 3.5), color="accent", r=2.4)
    c.text((1.12, 3.5), "tension", pos="right", size="footnotesize")
    c.view(-0.5, 2.6, -0.8, 4.0)
    c.caption = "three pairs"


@figure("m1-03-atwood-a-vs-mass-ratio", size=(WIDE, 2.3), alt=ALT_RATIO)
def atwood_ratio(c):
    """M1, Chapter 3, fig:atwood-a-vs-mass-ratio. a/g = (r - 1)/(r + 1), T/(m1 g) = 2r/(r + 1), r = m2/m1."""
    r = np.linspace(1, 10, 300)
    for m1, m2 in ATWOOD_PAIRS:
        acc, ten = atwood(m1, m2)
        q = m2 / m1
        assert abs(acc / G - (q - 1) / (q + 1)) < 1e-12 and abs(ten / (m1 * G) - 2 * q / (q + 1)) < 1e-12
    f = Frame(c, (0, 10.4), (0, 2.2), (0, 0, 9.0, 4.0))
    f.axes(xlabel="m_2/m_1", ylabel="", xticks=range(1, 11), yticks=[0.5, 1.0, 1.5, 2.0], nd=1, zero="0")
    f.hline(1, color="muted", width=style.CONSTR, dash="dashed")
    f.hline(2, color="muted", width=style.CONSTR, dash="dashed")
    f.curve(r, (r - 1) / (r + 1), color="series1")
    f.curve(r, 2 * r / (r + 1), color="series2", dash="dashed")
    for m1, m2 in ATWOOD_PAIRS:
        q = m2 / m1
        f.mark(q, (q - 1) / (q + 1), color="series1")
        f.mark(q, 2 * q / (q + 1), color="series2")
    c.text(f(6.0, 0.72), r"acceleration $a/g$", pos="below right", color="series1")
    c.text(f(6.0, 1.72), r"tension $F_T/(m_1 g)$", pos="below right", color="series2")
