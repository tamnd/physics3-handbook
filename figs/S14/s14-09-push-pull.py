"""S14, Chapter 9, fig:wgt-push-pull (sec:wgt-normal), the still version of the moving figure wgt-push-pull. The book of
ex:wgt-book-push (2.0 kg, weight 19.62 N) on a table. (a) A hand pushes down on it with 5.0 N: the normal force of the
table is 24.62 N. (b) A cord pulls up on it with 5.0 N: the normal force is 14.62 N. Beside each scene the free-body
diagram of the book, all arrows to one scale (K units for each newton). No numbers on the drawing.
"""

from _s14_09a import BOOK_W, FN_PULL, FN_PUSH, PUSH, board, book, fbd, hand

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.028                     # units of the drawing for each newton

ALT = ("Two panels, each with a book on a table and the free-body diagram of the book beside it, drawn to one scale. "
       "(a) A hand presses down on the book. The diagram has an arrow up, marked normal force of the table, and two "
       "arrows down, marked weight and push of the hand; the arrow up is as long as the two arrows down together. "
       "(b) A cord pulls up on the book. The diagram has two arrows up, marked normal force of the table and pull of "
       "the cord, and one arrow down, marked weight; the weight is as long as the two arrows up together. The weight "
       "has the same length in both panels.")


def scene(c):
    ph.ground(c, -0.45, 0.45, 0.0)
    top = board(c, -0.45, 0.45, 0.5, thick=0.05, legs=0.5)
    return book(c, tuple(top))


@figure("s14-09-push-pull", size=(5.3, 2.1), panels=2, alt=ALT)
def push_pull(a, b):
    a.caption = "pushed down"
    t = scene(a)
    hand(a, tuple(t), turn="down", size=0.75)
    fbd(a, (0.85, 0.55), [(FN_PUSH, "normal", "normal force of the table", -0.05, 1, 0.6),
                          (-BOOK_W, "weight", "weight", 0.0, 1),
                          (-PUSH, "push", "push of the hand", 0.05, 1)], K)

    b.caption = "pulled up"
    t = scene(b)
    b.path([tuple(t), (t[0], t[1] + 0.45)], color="ink", width=style.CTRL)
    b.rounded_rect(t[0] - 0.07, t[1] + 0.45, t[0] + 0.07, t[1] + 0.5, 0.02, color="ink", width=style.CTRL,
                   fill="muted!35")
    fbd(b, (0.85, 0.55), [(FN_PULL, "normal", "normal force of the table", -0.05, 1, 0.75),
                          (PUSH, "tension", "pull of the cord", 0.05, 1),
                          (-BOOK_W, "weight", "weight", 0.0, 1)], K)
