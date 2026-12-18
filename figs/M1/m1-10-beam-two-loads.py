"""M1, Chapter 10, fig:beam-two-loads and ex:beam-two-loads. A uniform beam (6.0 m, 120 kg) on supports A and B at its
ends, a cart of 200 kg at 1.5 m from A and a person of 80 kg at 4.0 m. (a) The set-up. (b) The free-body diagram with
the forces to scale: F_A = 2.32 kN, F_B = 1.60 kN, and the weights 1.18 kN, 1.96 kN and 0.78 kN."""

from _m1_10 import BODY, G, NORMAL, WEIGHT, beam, force, person, pin

from phb.figlib import FULL, figure, style, tint

LB, MB = 6.0, 120.0
LOADS = [(1.5, 200.0), (4.0, 80.0)]          # position from A (m), mass (kg)
FB = (MB * LB / 2 + sum(x * m for x, m in LOADS)) * G / LB
FA = (MB + sum(m for _, m in LOADS)) * G - FB
assert abs(FB - 1602.3) < 0.1 and abs(FA - 2321.7) < 0.1
# the check about B
assert abs(-FA * LB + (MB * 3.0 + 200 * 4.5 + 80 * 2.0) * G) < 1e-6
S = 0.42      # units of the drawing for each metre
K = 0.00038   # units of the drawing for each newton

ALT = ("(a) A long beam rests on two supports, A at its left end and B at its right end. A cart stands on it a "
       "quarter of the way from A, and a person stands two thirds of the way along. (b) The free-body diagram of the "
       "beam: arrows up at A and B, the one at A longer, and three arrows down, the weight of the beam at its middle, "
       "the long arrow of the cart and the shorter arrow of the person.")


def cart(c, x, y):
    c.polygon([(x - 0.28, y + 0.08), (x + 0.28, y + 0.08), (x + 0.28, y + 0.36), (x - 0.28, y + 0.36)],
              fill=tint("ink", 0.8), color="ink", width=style.VECTOR)
    for dx in (-0.17, 0.17):
        c.circle((x + dx, y + 0.045), 0.045, color="ink", width=style.VECTOR, fill="white")


@figure("m1-10-beam-two-loads", size=(FULL, 1.9), alt=ALT)
def beam_loads(c):
    x1 = LB * S
    beam(c, 0.0, x1, 0.0, h=0.08, fill=BODY)
    pin(c, (0.0, -0.08), size=0.14)
    pin(c, (x1, -0.08), size=0.14)
    c.label((0.0, -0.08), "A", pos="left", gap=6)
    c.label((x1, -0.08), "B", pos="right", gap=6)
    cart(c, LOADS[0][0] * S, 0.0)
    person(c, (LOADS[1][0] * S, 0.0), h=0.62)
    c.text((x1 / 2, -0.75), "(a)", pos="center")
    # (b) the free-body diagram
    x0 = x1 + 0.8
    beam(c, x0, x0 + x1, 0.0, h=0.08, fill=tint("ink", 0.92))
    force(c, (x0, 0.0), (0, K * FA), "F_A", color=NORMAL, pos="right")
    force(c, (x0 + x1, 0.0), (0, K * FB), "F_B", color=NORMAL, pos="left")
    force(c, (x0 + x1 / 2, -0.08), (0, -K * MB * G), "m_b g", color=WEIGHT, pos="right")
    for (x, m), name in zip(LOADS, ("m_c g", "m_p g")):
        force(c, (x0 + x * S, -0.08), (0, -K * m * G), name, color=WEIGHT, pos="right")
    c.text((x0 + x1 / 2, -0.75), "(b)", pos="center")
