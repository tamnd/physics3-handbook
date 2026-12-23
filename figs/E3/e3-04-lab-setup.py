"""E3, Chapter 4, fig:opi-lab-setup (lab:opi-two-lens-telescope). The set-up seen from the side, not to scale (mm
along the board, the far wall moved in past a break of the axis).

The objective (f_o = 101.8 mm, 40 mm wide) stands at the zero of a ruler on a board, the eyepiece (f_e = 25.9 mm)
128 mm behind it: the wall at 25 m is imaged at s_i = 1/(1/f_o - 1/s_o) = 102.2 mm and s_i + f_e = 128.1 mm
(asserted). A beam from the middle of the wall fills the objective, meets near the focal point and leaves the
eyepiece parallel, D/|M| = 10 mm wide. For the second part a white card (dashed) at the exit pupil, 32 mm behind the
eyepiece, catches the small bright disc; the card is also shown from the front. The eye looks in from the right.
"""

from _e3_03 import lens, thin_image
from _e3_04 import W, broken_axis, eye, leader, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

FO, FE, SO = 101.8, 25.9, 25e3
SI = thin_image(SO, FO)
X_E = 128.0
assert round(SI, 1) == 102.2 and round(SI + FE, 1) == 128.1 and round(SI + FE) == X_E
HALF_O, HALF_E = 20.0, 12.0
Y_OUT = HALF_O * (X_E - SI) / SI                 # the half width of the beam behind the eyepiece
assert round(2 * Y_OUT) == 10
X_CARD = X_E + 32.0                              # the exit pupil
X_EYE = 172.0                                    # the cornea
X_WALL = -88.0                                   # the face of the wall, past the break
X_BREAK = -45.0
BOARD = (-15.0, -34.0, 205.0, -28.0)
RULER = (-5.0, -28.0, 200.0, -25.0)
INSET = (186.0, 32.0, 11.0)                      # the card from the front: centre and half side

ALT = ("The set-up seen from the side, not to scale. On the left, past a break in the axis, a brick wall at least "
       "20 metres away. A board with a ruler on it carries two lenses held by lumps of clay: the objective at the "
       "zero of the ruler and, 128 millimetres behind it, the smaller eyepiece. A beam from the wall fills the "
       "objective, comes to a point between the lenses and leaves the eyepiece as a narrow parallel beam that "
       "enters an eye on the right. A dashed white card just behind the eyepiece, used in the second part, "
       "catches the exit pupil; seen from the front, the card shows a small bright disc.")


def rect(c, box, **kw):
    x0, y0, x1, y1 = box
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


@figure("e3-04-lab-setup", size=(W(1.0), 1.95), alt=ALT)
def lab_setup(c):
    broken_axis(c, X_WALL, 200.0, X_BREAK, 2.5, 3.0)
    # the wall, from the side
    rect(c, (X_WALL - 12, -36.0, X_WALL, 36.0), color="ink", width=style.VECTOR, fill="accent!30")
    for k in range(1, 12):
        y = -36.0 + 6.0 * k
        c.segment((X_WALL - 12, y), (X_WALL, y), color="white", width=1.2)
    c.text((X_WALL - 6, -36.0), "brick wall", pos="below")
    for x in (X_WALL, 0.0):
        c.segment((x, 37.0 if x else HALF_O + 12.0), (x, 46.0), color="muted", width=style.CONSTR)
    ph.dimension(c, (X_WALL, 44.0), (0.0, 44.0), r"\ge 20\ \mathrm{m}", offset=1e-9, ext=False)
    # the board and the ruler
    rect(c, BOARD, color="ink", width=style.CTRL, fill="muted!35")
    rect(c, RULER, color="ink", width=style.CTRL, fill="white")
    for k in range(0, 21):
        c.segment((10.0 * k, RULER[3]), (10.0 * k, RULER[3] - (2.4 if k % 5 else 3.0)), color="ink",
                  width=style.CONSTR)
    leader(c, (172.0, BOARD[1] + 1.0), (176.0, -45.0), "ruler on a board", "below")
    # the beam
    for s in (1, -1):
        ray(c, (X_BREAK + 6.0, s * HALF_O), (0.0, s * HALF_O), color="accent", width=style.VECTOR, at=0.6)
        c.segment((0.0, s * HALF_O), (X_E, -s * Y_OUT), color="accent", width=style.VECTOR)
        ray(c, (X_E, -s * Y_OUT), (X_EYE, -s * Y_OUT), color="accent", width=style.VECTOR, at=0.5)
    # the lenses on clay
    lens(c, 0.0, HALF_O, bulge=3.0)
    c.region([(-6.0, RULER[3]), (6.0, RULER[3]), (4.0, -HALF_O + 1.0), (-4.0, -HALF_O + 1.0)], color="muted",
             k=0.2, edge="ink")
    c.region([(X_E - 1.2, -22.0), (X_E + 1.2, -22.0), (X_E + 1.2, -HALF_E), (X_E - 1.2, -HALF_E)], color="ink",
             k=0.5, edge="ink")
    c.region([(X_E - 6.0, RULER[3]), (X_E + 6.0, RULER[3]), (X_E + 4.0, -21.0), (X_E - 4.0, -21.0)], color="muted",
             k=0.2, edge="ink")
    lens(c, X_E, HALF_E, bulge=3.0)
    c.text((0.0, HALF_O + 0.5), "objective", pos="above")
    c.text((X_E, HALF_E + 0.5), "eyepiece", pos="above")
    # the 128 mm
    for x in (0.0, X_E):
        c.segment((x, BOARD[1] - 1.0), (x, -48.0), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (0.0, -46.0), (X_E, -46.0), r"128\ \mathrm{mm}", offset=-1e-9, ext=False)
    # the card at the exit pupil, from the side and from the front
    rect(c, (X_CARD - 1.0, -16.0, X_CARD + 1.0, 16.0), color="ink", width=style.CTRL, dash="dashed")
    c.segment((X_CARD, -Y_OUT), (X_CARD, Y_OUT), color="accent", width=2.4)
    cx, cy, h = INSET
    rect(c, (cx - h, cy - h, cx + h, cy + h), color="ink", width=style.CTRL, dash="dashed", fill="white")
    c.circle((cx, cy), Y_OUT, color="accent", width=style.CTRL, fill="accent!45")
    c.segment((X_CARD, 16.5), (cx - h - 0.5, cy - h + 2.0), color="muted", width=style.CONSTR, dash="dotted")
    c.text((cx - h - 1.0, cy + 3.0), "white card", pos="left")
    c.text((cx, cy + h), "exit pupil", pos="above")
    # the eye
    eye(c, X_EYE, 0.0, 1.0)
    c.text((X_EYE + 12.0, -12.0), "eye", pos="below")
