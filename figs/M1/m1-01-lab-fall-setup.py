"""M1, Chapter 1, fig:lab-fall-setup. The release and the phone of Lab lab:free-fall-g, seen from the side.

Drawn in cm: a table 80 cm high, a ruler on it that sticks out 6 cm over the edge with a ball 2 cm in radius on its end,
a board on the floor, and the phone on a pile of books at about half the drop height, beside the line of the fall.
"""

from _m1_01 import ball

from phb.figlib import figure, style

TOP, R, BOARD = 80.0, 2.0, 2.0
XB = 4.0
YB = TOP + 0.8 + R
H = YB - R - BOARD
PHONE = 38.0
assert abs(PHONE - H / 2) < 2.0

ALT = ("A side view of a table 80 centimetres high. A ruler lies on the table and sticks out over the edge, with a "
       "ball on its end. An arrow marks the hit on the end of the ruler. A dotted line goes down from the ball to a "
       "board on the floor, and a brace marks the height H. Beside the line, a phone lies on a pile of books at about "
       "half the height.")


@figure("m1-01-lab-fall-setup", size=(3.0, 2.8), alt=ALT)
def setup(c):
    c.segment((-50, 0), (50, 0), color="ink", width=style.VECTOR)
    c.polygon([(-50, TOP - 3), (0, TOP - 3), (0, TOP), (-50, TOP)], fill="light", color="ink", width=style.CTRL)
    for x in (-46, -4):
        c.polygon([(x, 0), (x + 3, 0), (x + 3, TOP - 3), (x, TOP - 3)], fill="light", color="ink", width=style.CTRL)
    c.polygon([(-25, TOP), (XB + 2, TOP), (XB + 2, TOP + 0.8), (-25, TOP + 0.8)], fill="white", color="ink",
              width=style.CTRL)
    ball(c, (XB, YB), R)
    c.polygon([(-6, 0), (14, 0), (14, BOARD), (-6, BOARD)], fill="light", color="ink", width=style.CTRL)
    c.path([(XB, YB - R), (XB, BOARD)], color="muted", width=style.CTRL, dash="dotted")
    c.arrow((16, TOP + 9), (XB + 3, TOP + 1.5), color="ink", label="\\text{hit}", at=0.0, pos="right")
    c.helper((XB + R, YB - R), (56, YB - R))
    c.helper((14, BOARD), (56, BOARD))
    c.brace((54, BOARD), (54, YB - R), "H")
    for k in range(4):
        y0 = 9.0 * k
        c.polygon([(26, y0), (44, y0), (44, y0 + 9.0), (26, y0 + 9.0)], fill="light", color="ink",
                  width=style.CTRL)
    c.polygon([(27, 36), (42, 36), (42, PHONE), (27, PHONE)], fill="ink", color="ink", width=style.CTRL)
    c.label((34.5, PHONE), "\\text{phone}", pos="above", gap=2)
    c.label((-12, TOP + 0.8), "\\text{ruler}", pos="above", gap=2)
    c.label((4, 0), "\\text{board}", pos="below", gap=2)
