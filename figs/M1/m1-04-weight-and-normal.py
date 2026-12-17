"""M1, Chapter 4, fig:weight-and-normal. A book at rest on a table, and two free-body diagrams.

Left: the book on the table. Middle: the free-body diagram of the book: its weight F_g down and the normal force F_N of
the table up, equal in size because the book does not accelerate. Right: the free-body diagram of the table top near
the book: the book presses down on the table with a force of the same size, the third-law partner of F_N.
"""

from _m1_04 import NORMAL, WEIGHT, block, body_dot, force, ground

from phb.figlib import FULL, figure, style, tint

ALT = ("Three panels. Left: a book lying on a table. Middle: the book as a dot with two arrows of equal length, the "
       "weight F sub g pointing down and the normal force F sub N pointing up. Right: the top of the table with an "
       "arrow pointing down at the place where the book lies, the force of the book on the table, labelled minus F "
       "sub N.")


@figure("m1-04-weight-and-normal", size=(FULL, 2.0), panels=3, ratios=(1.25, 0.8, 1.0), alt=ALT)
def weight_normal(a, b, c):
    # the table and the book
    a.polygon([(-1.6, 1.0), (1.6, 1.0), (1.6, 1.15), (-1.6, 1.15)], fill=tint("series2", 0.8), color="ink",
              width=style.VECTOR)
    for x in (-1.4, 1.4):
        a.segment((x, 1.0), (x, 0), color="ink", width=style.CURVE)
    ground(a, -2.0, 2.0, 0)
    block(a, (0, 1.4), 1.3, 0.5, fill=tint("series1", 0.7))
    a.text((0, 1.75), "book", pos="above", size="footnotesize")

    body_dot(b, (0, 0))
    force(b, (0, 0), (0, -1.3), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, (0, 0), (0, 1.3), "\\mathbf{F}_N", color=NORMAL, pos="right")
    b.text((0, -1.9), "the book", pos="center", size="footnotesize")

    c.polygon([(-1.4, 0), (1.4, 0), (1.4, 0.15), (-1.4, 0.15)], fill=tint("series2", 0.8), color="ink",
              width=style.VECTOR)
    force(c, (0, 1.45), (0, -1.3), "-\\mathbf{F}_N", color=NORMAL, pos="right", at=0.3)
    c.text((0, -0.6), "the table top", pos="center", size="footnotesize")
