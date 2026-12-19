"""M1, Chapter 8, fig:atwood-heavy-pulley. Two blocks, 1.0 kg and 1.2 kg, hang on a light cord over a pulley that is a
uniform disc of 0.5 kg. The cord does not slip, so the pulley turns. (a) The set-up. (b) The free-body diagrams: each
block has its weight and the pull of its part of the cord; the pulley has the two pulls F_T1 and F_T2 on its rim
its weight and the force of the axle. F_T2 > F_T1, and the difference turns the pulley."""

from _m1_08 import G, dot, force, pulley

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A pulley on a fixed axle with a cord over it. A block m1 of 1.0 kg hangs on the left and a block m2 of 1.2 "
       "kg on the right; m2 goes down with the acceleration a and m1 goes up. (b) Free-body diagrams. Block m1: the "
       "pull F T1 up and the weight m1 g down. Block m2: the pull F T2 up and the weight m2 g down. The pulley: F T1 "
       "down on its left rim, F T2 down on its right rim, a longer arrow, its weight M g down at the centre, and the "
       "force of the axle up at the centre.")

M1, M2, MP = 1.0, 1.2, 0.5
A = (M2 - M1) * G / (M1 + M2 + MP / 2)
T1 = M1 * (G + A)
T2 = M2 * (G - A)
assert abs(A - 0.8008) < 1e-4 and abs(T1 - 10.611) < 1e-3 and abs(T2 - 10.811) < 1e-3
assert abs((T2 - T1) - 0.5 * MP * A) < 1e-12


@figure("m1-08-atwood-heavy-pulley", size=(WIDE, 2.8), alt=ALT)
def atwood(c):
    r = 0.5
    o = (0.0, 2.0)
    c.segment((-0.6, 2.95), (0.6, 2.95), color="ink", width=style.VECTOR)
    for k in range(6):
        x = -0.55 + 0.22 * k
        c.segment((x, 2.95), (x + 0.15, 3.1), color="muted", width=style.CONSTR)
    c.segment((0, 2.95), o, color="ink", width=style.CTRL)
    pulley(c, o, r)
    c.segment((-r, o[1]), (-r, 0.4), color="ink", width=style.CTRL)
    c.segment((r, o[1]), (r, -0.1), color="ink", width=style.CTRL)
    c.polygon([(-r - 0.25, 0.4), (-r + 0.25, 0.4), (-r + 0.25, -0.05), (-r - 0.25, -0.05)], fill=tint("muted", 0.8),
              color="ink", width=style.VECTOR)
    c.label((-r, 0.175), "m_1", pos="center")
    c.polygon([(r - 0.27, -0.1), (r + 0.27, -0.1), (r + 0.27, -0.6), (r - 0.27, -0.6)], fill=tint("muted", 0.6),
              color="ink", width=style.VECTOR)
    c.label((r, -0.35), "m_2", pos="center")
    c.arrow((-r - 0.5, -0.05), (-r - 0.5, 0.45), color="ink", width=style.CTRL, label="a", pos="left")
    c.arrow((r + 0.5, -0.1), (r + 0.5, -0.6), color="ink", width=style.CTRL, label="a", pos="right")
    c.text((-1.4, 3.1), "(a)", pos="right")
    s = 0.06      # drawing units per newton
    b1 = (2.2, 1.0)
    dot(c, b1)
    force(c, b1, (0, s * T1), r"\mathbf{F}_{T1}", pos="right")
    force(c, b1, (0, -s * M1 * G), r"m_1\mathbf{g}", pos="right")
    c.label(b1, "m_1", pos="left")
    po = (3.7, 2.2)
    pulley(c, po, r)
    force(c, (po[0] - r, po[1]), (0, -s * T1), r"\mathbf{F}_{T1}", pos="left")
    force(c, (po[0] + r, po[1]), (0, -s * T2), r"\mathbf{F}_{T2}", pos="right")
    force(c, po, (0, s * (T1 + T2 + MP * G)), r"\mathbf{F}_{\mathrm{axle}}", pos="right", color="ink")
    force(c, (po[0], po[1] - 0.08), (0, -s * MP * G), r"M\mathbf{g}", pos="right", color="ink")
    b2 = (5.2, 1.0)
    dot(c, b2)
    force(c, b2, (0, s * T2), r"\mathbf{F}_{T2}", pos="right")
    force(c, b2, (0, -s * M2 * G), r"m_2\mathbf{g}", pos="right")
    c.label(b2, "m_2", pos="left")
    c.text((1.8, 3.1), "(b)", pos="right")
