"""F3, Chapter 14, fig:fsr-lab-setup. The set-up of @lab:fsr-square-wave, seen from above, in units of 10 cm.

Two phones of 15 cm by 7 cm lie flat on a folded towel, their bottom edges 10 cm apart and facing each other. Phone A
(left) plays the square wave of 200 Hz from the tone generator of phyphox; its speaker is in its bottom edge. Phone B
(right) runs the audio spectrum of phyphox; its microphone is in its bottom edge. The screens show a small square wave
and a small line spectrum. Asserted: the gap is 10 cm and each phone is 15 cm long.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

L, W, GAP = 1.5, 0.7, 1.0          # a phone and the gap, in units of 10 cm
AX0, AX1 = -L, 0.0                 # phone A, its speaker at x = 0
BX0, BX1 = GAP, GAP + L            # phone B, its microphone at x = GAP
assert abs((BX0 - AX1) * 10 - 10) < 1e-12 and abs(L * 10 - 15) < 1e-12

ALT = ("A drawing from above. A folded towel lies on a table. On it, two phones lie flat, end to end, with a gap of "
       "10 centimetres between their bottom edges. The left phone, A, plays a square wave of 200 hertz: its screen "
       "shows a small square wave, and curved lines spread from the speaker in its bottom edge towards the right "
       "phone. The right phone, B, shows a spectrum with tall and short lines on its screen; its microphone is in "
       "the bottom edge that faces phone A.")


def phone(c, x0, x1, screen):
    c.rounded_rect(x0, 0.0, x1, W, 0.08, fill=tint("ink", 0.85), color="ink", width=style.VECTOR)
    c.rounded_rect(x0 + 0.12, 0.07, x1 - 0.12, W - 0.07, 0.03, fill="white", color="muted", width=style.CONSTR)
    screen(x0 + 0.2, x1 - 0.2)


def square_screen(c):
    def draw(u0, u1):
        xs = np.linspace(u0, u1, 5)
        pts = []
        for i in range(4):
            y = 0.48 if i % 2 == 0 else 0.22
            pts += [(xs[i], y), (xs[i + 1], y)]
        c.path(pts, color="accent", width=style.CTRL)
    return draw


def spectrum_screen(c):
    def draw(u0, u1):
        c.path([(u0, 0.15), (u1, 0.15)], color="muted", width=style.CONSTR)
        for k, h in enumerate((0.11, 0.35, 0.02, 0.26, 0.01, 0.16, 0.01, 0.12)):
            x = u0 + 0.08 + k * (u1 - u0 - 0.16) / 7
            c.path([(x, 0.15), (x, 0.15 + h)], color="ink", width=style.VECTOR)
    return draw


@figure("f3-14-lab-setup", size=(WIDE, 1.5), alt=ALT)
def lab_setup(c):
    c.region([(-1.85, -0.35), (2.75, -0.35), (2.75, 1.3), (-1.85, 1.3)], color="muted", k=0.85, edge="muted",
             width=style.CONSTR)
    phone(c, AX0, AX1, square_screen(c))
    phone(c, BX0, BX1, spectrum_screen(c))
    for r in (0.18, 0.32, 0.46):
        c.arc((AX1, W / 2), r, -35, 35, color="accent", width=style.CTRL)
    c.point((AX1, W / 2), color="accent", r=1.6)
    c.point((BX0, W / 2), color="ink", r=1.6)
    c.text((AX1 - 0.05, -0.12), "speaker", pos="below left")
    c.text((BX0 + 0.05, -0.12), "microphone", pos="below right")
    c.path([(AX1, W / 2), (AX1 - 0.02, -0.1)], color="muted", width=style.CONSTR)
    c.path([(BX0, W / 2), (BX0 + 0.02, -0.1)], color="muted", width=style.CONSTR)
    c.arrow((AX1, 0.95), (BX0, 0.95), color="ink", width=style.CTRL, both=True)
    c.label(((AX1 + BX0) / 2, 0.95), r"10\ \mathrm{cm}", pos="above", gap=2)
    c.text(((AX0 + AX1) / 2, W + 0.05), "A: square wave, 200 Hz", pos="above")
    c.text(((BX0 + BX1) / 2, W + 0.05), "B: audio spectrum", pos="above")
    c.text((2.7, -0.3), "towel", pos="above left", color="mutedtext")
