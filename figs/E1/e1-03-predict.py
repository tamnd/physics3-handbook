"""E1, Chapter 3, fig:gau-predict. One positive point charge and its 16 field lines, with three closed curves: a
circle round the charge, a wavy curve round it, and a curve beside it. The counts of lines out and in are computed
(assert) for the text of the Predict box, but the figure does not print them."""

from _e1_03 import blob, charge, crossings, draw_lines, gauss_curve, radial

from phb.figlib import WIDE, figure

BOX = (-3.3, 3.6, -2.3, 2.3)
PATHS = radial((0, 0), 16, 0.16, 6.0, offset=0.25)
S1 = blob((0, 0), 0.7)
S2 = blob((0.3, -0.05), 1.9, bumps=((0.15, 3, 0.4), (0.08, 5, 1.0)))
S3 = blob((2.55, 1.15), 0.62, bumps=((0.15, 2, 0.3),))
COUNTS = [crossings(PATHS, s)[:2] for s in (S1, S2, S3)]
assert COUNTS[0] == (16, 0)
assert COUNTS[1][0] - COUNTS[1][1] == 16
assert COUNTS[2][0] == COUNTS[2][1] > 0

ALT = ("A positive point charge with sixteen straight field lines going out. Three closed curves: a small circle "
       "round the charge, a large wavy curve round it, and a small curve beside it that does not enclose the charge.")


@figure("e1-03-predict", size=(WIDE, 2.45), alt=ALT)
def predict(c):
    c.view(*BOX)
    draw_lines(c, PATHS, heads=(0.62,), clip=BOX)
    gauss_curve(c, S1, r"S_1", at=(0.5, -0.5), pos="below right")
    gauss_curve(c, S2, r"S_2", at=S2[300], pos="below right")
    gauss_curve(c, S3, r"S_3", at=S3[90], pos="above")
    charge(c, (0, 0), 1, r=0.15, label="+q", pos="above left")
