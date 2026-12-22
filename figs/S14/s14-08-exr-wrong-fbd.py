"""S14, Chapter 8, fig:trd-exr-wrong-fbd (exr:trd-wrong-fbd). Three free-body diagrams with one error each, one row
for each, the body a dot. (a) A car at a steady speed: the friction of the road forward is longer than the resistance
backward (WRONG_CAR of _s14_08c; they must be equal). (b) A box that slides to the right and slows down: the friction
of the floor points to the right (it must point to the left). (c) A box at rest that a hand presses down: only the
weight and the push of the floor, of the same length (the push of the hand is missing, and the push of the floor
must be longer). On the left of each row: the letter, and a thin muted arrow marked motion for (a) and (b), or the
words at rest for (c). One canvas in inches.
"""

from _s14_08c import WRONG_CAR

from phb.figlib import figure, style
from phb.figlib import physics as ph

XD = 2.45                    # the dots
ROWS = (2.75, 1.6, 0.45)     # the heights of the dots
V = 0.36                     # the arrows up and down
K = 0.07                     # the arrows along the road of (a): inches for each unit of WRONG_CAR

ALT = ("Three free-body diagrams in three rows, each with a dot for the body. (a) Motion to the right. The dot has "
       "an arrow up, marked push of the road, an arrow down, marked weight, a long arrow to the right, marked "
       "friction of the road, and a shorter arrow to the left, marked resistance. (b) Motion to the right. The dot "
       "has an arrow up, marked push of the floor, an arrow down, marked weight, and an arrow to the right, marked "
       "friction of the floor. (c) At rest. The dot has an arrow up, marked push of the floor, and an arrow down of "
       "the same length, marked weight.")


def row(c, y, tag, moving):
    """The letter, the note on the motion, the dot and the two forces up and down of one row."""
    c.text((0.0, y + 0.3), tag, pos="right")
    if moving:
        c.arrow((0.1, y), (0.6, y), color="muted", width=style.CTRL)
        c.text((0.35, y), "motion", pos="below", gap=3, color="mutedtext")
    else:
        c.text((0.1, y), "at rest", pos="right", color="mutedtext")
    up = ph.force(c, (XD, y), (0.0, V), kind="normal")
    dn = ph.force(c, (XD, y), (0.0, -V), kind="weight")
    c.text(dn, "weight", pos="right", gap=3, color="series1")
    c.point((XD, y), r=1.8)
    return up


@figure("s14-08-exr-wrong-fbd", size=(4.4, 3.45), alt=ALT)
def wrong_fbd(c):
    y = ROWS[0]
    up = row(c, y, "(a)", True)
    c.text(up, "push of the road", pos="right", gap=3, color="series3")
    fw = ph.force(c, (XD, y), (K * WRONG_CAR[0], 0.0), kind="friction")
    bk = ph.force(c, (XD, y), (-K * WRONG_CAR[1], 0.0), kind="push")
    c.text(fw, "friction of the road", pos="right", gap=3, color="series2")
    c.text(bk, "resistance", pos="left", gap=3)

    y = ROWS[1]
    up = row(c, y, "(b)", True)
    c.text(up, "push of the floor", pos="right", gap=3, color="series3")
    fw = ph.force(c, (XD, y), (0.42, 0.0), kind="friction")
    c.text(fw, "friction of the floor", pos="right", gap=3, color="series2")

    y = ROWS[2]
    up = row(c, y, "(c)", False)
    c.text(up, "push of the floor", pos="right", gap=3, color="series3")
