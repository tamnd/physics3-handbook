"""M1, Chapter 4, fig:exr-book-on-wall. The figure of exr:book-on-wall.

You press a book of 0.80 kg against a wall with a horizontal force F. With mu_s = 0.40 the book stays when
mu_s F >= m g, so F >= 19.6 N.
"""

from _m1_04 import PUSH, block, force, ground, wall

from phb.figlib import HALF, figure

ALT = ("A book held against a vertical wall at the left. An arrow labelled F pushes the book horizontally into the "
       "wall from the right. The floor is far below.")


@figure("m1-04-exr-book-on-wall", size=(HALF, 2.0), alt=ALT)
def book_wall(c):
    wall(c, 0, 0, 2.8, side=-1)
    ground(c, 0, 2.4, 0)
    block(c, (0.15, 1.8), 0.3, 1.0)
    force(c, (1.4, 1.8), (-1.05, 0), "\\mathbf{F}", color=PUSH, pos="above", at=0.5)
