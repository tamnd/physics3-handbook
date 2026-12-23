"""E3, Chapter 5, fig:pol-lab-setup. The set-up of the lab lab:pol-malus-phone, seen from the side and not to scale.
At the left the laptop: its base on the table and its screen upright (step 1), showing a white window; its light
leaves linear (a small double arrow on the beam). About 5 cm in front of the screen the phone faces it, with the
polarizer sheet taped over its light sensor (step 2). The back of the phone lies flat on an upright card with a
paper protractor; the card stands on a stack of books (step 3), drawn in front of the base of the laptop, beside it.
The inset shows the card seen face on: the phone turns about its sensor, which sits over the centre of the
protractor, and its long edge points to the angle theta on the scale (step 5). The inset draws theta = 30 degrees
from the zero line of the protractor, with marks every 15 degrees (the steps of step 5, 13 marks from 0 to 180,
asserted). The side view shows the phone at the same theta: its height on the page is the height of the turned phone
in the inset (asserted).
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05 import W, stroke, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

# the side view: x along the table, toward the phone, y up
SCREEN_X, SCREEN_T, SCREEN_TOP = 0.0, 0.08, 2.15
BASE_X1, BASE_T = 2.75, 0.09
BEAM_Y = 1.8                     # the height of the sensor and of the beam
PHONE_X, PHONE_T = 1.6, 0.08    # the front of the phone, faces the screen
BOOK_X0, BOOK_X1, BOOK_H, N_BOOKS = 1.3, 2.3, 0.2, 3
CARD_T, CARD_TOP = 0.04, 2.3
# the phone in the inset: length L, width B; its long edge runs through the centre (the sensor) and the phone
# reaches M beyond it at the top end
THETA = 30.0
L, B, M = 1.0, 0.48, 0.12
SH, SH_LO, SH_HI = 0.17, 0.12, 0.045    # the sheet: its side in the inset, its reach below and above the sensor
R_PRO = 0.62                      # the radius of the scale of the protractor
MARKS = list(range(0, 181, 15))
assert len(MARKS) == 13 and MARKS[-1] == 180
assert PHONE_X - SCREEN_T > 1.2  # the gap, about 5 cm, drawn wide (not to scale)


def phone_corners(o, theta):
    """The four corners of the phone on the card (inset), turned by theta about its sensor at o: the long edge runs
    from o - M d to o + L d along d, at theta below the zero line of the protractor, into the half circle of the
    scale, and the phone lies on the far side of that edge from the zero line."""
    o = np.asarray(o, float)
    d = unit(-theta)                 # along the long edge, toward the scale (the half circle below the zero line)
    n = unit(-theta - 90.0)          # across it, to the side of larger angles
    a, b = o - M * d, o + L * d
    return [a, b, b + B * n, a + B * n], d, n


# the height on the page of the turned phone, used in the side view
_pc, _, _ = phone_corners((0, 0), THETA)
_ys = [p[1] for p in _pc]
PH_TOP, PH_BOT = max(_ys), min(_ys)
assert PH_TOP > 0 > PH_BOT


ALT = ("A side view of the set-up, not to scale. At the left a laptop stands on a table with its screen upright and "
       "a white window on it. Its light goes to the right as a horizontal beam, with a small vertical double arrow: "
       "the light is linear. About 5 centimetres in front of the screen the phone faces it, with the polarizer sheet "
       "taped over its light sensor at the height of the beam. The back of the phone lies flat on an upright card "
       "with a protractor, and the card stands on a stack of three books. An inset at the right shows the card face "
       "on: a half circle of a protractor with marks every 15 degrees, and the outline of the phone turned about its "
       "sensor at the centre, so that its long edge makes the angle theta with the zero line of the protractor.")


def _books(c, x0, x1, n, h):
    for k in range(n):
        d = 0.05 * (-1) ** k
        c.polygon([(x0 + d, k * h), (x1 + d, k * h), (x1 + d, (k + 1) * h), (x0 + d, (k + 1) * h)], fill="white",
                  color="ink", width=style.CTRL)
    return n * h


@figure("e3-05-lab-setup", size=(W(1.0), 2.3), alt=ALT)
def lab_setup(c):
    # the table and the laptop: the base, then the upright screen with the white window on its face
    ph.ground(c, -0.55, 3.4, 0.0)
    c.polygon([(SCREEN_X, 0.0), (BASE_X1, 0.0), (BASE_X1, BASE_T), (SCREEN_X, BASE_T)], fill="muted!20", color="ink",
              width=style.CTRL)
    c.polygon([(SCREEN_X, BASE_T), (SCREEN_X + SCREEN_T, BASE_T), (SCREEN_X + SCREEN_T, SCREEN_TOP),
               (SCREEN_X, SCREEN_TOP)], fill="muted!20", color="ink", width=style.CTRL)
    xw = SCREEN_X + SCREEN_T
    y0, y1 = BASE_T + 0.25, SCREEN_TOP - 0.1
    c.polygon([(xw - 0.035, y0), (xw, y0), (xw, y1), (xw - 0.035, y1)], fill="white", color="ink", width=style.CTRL)
    # the books, beside the base and in front of it on the page, and the card on them
    top = _books(c, BOOK_X0, BOOK_X1, N_BOOKS, BOOK_H)
    assert top + 0.2 < BEAM_Y + PH_BOT                   # the phone is clear of the books
    xc = PHONE_X + PHONE_T
    c.polygon([(xc, top), (xc + CARD_T, top), (xc + CARD_T, CARD_TOP), (xc, CARD_TOP)], fill="white", color="ink",
              width=style.CTRL)
    # the phone at the angle THETA, its sensor at the beam, and the sheet over the sensor
    c.rounded_rect(PHONE_X, BEAM_Y + PH_BOT, xc, BEAM_Y + PH_TOP, 0.03, color="ink", width=style.VECTOR, fill="white")
    c.polygon([(PHONE_X - 0.04, BEAM_Y - SH_LO), (PHONE_X, BEAM_Y - SH_LO), (PHONE_X, BEAM_Y + SH_HI),
               (PHONE_X - 0.04, BEAM_Y + SH_HI)], fill="accent!60", color="accent", width=style.CTRL)
    assert BEAM_Y + PH_TOP < CARD_TOP and SH_HI < PH_TOP
    # the beam, linear light
    x_s = SCREEN_X + SCREEN_T
    c.arrow((x_s, BEAM_Y), (PHONE_X - 0.05, BEAM_Y), color="accent", width=style.VECTOR)
    stroke(c, (x_s + 0.32, BEAM_Y), (0.0, 0.17), color="accent", width=style.VECTOR)
    # about 5 cm, below the beam
    ph.dimension(c, (x_s, 1.52), (PHONE_X, 1.52), r"5\,\mathrm{cm}", offset=-1e-9)
    # the labels
    c.text((SCREEN_X, 1.24), "laptop screen", pos="left", gap=3.0)
    c.text((SCREEN_X, 1.0), "with a white window", pos="left", gap=3.0)
    c.text((BOOK_X1 + 0.05, 0.5 * top), "books", pos="right", gap=3.0)
    leader(c, (xc + CARD_T, 2.05), (2.0, 2.05), "card with protractor", pos="right")
    leader(c, (PHONE_X - 0.02, BEAM_Y + SH_HI), (1.05, 2.45), "sheet over the sensor", pos="above")
    leader(c, (PHONE_X, 0.98), (PHONE_X - 0.14, 0.98), "phone", pos="left")

    # the inset: the card face on, with the protractor and the turned phone
    o = np.array([5.1, 1.55])
    x0, x1, y0, y1 = 4.15, 6.1, 0.42, 2.12
    c.rounded_rect(x0, y0, x1, y1, 0.04, color="ink", width=style.CTRL, fill="white")
    c.arc(o, R_PRO, 180.0, 360.0, color="muted", width=style.CTRL)
    c.segment(o - (R_PRO + 0.12, 0.0), o + (R_PRO + 0.12, 0.0), color="muted", width=style.CTRL)
    for t in MARKS:
        u = unit(-t)
        c.segment(o + (R_PRO - 0.08) * u, o + R_PRO * u, color="muted", width=style.CTRL)
    pc, d, n = phone_corners(o, THETA)
    c.polygon(pc, fill=None, color="ink", width=style.VECTOR)
    h = 0.5 * SH
    c.polygon([o - h * d, o + h * d, o + h * d + SH * n, o - h * d + SH * n], fill="accent!40", color="accent",
              width=style.CTRL)
    c.point(o, None, r=1.6, color="ink")
    assert all(x0 + 0.05 < p[0] < x1 - 0.05 and y0 + 0.05 < p[1] < y1 - 0.05 for p in pc)
    c.angle(o, o + d, o + (1.0, 0.0), r"\theta", r=17.0)
    c.text(((x0 + x1) / 2, y1), "front view of the card", pos="above", gap=2.5)
    # theta is the angle of the long edge below the zero line, inside the scale
    assert abs(math.degrees(math.atan2(-d[1], d[0])) - THETA) < 1e-9
