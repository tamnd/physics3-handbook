"""S14, Chapter 10, fig:frc-opening (index.md). A book lies on a thin board whose upper end rests on a block. The
board is steeper from (a) to (c): h / d = 0.25, 0.40 and 0.75 (OPEN_HD of _s14_10a.py), for a book with mu_s = 0.5
(made up). In (a) and (b) the book rests in the middle of the board; in (c) it slides down. No numbers are drawn.
"""

from _s14_10a import OPEN_HD, board, book_on, height, slide_marks

from phb.figlib import figure

ALT = ("Three panels. In each, a thin board rests with its lower end on the floor and its upper end on a block, and "
       "a book lies on the board. From (a) to (c) the board is steeper. In (a) and (b) the book lies in the middle of "
       "the board. In (c) the book is lower on the board, with short lines behind it that show that it slides down.")


@figure("s14-10-opening", size=(5.3, 1.6), panels=3, share=True, alt=ALT)
def opening(a, b, c):
    for p, hd, cap in zip((a, b, c), OPEN_HD, ("at rest", "still at rest", "it slides")):
        p.caption = cap
        s = board(p, -0.5, 1.0, height(hd))
        if hd < 0.5:
            book_on(p, s, 0.5)
        else:
            bk = book_on(p, s, 0.32)
            slide_marks(p, bk)
