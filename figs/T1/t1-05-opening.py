"""T1, Chapter 5, fig:htr-opening. Two houses on a winter night, as a thermal camera sees them, not to scale.

The colour of each patch is a tint of the accent that grows with the temperature of the outer face, from 0 to 5 degrees
Celsius: a bare brick wall of 22 cm at 1.7, a wall with 10 cm of glass wool at 0.3, a single pane at 4.6 and a double
pane at 2.3 (from _t1_05: 20 inside, 0 outside, the resistances of ISO 6946). The roofs stand at the temperature of
the night. The scale at the right shows the colours of 0 to 5 degrees.
"""

from _t1_05 import BRICK, DOUBLE, SINGLE, WOOL, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

W, H = 1.75, 1.15                   # a house: its width and the height of its wall
SKY = tint("series1", 0.88)
ALT = ("Two houses side by side at night, coloured by the temperature of their outer faces. The walls of the old house "
       "are pale red, at 1.7 degrees, and its four windows are strong red, at 4.6 degrees. The walls of the new house "
       "are nearly white, at 0.3 degrees, and its windows are of a middle red, at 2.3 degrees. A scale at the right "
       "runs from 0 to 5 degrees Celsius, from white to strong red.")


def heat(t: float) -> str:
    return tint("accent", 1 - 0.95 * t / 5)


def house(c, x, wall, pane):
    rect(c, x, 0, x + W, H, fill=heat(wall), color="ink", width=style.VECTOR)
    c.polygon([(x - 0.12, H), (x + W + 0.12, H), (x + W / 2, H + 0.6)], fill=heat(0.0), color="ink",
              width=style.VECTOR)
    for wx in (x + 0.27, x + W - 0.27 - 0.4):
        for wy in (0.16, 0.68):
            rect(c, wx, wy, wx + 0.4, wy + 0.32, fill=heat(pane), color="ink", width=style.CTRL)
            c.path([(wx + 0.2, wy), (wx + 0.2, wy + 0.32)], color="ink", width=style.CTRL)


@figure("t1-05-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    rect(c, -0.35, -0.12, 4.55, 2.2, fill=SKY, color=None)
    house(c, 0.0, BRICK[-2], SINGLE[-2])
    house(c, 2.45, WOOL[-2], DOUBLE[-2])
    ph.ground(c, -0.35, 4.55, 0.0)
    c.text((W / 2, H + 0.62), "old house", pos="above", gap=3)
    c.text((2.45 + W / 2, H + 0.62), "new house", pos="above", gap=3)
    # the scale of the colours
    x0, dy = 4.8, 0.28
    for i in range(6):
        y = 0.1 + dy * i
        rect(c, x0, y, x0 + 0.2, y + dy, fill=heat(i), color="ink", width=style.CTRL)
        c.label((x0 + 0.2, y + dy / 2), str(i), pos="right", size="footnotesize", gap=3, tick=True)
    c.label((x0 + 0.1, 0.1 + 6 * dy), r"^\circ\mathrm{C}", pos="above", gap=3)
