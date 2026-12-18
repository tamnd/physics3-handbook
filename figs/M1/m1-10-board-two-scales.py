"""M1, Chapter 10, fig:board-two-scales and ex:person-cg. A uniform board (2.00 m, 6.0 kg) rests on two bathroom
scales at its ends. A person of 70.0 kg and 1.75 m lies on it, soles over the foot scale. The scales read 37.3 kg (head)
and 38.7 kg (foot). (a) The set-up. (b) The free-body diagram of the board and the person, with the forces to scale:
F_h = 366 N, F_f = 380 N, m_b g = 58.9 N, m_p g = 687 N at x = 0.98 m from the soles."""

from _m1_10 import BODY, G, NORMAL, WEIGHT, beam, cg_mark, dim, force, ground

from phb.figlib import FULL, figure, style, tint

LB, MB, MP, HP = 2.00, 6.0, 70.0, 1.75
RH, RF = 37.3, 38.7                       # the readings, kg
X = (RH - MB / 2) / MP * LB               # the centre of gravity from the soles
assert abs(X - 0.98) < 0.005 and abs(RH + RF - (MB + MP)) < 1e-9
# the torques about the head end balance
assert abs(RF * LB - MB * LB / 2 - MP * (LB - X)) < 1e-9
S = 1.2      # units of the drawing for each metre
K = 0.0011   # units of the drawing for each newton

ALT = ("(a) A board rests on two bathroom scales, one under each end. A person lies on it on the back, head to the "
       "left, with the soles over the right scale. The left scale reads 37.3 kilograms and the right one 38.7 "
       "kilograms. (b) The board and the person as one body, with the forces to scale: two arrows up at the ends, F_h "
       "at the head end and F_f at the foot end, a short arrow m_b g down onto the middle from above, and a long arrow m_p g down at "
       "the distance x from the right end.")


def scale(c, x, y, reading):
    c.polygon([(x - 0.17, y - 0.12), (x + 0.17, y - 0.12), (x + 0.17, y), (x - 0.17, y)], fill=tint("ink", 0.9),
              color="ink", width=style.VECTOR)
    c.label((x, y - 0.24), reading, pos="below", size="footnotesize")


def lying(c, xs, y):
    """A person on the back on the top face y of the board, soles at xs (right), head to the left."""
    h = HP * S
    hip, neck = xs - 0.5 * h, xs - 0.82 * h
    skin = tint("ink", 0.75)
    c.polygon([(neck, y + 0.005), (hip, y + 0.005), (hip, y + 0.12), (neck, y + 0.12)], fill=skin, color="ink",
              width=style.VECTOR)
    c.polygon([(hip, y + 0.01), (xs - 0.03, y + 0.02), (xs - 0.03, y + 0.07), (hip, y + 0.1)], fill=skin,
              color="ink", width=style.VECTOR)
    c.polygon([(xs - 0.03, y + 0.02), (xs, y + 0.02), (xs, y + 0.15), (xs - 0.03, y + 0.15)], fill=skin, color="ink",
              width=style.VECTOR)
    c.circle((neck - 0.08, y + 0.075), 0.07, color="ink", width=style.VECTOR, fill=skin)


@figure("m1-10-board-two-scales", size=(FULL, 2.2), alt=ALT)
def board(c):
    x1 = LB * S
    ground(c, -0.2, x1 + 0.2, -0.12, step=0.2, depth=0.1)
    scale(c, 0.17, 0.0, "37.3\\,\\mathrm{kg}")
    scale(c, x1 - 0.17, 0.0, "38.7\\,\\mathrm{kg}")
    beam(c, 0.0, x1, 0.07, h=0.07, fill=BODY)
    lying(c, x1 - 0.03, 0.07)
    c.text((x1 / 2, -0.95), "(a)", pos="center")
    # (b) the free-body diagram
    x0 = x1 + 0.9
    beam(c, x0, x0 + x1, 0.0, h=0.07, fill=tint("ink", 0.92))
    force(c, (x0, 0.0), (0, K * RH * G), "F_h", color=NORMAL, pos="right")
    force(c, (x0 + x1, 0.0), (0, K * RF * G), "F_f", color=NORMAL, pos="left")
    force(c, (x0 + x1 / 2, 0.035 + K * MB * G), (0, -K * MB * G), "m_b g", color=WEIGHT, pos="right", at=0.0)
    xg = x0 + x1 - X * S
    force(c, (xg, -0.035), (0, -K * MP * G), "m_p g", color=WEIGHT, pos="left")
    cg_mark(c, (xg, -0.035), r=0.045)
    c.segment((x0 + x1, -0.07), (x0 + x1, -0.62), color="muted", width=style.CONSTR, dash="dotted")
    dim(c, (xg, -0.55), (x0 + x1, -0.55), "x", off=(0, 0), pos="below")
    c.text((x0 + x1 / 2, -0.95), "(b)", pos="center")
