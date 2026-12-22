"""F3, Chapter 9, fig:crv-lab-setup. The three positions of the phone in lab:crv-field-here.

(a) From above, with north up: the phone face up with its top to magnetic north (position A) and turned half a turn
about the vertical, top to the south (position B), each with its axes x (right of the screen) and y (up the screen);
the arrow H is the horizontal part of the field, to magnetic north. (b) From the side, looking west, with north to
the right: the field B of Hanoi dips below the horizontal by I = 31.93 degrees (the value of the model at 2027.0,
asserted from data/F3/wmm2025), with its parts H and Z drawn to scale; the phone face up (A), with z up, and face
down with the top still north (C), with z down. The thick edge of each phone is its screen.
"""

import math

from _f3_09 import inclination, wmm, wmm_field

from phb.figlib import FULL, figure, style

X, Y, Z = wmm_field(*wmm(2027.0), 21.0285, 105.8542)
I_DEG = inclination(X, Y, Z)
assert round(I_DEG, 2) == 31.93
IR = math.radians(I_DEG)

ALT = ("(a) Two phones seen from above, with north up. Phone A lies face up with its top to the north; its axis x "
       "points right and its axis y up the screen, to the north. Phone B lies face up turned half a turn, so its y "
       "axis points south and its x axis west. A long arrow H beside them points north. (b) A side view, looking "
       "west, with north to the right. The field B points north and down, 32 degrees below the horizontal, with "
       "its horizontal part H to the north and its down part Z. On the left a phone lies face up, A, with its z "
       "axis up; on the right a phone lies face down, C, with its z axis down.")


def phone_top(c, x, y, up):
    """A phone face up seen from above, its top toward up = +1 (north) or -1 (south), with its x and y axes."""
    c.rounded_rect(x - 0.32, y - 0.62, x + 0.32, y + 0.62, 0.08, color="ink", width=style.VECTOR)
    c.segment((x - 0.1, y + 0.52 * up), (x + 0.1, y + 0.52 * up), color="ink", width=style.CTRL)
    c.arrow((x, y), (x + 0.5 * up, y), color="ink", width=style.CTRL)
    c.arrow((x, y), (x, y + 0.36 * up), color="ink", width=style.CTRL)
    c.label((x + 0.5 * up, y), "x", pos="below", gap=2)
    c.label((x, y + 0.36 * up), "y", pos="right", gap=2)


def phone_side(c, x, y, face):
    """A phone seen from the side, top to the right, face = +1 (screen up) or -1 (screen down), with its z axis."""
    c.polygon([(x - 0.45, y - 0.05), (x + 0.45, y - 0.05), (x + 0.45, y + 0.05), (x - 0.45, y + 0.05)], color="ink",
              width=style.CTRL)
    c.segment((x - 0.45, y + 0.05 * face), (x + 0.45, y + 0.05 * face), color="ink", width=2.0)
    c.arrow((x, y), (x, y + 0.55 * face), color="ink", width=style.CTRL)
    c.label((x, y + 0.55 * face), "z", pos="right", gap=2)


@figure("f3-09-lab-setup", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def lab_setup(a, b):
    a.view(-1.6, 1.6, -0.95, 0.95)
    phone_top(a, -0.75, 0.0, 1)
    phone_top(a, 0.75, 0.0, -1)
    a.text((-0.75, -0.62), "A", pos="below", gap=3)
    a.text((0.75, -0.62), "B", pos="below", gap=3)
    a.arrow((-1.5, -0.6), (-1.5, 0.75), color="accent", width=style.CURVE)
    a.label((-1.5, 0.75), "H", pos="right", color="accent", gap=2)
    a.caption = "from above, north up"

    b.view(-1.7, 1.7, -0.95, 0.95)
    o, L = (-0.6, 0.75), 1.25
    tip = (o[0] + L * math.cos(IR), o[1] - L * math.sin(IR))
    b.segment(o, (o[0] + L, o[1]), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow(o, (tip[0], o[1]), color="ink", width=style.CTRL)
    b.arrow((tip[0], o[1]), tip, color="ink", width=style.CTRL)
    b.arrow(o, tip, color="accent", width=style.CURVE)
    b.label(tip, "\\mathbf{B}", pos="below", color="accent", gap=2)
    b.label((o[0] + 0.5 * L * math.cos(IR), o[1]), "H", pos="above", gap=2)
    b.label((tip[0], o[1] - 0.5 * L * math.sin(IR)), "Z", pos="right", gap=2)
    b.arc(o, 0.42, -I_DEG, 0.0, color="ink", width=style.CONSTR)
    b.label((o[0] + 0.52 * math.cos(IR / 2), o[1] - 0.52 * math.sin(IR / 2)), "I", pos="right", gap=1)
    phone_side(b, -1.15, -0.5, 1)
    phone_side(b, 1.05, 0.25, -1)
    b.text((-1.15, -0.55), "A", pos="below", gap=3)
    b.text((1.05, 0.3), "C", pos="above", gap=3)
    b.caption = "from the side, north to the right"
