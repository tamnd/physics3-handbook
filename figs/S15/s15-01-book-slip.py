"""S15, Chapter 1, fig:fan-book-slip (ex:fan-slip). A book on a board 1.0 m long, with mu_s = 0.35, at the angle where
it starts to slip: tan theta = 0.35, theta = 19.29 degrees (SLIP_* of _s15_01a.py). A stack of books holds up the
board; the length L, the height h of the top end, 0.330 m, and the angle theta are marked.
"""

from _s15_01a import SLIP_H, SLIP_T, board_on_books, book_on

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 1.0

ALT = ("A board rests with its lower end on the floor and its upper part on a stack of books, so that it rises to "
       "the right at a small angle, marked theta at its foot. A closed book lies on the board, a little below its "
       "middle. A dimension line along the board is marked L equals 1.0 m, and a dimension line to the right of "
       "the stack, from the floor up to the level of the top end of the board, is marked h.")


@figure("s15-01-book-slip", size=(3.1, 1.6), alt=ALT)
def book_slip(c):
    s, _ = board_on_books(c, 0.0, SLIP_T, L, at=0.86)
    book_on(c, s, 0.27 * L)
    top = s.at(L, 0.0)
    assert abs(top[1] - s.at(0.0, 0.0)[1] - SLIP_H) < 1e-9
    x = top[0] + 0.36
    c.path([tuple(top), (x + 0.07, top[1])], color="muted", width=style.CONSTR)
    ph.dimension(c, (x, 0.0), (x, top[1]), "h")
    ph.dimension(c, tuple(s.at(0.0, 0.2)), tuple(s.at(L, 0.2)))
    c.label(tuple(s.at(0.5 * L, 0.2)), r"L = 1.0\,\mathrm{m}", pos="above left", gap=5)
    c.angle((0.0, 0.0), (0.4, 0.0), tuple(s.at(L, 0.0) - s.at(0.0, 0.0)), r"\theta", r=24)
