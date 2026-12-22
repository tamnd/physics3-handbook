"""T1, Chapter 3, fig:hwk-lab-setup. The tube of lab:hwk-shot-tube, not to scale.

(a) An upright tube, closed by two caps, with the steel shot in a heap at the bottom. Braces give its inner length L
on the left, and on the right the length l of the column of shot and the fall h = L - l above it. A curved arrow over
the top shows the turn, and a dashed arrow inside the tube the fall. (b) A foam cup full of shot with a lid of card.
A DS18B20 probe passes through the lid into the middle of the shot, and its cable runs to an Arduino.

The numbers of the lab: L = 1.00 m, 0.50 kg of shot of bulk density 4.7 g/cm^3 in a tube 5 cm wide fills
l = 5.4 cm, so h = 0.95 m. Asserted: l and h. Only tints of muted and series1 are used, no accent.
"""

import math

from phb.figlib import FULL, figure, style, tint

L, D, M, BULK = 1.00, 0.05, 0.50, 4700.0
ELL = M / BULK / (math.pi * D * D / 4)
assert round(100 * ELL, 1) == 5.4 and round(L - ELL, 2) == 0.95

SHOT = tint("muted", 0.35)
CAP = tint("muted", 0.6)
WALL = tint("series1", 0.85)
X0, X1, Y0, Y1 = 1.0, 1.3, 0.3, 2.3        # the inside of the tube
TOP = Y0 + 0.16                            # the top of the shot (drawn taller than to scale)
R = 0.026                                  # the radius of a ball in the drawing

ALT = ("A sketch in two panels. (a) A tall tube stands upright, closed by a cap at each end. Steel shot lies in a "
       "heap at the bottom. A brace on the left marks the inner length L of the tube. On the right, one brace marks "
       "the length l of the heap of shot, and another the height h from the top of the heap to the top cap. A curved "
       "arrow over the top of the tube says turn over, and a dashed arrow inside it points down. (b) A foam cup full "
       "of steel shot has a lid of card. A probe passes through the lid into the middle of the shot, and its cable "
       "leads to an Arduino board.")


def frame(c):
    # the same frame in both panels, so that they have the same scale
    c.point((0.0, 0.0), color="white", r=0.1)
    c.point((2.9, 2.75), color="white", r=0.1)


def balls(c, rows):
    """Rows of balls: each row is (y, x0, x1), filled from x0 to x1."""
    for y, x0, x1 in rows:
        n = int((x1 - x0) / (2.15 * R))
        for i in range(n):
            x = x0 + R + (x1 - x0 - 2 * R) * (i / (n - 1) if n > 1 else 0.5)
            c.circle((x, y), R, fill=SHOT, color="ink", width=style.CTRL)


@figure("t1-03-lab-setup", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    # (a) the tube: its wall, the two caps and the shot at the bottom
    frame(a)
    a.polygon([(X0 - 0.05, Y0), (X0, Y0), (X0, Y1), (X0 - 0.05, Y1)], fill=WALL, color="ink", width=style.CTRL)
    a.polygon([(X1, Y0), (X1 + 0.05, Y0), (X1 + 0.05, Y1), (X1, Y1)], fill=WALL, color="ink", width=style.CTRL)
    for y0, y1 in ((Y0 - 0.09, Y0), (Y1, Y1 + 0.09)):
        a.polygon([(X0 - 0.08, y0), (X1 + 0.08, y0), (X1 + 0.08, y1), (X0 - 0.08, y1)], fill=CAP, color="ink",
                  width=style.CTRL)
    balls(a, [(Y0 + R + 0.004 + 2 * R * 0.95 * k, X0, X1) for k in range(3)])
    a.arrow(((X0 + X1) / 2, Y1 - 0.25), ((X0 + X1) / 2, TOP + 0.3), color="muted", width=style.CURVE,
            dash="dashed")
    a.brace((X0 - 0.14, Y0), (X0 - 0.14, Y1), "L")
    a.brace((X1 + 0.14, Y1), (X1 + 0.14, TOP), "h")
    a.brace((X1 + 0.14, TOP), (X1 + 0.14, Y0), r"\ell")
    a.arc(((X0 + X1) / 2, (Y0 + Y1) / 2), 1.22, 62, 118, color="ink", width=style.CURVE, arrow="->")
    a.text(((X0 + X1) / 2, (Y0 + Y1) / 2 + 1.22), "turn over", pos="above", gap=3)
    a.text(((X0 + X1) / 2, Y0 - 0.09), "steel shot", pos="below", gap=3)
    a.caption = "the tube"

    # (b) the foam cup with the shot, the lid, the probe and its cable to the Arduino
    frame(b)
    cup = [(0.45, 0.3), (1.25, 0.3), (1.4, 1.4), (0.3, 1.4)]
    b.polygon(cup, fill="white", color="ink", width=style.CURVE)

    def side(y):
        return 0.45 - 0.15 * (y - 0.3) / 1.1 + 0.02, 1.25 + 0.15 * (y - 0.3) / 1.1 - 0.02

    rows = []
    y = 0.3 + R + 0.02
    while y < 1.15:
        rows.append((y, *side(y)))
        y += 2 * R * 0.95
    balls(b, rows)
    b.polygon([(0.24, 1.4), (1.46, 1.4), (1.46, 1.47), (0.24, 1.47)], fill=CAP, color="ink", width=style.CTRL)
    b.polygon([(0.82, 0.42), (0.88, 0.42), (0.88, 1.6), (0.82, 1.6)], fill=tint("muted", 0.7), color="ink",
              width=style.VECTOR)
    b.path([(0.85, 1.6), (0.85, 2.1), (1.8, 2.1)], color="ink", width=style.VECTOR)
    b.rounded_rect(1.8, 1.85, 2.75, 2.35, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    b.text((2.275, 2.1), "Arduino")
    b.text((0.85, 1.8), "DS18B20", pos="left", gap=5)
    b.text((0.85, 0.3), "foam cup", pos="below", gap=3)
    b.caption = "the reading"
