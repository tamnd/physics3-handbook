"""M1, Chapter 3, fig:magnet-and-nail, fig:third-law-pairs, fig:horse-and-cart, fig:walking-forces. The figures of
section 3.4, the third law."""

from __future__ import annotations

from _m1_03 import (CART_F, CART_M, HORSE_A, HORSE_M, HORSE_P, HORSE_T, MAGNET_GAP, MAGNET_MA, MAGNET_MB, block,
                    cart, fbd, ground, rope)

from phb.figlib import FULL, WIDE, figure, tint

ALT_MAGNET = ("Two carts on a level track, one with a magnet and one with a nail, with equal and opposite force "
              "arrows; below, the carts where they meet, one third of the gap from the magnet cart.")
ALT_PAIRS = ("A book on a table and the Earth with four force arrows in two colours: the two interaction pairs of "
             "the book on the table.")
ALT_HORSE = ("A horse pulls a cart; the free-body diagrams of the cart, the horse and the ground with the "
             "horizontal forces only.")
ALT_WALK = ("A walker with the force of the floor on the rear foot forward and up, and the force of the foot on "
            "the floor back and down.")


@figure("m1-03-magnet-and-nail", size=(WIDE, 2.6), panels=2, cols=1, alt=ALT_MAGNET)
def magnet_and_nail(a, b):
    """M1, Chapter 3, fig:magnet-and-nail. m_A = 0.60 kg, m_B = 0.30 kg, gap 0.30 m: A moves 0.10 m, B 0.20 m.
    10 drawing units per metre."""
    k = 10.0
    xa = MAGNET_GAP * MAGNET_MB / (MAGNET_MA + MAGNET_MB)   # the distance that A moves
    xb = MAGNET_GAP - xa
    assert abs(xa - 0.10) < 1e-12 and abs(xb - 0.20) < 1e-12
    w = 1.2
    a0, b0 = 0.0, w + k * MAGNET_GAP + 0.35   # left ends of the carts at the start; the gap is magnet to nail tip

    def carts(c, ax, bx, faint=False):
        fill, kk = ("muted", 0.9) if faint else ("accent", 0.8)
        cart(c, ax, 0, w=w, h=0.35, fill=fill, k=kk)
        cart(c, bx, 0, w=w, h=0.35, fill=fill, k=kk)
        # the magnet on the right end of A and the nail on the left end of B
        block(c, ax + w - 0.25, 0.53, 0.25, 0.3, fill="muted", k=0.3)
        c.segment((bx - 0.35, 0.68), (bx, 0.68), color="ink", width=1.2)
        c.segment((bx - 0.35, 0.6), (bx - 0.35, 0.76), color="ink", width=1.2)

    for c in (a, b):
        ground(c, -0.4, b0 + w + 0.4, 0)
    carts(a, a0, b0)
    a.label((a0 + w / 2, 0.36), r"\text{A}", pos="center")
    a.label((b0 + w / 2, 0.36), r"\text{B}", pos="center")
    a.arrow((a0 + w, 1.15), (a0 + w + 0.8, 1.15), color="accent", width=1.0, label=r"\mathbf{F}_\text{B on A}",
            pos="above", at=0.5)
    a.arrow((b0 - 0.35, 1.15), (b0 - 1.15, 1.15), color="accent", width=1.0, label=r"\mathbf{F}_\text{A on B}",
            pos="above", at=0.5)
    a.label((a0 + w / 2, -0.35), r"0.60\ \text{kg}", pos="center", size="footnotesize")
    a.label((b0 + w / 2, -0.35), r"0.30\ \text{kg}", pos="center", size="footnotesize")
    a.view(-0.4, b0 + w + 0.4, -0.6, 1.6)
    a.caption = "at the start"
    carts(b, a0 + k * xa, b0 - k * xb)
    for x in (a0 + w, b0 - 0.35):
        b.segment((x, 0.75), (x, 1.15), color="muted", width=0.5, dash="dashed")
    b.arrow((a0 + w, 1.0), (a0 + w + k * xa, 1.0), width=0.6, label=r"0.10\ \text{m}", pos="above", at=0.5)
    b.arrow((b0 - 0.35, 1.0), (b0 - 0.35 - k * xb, 1.0), width=0.6, label=r"0.20\ \text{m}", pos="above",
            at=0.5)
    b.view(-0.4, b0 + w + 0.4, -0.6, 1.6)
    b.caption = "where they meet"


@figure("m1-03-third-law-pairs", size=(WIDE, 2.6), alt=ALT_PAIRS)
def third_law_pairs(c):
    """M1, Chapter 3, fig:third-law-pairs. Pair 1 in series1, pair 2 in series2. Not to scale."""
    # the table on the floor, and the book on it
    ground(c, -2.0, 2.0, -1.5)
    block(c, -1.5, -0.12, 3.0, 0.12, fill="muted", k=0.7)
    for x in (-1.35, 1.25):
        block(c, x, -1.5, 0.1, 1.38, fill="muted", k=0.7)
    block(c, -0.6, 0.0, 1.2, 0.3, fill="muted", k=0.85)
    c.text((0.0, 0.15), "book", size="footnotesize")
    c.text((-0.85, -0.55), "table", size="footnotesize")
    # the Earth, at the side and not to scale
    e = (3.2, -0.8)
    c.circle(e, 0.6, color="ink", width=0.8, fill=tint("muted", 0.85))
    c.text((3.2, -1.65), "Earth", size="footnotesize")
    # pair 1: the Earth on the book and the book on the Earth
    c.arrow((-0.25, 0.15), (-0.25, -1.0), color="series1", width=1.1, label=r"\mathbf{F}_g", pos="left")
    c.arrow(e, (e[0], e[1] + 1.15), color="series1", width=1.1, label=r"-\mathbf{F}_g", pos="right")
    # pair 2: the table on the book and the book on the table
    c.arrow((0.25, 0.3), (0.25, 1.45), color="series2", width=1.1, label=r"\mathbf{F}_N", pos="right")
    c.arrow((0.75, 0.0), (0.75, -1.15), color="series2", width=1.1, label=r"-\mathbf{F}_N", pos="left")
    c.text((-1.9, 1.3), "pair 1: gravitational", pos="right", color="series1", size="footnotesize")
    c.text((-1.9, 0.95), "pair 2: contact", pos="right", color="series2", size="footnotesize")
    c.view(-2.0, 4.0, -1.9, 1.6)


@figure("m1-03-horse-and-cart", size=(FULL, 2.3), panels=4, ratios=(2.0, 1, 1, 1), share=False, alt=ALT_HORSE)
def horse_and_cart(a, b, c, d):
    """M1, Chapter 3, fig:horse-and-cart. Horse 500 kg, cart 300 kg, road friction 300 N, a = 0.50 m/s^2:
    T = 450 N, P = 700 N. The diagrams use 0.002 drawing units per newton."""
    assert abs(HORSE_T - CART_F - CART_M * HORSE_A) < 1e-9 and abs(HORSE_P - HORSE_T - HORSE_M * HORSE_A) < 1e-9
    # (a) the set-up: the cart on the left, the horse on the right
    ground(a, -0.2, 4.2, 0)
    cart(a, 0.0, 0, w=1.3, h=0.5, r=0.2, fill="muted", k=0.7)
    a.text((0.65, 0.65), "cart", size="footnotesize")
    rope(a, (1.3, 0.75), (2.35, 1.05))
    body = [(2.3, 0.95), (3.5, 0.95), (3.6, 1.45), (2.3, 1.45)]
    a.polygon(body, fill=tint("muted", 0.8), color="ink", width=0.8)
    a.polygon([(3.45, 1.35), (3.85, 1.95), (4.1, 1.85), (3.65, 1.2)], fill=tint("muted", 0.8), color="ink",
              width=0.8)
    for x in (2.45, 2.7, 3.15, 3.4):
        a.segment((x, 0.95), (x, 0.0), color="ink", width=1.0)
    a.text((2.9, 1.2), "horse", size="footnotesize")
    a.arrow((1.2, 2.0), (2.2, 2.0), color="ink", width=1.0, label=r"\mathbf{a}", pos="right")
    a.view(-0.2, 4.2, -0.3, 2.3)
    a.caption = "set-up"
    s = 0.002
    # (b) the cart
    fbd(b, (0, 0), [((s * HORSE_T, 0), r"\mathbf{F}_T", "above"), ((-s * CART_F, 0), r"\mathbf{F}_f", "above",
                                                                 "series1")])
    b.label((s * HORSE_T, 0), r"450\ \text{N}", pos="below", size="footnotesize")
    b.label((-s * CART_F, 0), r"300\ \text{N}", pos="below", size="footnotesize")
    b.view(-1.5, 1.5, -1.0, 1.0)
    b.caption = "cart"
    # (c) the horse
    fbd(c, (0, 0), [((-s * HORSE_T, 0), r"\mathbf{F}_T'", "above"), ((s * HORSE_P, 0), r"\mathbf{F}_\text{h}", "above",
                                                                   "series2")])
    c.label((-s * HORSE_T, 0), r"450\ \text{N}", pos="below", size="footnotesize")
    c.label((s * HORSE_P, 0), r"700\ \text{N}", pos="below", size="footnotesize")
    c.view(-1.5, 1.5, -1.0, 1.0)
    c.caption = "horse"
    # (d) the ground
    fbd(d, (0, 0), [((-s * HORSE_P, 0), r"-\mathbf{F}_\text{h}", "above", "series2"),
                    ((s * CART_F, 0), r"-\mathbf{F}_f", "above", "series1")])
    d.label((-s * HORSE_P, 0), r"700\ \text{N}", pos="below", size="footnotesize")
    d.label((s * CART_F, 0), r"300\ \text{N}", pos="below", size="footnotesize")
    d.view(-1.5, 1.5, -1.0, 1.0)
    d.caption = "ground"


@figure("m1-03-walking-forces", size=(WIDE, 2.5), alt=ALT_WALK)
def walking_forces(c):
    """M1, Chapter 3, fig:walking-forces. A walker of 70 kg at 1.0 m/s^2 pushes the Earth with 70 N; the Earth,
    5.97e24 kg, gets 1.2e-23 m/s^2."""
    a_earth = 70 * 1.0 / 5.97e24
    assert abs(a_earth - 1.17e-23) < 1e-25
    ground(c, -2.2, 1.8, 0)
    # the walker: head, body, arms and legs
    c.circle((0, 2.55), 0.2, color="ink", width=0.9, fill=tint("muted", 0.8))
    c.path([(0, 2.35), (0, 1.3)], color="ink", width=1.4)
    c.path([(0, 2.15), (-0.35, 1.7), (-0.45, 1.35)], color="ink", width=1.1)
    c.path([(0, 2.15), (0.35, 1.75), (0.5, 1.45)], color="ink", width=1.1)
    c.path([(0, 1.3), (-0.3, 0.7), (-0.75, 0.15), (-0.95, 0.0)], color="ink", width=1.4)
    c.path([(0, 1.3), (0.3, 0.7), (0.45, 0.05), (0.65, 0.05)], color="ink", width=1.4)
    c.arrow((0.4, 2.85), (1.2, 2.85), color="ink", width=1.0, label=r"\mathbf{a}", pos="right")
    # the pair at the rear foot
    foot = (-0.95, 0.0)
    c.arrow(foot, (foot[0] + 0.3, foot[1] + 1.1), color="series1", width=1.2, label=r"\mathbf{F}", pos="left")
    c.arrow(foot, (foot[0] - 0.3, foot[1] - 1.1), color="series1", width=1.2, label=r"-\mathbf{F}", pos="left")
    c.text((-0.92, 1.0), "floor on foot", pos="left", color="series1", size="footnotesize")
    c.text((-0.95, -0.65), "foot on floor", pos="right", color="series1", size="footnotesize")
    c.view(-2.6, 2.0, -1.2, 3.1)
