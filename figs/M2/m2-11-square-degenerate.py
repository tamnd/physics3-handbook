"""M2, Chapter 11, fig:wsp-square-degenerate. A square membrane of side L (drawn as the unit square): the modes
(2, 1) and (1, 2) have the same frequency, f_21 = f_12 = (v/2L) sqrt 5. Their sum and difference are modes too:
sin(2 pi x) sin(pi y) + sin(pi x) sin(2 pi y) = 2 sin(pi x) sin(pi y) (cos pi x + cos pi y), whose nodal line is the
diagonal x + y = L, and the difference 2 sin(pi x) sin(pi y) (cos pi x - cos pi y), whose nodal line is x = y."""

import math

from phb.figlib import FULL, figure

from _m2_11d import strips

PI = math.pi
MODES = (
    (lambda x, y: math.sin(2 * PI * x) * math.sin(PI * y), [((0.5, 0), (0.5, 1))], "$(2, 1)$"),
    (lambda x, y: math.sin(PI * x) * math.sin(2 * PI * y), [((0, 0.5), (1, 0.5))], "$(1, 2)$"),
    (lambda x, y: math.sin(2 * PI * x) * math.sin(PI * y) + math.sin(PI * x) * math.sin(2 * PI * y),
     [((0, 1), (1, 0))], "$(2, 1) + (1, 2)$"),
    (lambda x, y: math.sin(2 * PI * x) * math.sin(PI * y) - math.sin(PI * x) * math.sin(2 * PI * y),
     [((0, 0), (1, 1))], "$(2, 1) - (1, 2)$"),
)
assert MODES[2][0](0.33, 0.33) > 0 and MODES[3][0](0.33, 0.67) > 0     # the signs that the panels print
for _f, _l, _ in MODES:                      # each line is a nodal line: f = 0 at points along it
    for p, q in _l:
        for t in (0.2, 0.37, 0.61, 0.8):
            assert abs(_f(p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))) < 1e-12

ALT = ("Four squares seen from above, each with the parts that move up tinted red and the parts that move down grey. "
       "Mode (2, 1) has a vertical nodal line through the middle. Mode (1, 2) has a horizontal one. Both have the same "
       "frequency. Their sum has one nodal line along a diagonal, from the top left corner to the bottom right "
       "corner. Their difference has its nodal line along the other diagonal.")


@figure("m2-11-square-degenerate", size=(FULL, 1.6), panels=4, alt=ALT)
def degenerate(*cs):
    for c, (f, lines, cap) in zip(cs, MODES, strict=True):
        strips(c, f, 0, 1, 0, 1, rows=80)
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.9)
        for p, q in lines:
            c.path([p, q], color="accent", width=1.2)
        c.caption = cap
    for c, p, s in ((cs[0], (0.25, 0.5), "+"), (cs[0], (0.75, 0.5), "-"), (cs[1], (0.5, 0.25), "+"),
                    (cs[1], (0.5, 0.75), "-")):
        c.label(p, s, pos="center", color="mutedtext")
    cs[2].label((0.33, 0.33), "+", pos="center", color="mutedtext")
    cs[2].label((0.67, 0.67), "-", pos="center", color="mutedtext")
    cs[3].label((0.33, 0.67), "+", pos="center", color="mutedtext")
    cs[3].label((0.67, 0.33), "-", pos="center", color="mutedtext")
