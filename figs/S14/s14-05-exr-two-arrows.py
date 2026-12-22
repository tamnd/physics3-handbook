"""S14, Chapter 5, fig:tdm-exr-two-arrows (exr:tdm-sum-difference). Two displacements from one point on squared
paper, one square for 1 km (EXA, EXB of _s14_05a): A = 3 km east and 2 km north, B = 1 km east and 3 km south. The
problem asks for A + B, 4.123 km, and A - B, 5.385 km; neither is drawn. Scale: 0.3 in per km.
"""

from _s14_05a import EXA, EXB, axes, disp_arrow, scale_bar, squared_paper

from phb.figlib import figure

S = 0.3
O = (0.0, 0.0)

ALT = ("Squared paper with the axes x and y through a point O. An arrow A goes from O 3 squares to the right and 2 "
       "up. An arrow B goes from O 1 square to the right and 3 down. A scale bar of one square is marked 1 km.")


@figure("s14-05-exr-two-arrows", size=(4.6, 2.3), alt=ALT)
def two_arrows(c):
    squared_paper(c, -2 * S, 5 * S, -4 * S, 3 * S, S)
    axes(c, O, 5.4 * S, 3.4 * S, xneg=2 * S, yneg=4 * S)
    c.label(O, "O", pos="below left", gap=2)
    disp_arrow(c, O, (S * EXA[0], S * EXA[1]), label=r"\mathbf{A}", pos="above left")
    disp_arrow(c, O, (S * EXB[0], S * EXB[1]), label=r"\mathbf{B}", pos="right")
    scale_bar(c, (6 * S, -3 * S), S, "1 km")
