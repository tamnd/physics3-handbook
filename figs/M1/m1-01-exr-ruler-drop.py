"""M1, Chapter 1, fig:exr-ruler-drop. A dropped ruler as a reaction timer, for Problem exr:ruler-drop.

(a) before: the zero mark of the ruler between the thumb and the finger; (b) after: the ruler has fallen a distance d and
the fingers have closed on it. Drawn in cm, d = 18 cm.
"""

from phb.figlib import figure, style

D, LEN = 18.0, 30.0
assert D < LEN


def ruler(c, x, y0):
    c.polygon([(x - 1.6, y0), (x + 1.6, y0), (x + 1.6, y0 + LEN), (x - 1.6, y0 + LEN)], fill="light", color="ink",
              width=style.CTRL)
    for k in range(0, 31, 2):
        c.segment((x - 1.6, y0 + k), (x - 1.6 + (1.2 if k % 10 == 0 else 0.6), y0 + k), color="ink",
                  width=style.CONSTR)


def fingers(c, x, y, gap):
    c.circle((x - gap, y), 1.2, color="ink", width=style.CTRL, fill="white")
    c.circle((x + gap, y), 1.2, color="ink", width=style.CTRL, fill="white")


ALT = ("Two drawings of a vertical ruler. Left: the bottom end of the ruler, its zero mark, is between an open thumb "
       "and finger. Right: the ruler has fallen, and the closed fingers hold it at a mark a distance d above its "
       "bottom end. A brace shows d.")


@figure("m1-01-exr-ruler-drop", size=(2.6, 2.6), alt=ALT)
def rulers(c):
    ruler(c, 0, 0)
    fingers(c, 0, 0, 3.2)
    c.label((0, -3), "(a)", pos="below", math=False)
    ruler(c, 14, -D)
    fingers(c, 14, 0, 2.8)
    c.helper((-4.5, 0), (20, 0))
    c.brace((17.6, 0), (17.6, -D), "d")
    c.label((14, -D - 3), "(b)", pos="below", math=False)
