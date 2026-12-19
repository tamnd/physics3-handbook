"""M1, Chapter 6, fig:work-friction-path. A box pushed across a rough floor from A to B, seen from above, on a straight
path of 4 m and on a bent path of two legs of 3 m. The work of kinetic friction is -F_f,k s."""

import math

from phb.figlib import WIDE, figure, style

A, B, C = (0.0, 0.0), (4.0, 0.0), (2.0, math.sqrt(5.0))
assert abs(math.dist(A, C) + math.dist(C, B) - 6.0) < 1e-12

ALT = ("A view from above. The points A and B are 4 metres apart. A straight path joins them. A bent path goes from A "
       "up to a corner and down to B, with two legs of 3 metres each. The labels give the work of friction on each "
       "path: minus F_f,k times 4 metres, and minus F_f,k times 6 metres.")


@figure("m1-06-work-friction-path", size=(WIDE, 1.9), alt=ALT)
def top(c):
    c.arrow(A, B, color="ink", width=style.CURVE)
    c.path([A, C, B], color="accent", width=style.CURVE)
    c.arrow(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), (A[0] + 0.6 * (C[0] - A[0]), A[1] + 0.6 * (C[1] - A[1])),
            color="accent", width=style.CURVE)
    c.arrow(((C[0] + B[0]) / 2, (C[1] + B[1]) / 2), (C[0] + 0.6 * (B[0] - C[0]), C[1] + 0.6 * (B[1] - C[1])),
            color="accent", width=style.CURVE)
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="right")
    c.label((2.0, 0.0), r"s = 4\ \mathrm{m},\ W_f = -F_{f,k}(4\ \mathrm{m})", pos="below", size="footnotesize")
    c.label(C, r"s = 6\ \mathrm{m},\ W_f = -F_{f,k}(6\ \mathrm{m})", pos="above", size="footnotesize", color="accent")
    c.label(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), r"3\ \mathrm{m}", pos="above left", size="footnotesize")
    c.label(((B[0] + C[0]) / 2, (B[1] + C[1]) / 2), r"3\ \mathrm{m}", pos="above right", size="footnotesize")
