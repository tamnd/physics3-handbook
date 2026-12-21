"""F3, Chapter 4, fig:mul-lab-setup. The card of @lab:mul-cardboard: a hanging and a count of squares.

The card is a rectangle 24.0 cm by 18.0 cm with a half-disc notch of radius 8.0 cm cut out of the bottom edge, centred
at x = 10.0 cm, and holes A (1.0, 5.0), B (23.0, 5.0) and C (12.0, 17.0). By the half disc as a negative mass, its
area is 432 - 100.53 = 331.47 cm^2 and its centre of mass is (12.607, 10.700) cm (asserted). (a) The card hangs from
a pin through C with a plumb line from the same pin: the line from C to the centre of mass leans 5.5 degrees from the
y axis of the card (asserted), so the card is turned 5.5 degrees clockwise and the plumb line passes through the
centre of mass (accent dot, asserted on the line). (b) The card on squared paper of 1 cm: the 104 squares whose centres
lie inside the notch are grey, 16, 16, 16, 14, 14, 12, 10 and 6 in the rows from the bottom (counted here, asserted),
with the notch arc solid on top. The three plumb lines of the tables of the lab run from A to (24.0, 16.60), from B to
(0.0, 17.45) and from C to (12.95, 7.45) on the arc (within 0.02 cm, asserted); they cross in a small triangle round
the exact centre of mass (accent dot).
"""

import math

import numpy as np

from phb.figlib import FULL, FILL, figure, style, tint

W, H, R, XN = 24.0, 18.0, 8.0, 10.0              # the card and its notch (cm)
HOLES = {"A": (1.0, 5.0), "B": (23.0, 5.0), "C": (12.0, 17.0)}
MARKS = {"A": (24.0, 16.60), "B": (0.0, 17.45), "C": (12.95, 7.45)}

A_RECT, A_NOTCH = W * H, math.pi * R ** 2 / 2
Y_NOTCH = 4 * R / (3 * math.pi)
AREA = A_RECT - A_NOTCH
XCM = (A_RECT * W / 2 - A_NOTCH * XN) / AREA
YCM = (A_RECT * H / 2 - A_NOTCH * Y_NOTCH) / AREA
assert round(A_RECT) == 432 and round(A_NOTCH, 2) == 100.53 and round(AREA, 2) == 331.47
assert round(Y_NOTCH, 3) == 3.395 and round(XCM, 3) == 12.607 and round(YCM, 3) == 10.700
TILT = math.degrees(math.atan2(XCM - HOLES["C"][0], HOLES["C"][1] - YCM))
assert round(TILT, 1) == 5.5

CX, CY = np.meshgrid(np.arange(0.5, W, 1.0), np.arange(0.5, H, 1.0))
IN = (CX - XN) ** 2 + CY ** 2 < R ** 2
ROWS = IN.sum(axis=1)
assert IN.sum() == 104 and list(ROWS[:8]) == [16, 16, 16, 14, 14, 12, 10, 6] and ROWS[8:].sum() == 0
assert np.allclose(CX[IN].mean(), XN)
assert abs(math.hypot(MARKS["C"][0] - XN, MARKS["C"][1]) - R) < 0.02

CARD = tint("ink", 0.88)
NOTCH = tint("ink", 0.62)

ALT = ("Two drawings of a card with a round notch. (a) The card hangs from a pin through the hole C near the middle "
       "of its top edge, turned a little clockwise, so that its right side hangs lower than its left. A thin plumb "
       "line with a small bob hangs straight down from the same pin, across the card and through the notch; it "
       "passes through the centre of mass of the card, an accent dot. (b) The card lies flat on squared paper with "
       "1 centimetre squares: a rectangle 24 by 18 centimetres with a half disc of radius 8 centimetres cut out of "
       "its bottom edge. The 104 squares whose centres lie inside the notch are grey, under the solid arc of the "
       "notch. Three thin lines run across the card from the holes A and B near the bottom corners and from the hole "
       "C at the top; they cross in a small triangle round the centre of mass, an accent dot a little right of and "
       "above the middle of the card.")


def outline() -> np.ndarray:
    """The edge of the card, in card coordinates (cm)."""
    t = np.radians(np.linspace(180, 0, 91))
    arc = np.stack([XN + R * np.cos(t), R * np.sin(t)], axis=1)
    return np.vstack([[(0, 0)], arc, [(W, 0), (W, H), (0, H)]])


def hole(c, p):
    c.circle(p, 0.3, color="ink", width=style.CONSTR, fill="white")


@figure("f3-04-lab-setup", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def setup(a, b):
    # (a) turned clockwise by TILT about C, with C at the origin
    t = math.radians(TILT)
    rot = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])

    def turn(p):
        return (np.asarray(p, float) - HOLES["C"]) @ rot.T

    cm = turn((XCM, YCM))
    assert abs(cm[0]) < 1e-9 and cm[1] < 0             # the centre of mass is straight below the pin
    a.polygon(turn(outline()), fill=CARD, width=style.VECTOR)
    for k in ("A", "B"):
        hole(a, turn(HOLES[k]))
    bob = -19.0
    a.segment((0, 0), (0, bob), color="ink", width=style.CONSTR)
    a.path([(0, bob), (-0.45, bob - 0.5), (0, bob - 1.4), (0.45, bob - 0.5)], color="ink", width=style.CONSTR,
           closed=True, fill="ink")
    a.point((0, 0), r=2.0)
    a.label((0, 0), "\\mathrm{C}", pos="above left", gap=3)
    a.text((0.2, 0.3), "pin", pos="above right", gap=2)
    a.point(cm, color="accent", r=2.0)
    a.text((0.6, bob - 0.4), "plumb line", pos="right", gap=2)
    a.caption = "hanging from C"

    # (b) flat on squared paper
    for x, y in zip(CX[IN], CY[IN], strict=True):
        b.path([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], color=None,
               closed=True, fill=NOTCH, layer=FILL)
    for v in range(int(W) + 1):
        b.path([(v, 0), (v, H)], color="muted", width=style.GRID, layer=FILL)
    for v in range(int(H) + 1):
        b.path([(0, v), (W, v)], color="muted", width=style.GRID, layer=FILL)
    b.polygon(outline(), width=style.VECTOR)
    for k, p in HOLES.items():
        b.segment(p, MARKS[k], color="ink", width=style.CONSTR)
        hole(b, p)
    b.label(HOLES["A"], "\\mathrm{A}", pos="below right", gap=4)
    b.label(HOLES["B"], "\\mathrm{B}", pos="below left", gap=4)
    b.label(HOLES["C"], "\\mathrm{C}", pos="left", gap=4)
    b.point((XCM, YCM), color="accent", r=2.0)
    b.caption = "on squared paper"
