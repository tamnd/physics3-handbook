"""F4, Chapter 10, fig:bsl-opening. The first six modes of an ideal drum head, and the ratios of its frequencies.

(a) The modes (0,1), (1,1), (2,1), (0,2), (3,1), (1,2) in the order of their frequency, each on the unit disc from
above: the patches that are up in a tint of accent, those that are down grey, the nodal lines thin (patches() and
nodal_lines() of _f4_10). Under each, its numbers and f/f01 = j_{n,k}/j_{0,1}: 1, 1.593, 2.136, 2.295, 2.653, 2.917
(asserted). (b) The first ten ratios, also 3.155, 3.500, 3.598, 3.647 (asserted), as accent dots on a line from 0.8 to
4.4, and the harmonics 1 to 4 of a string with the same lowest note as grey lines up from a second row.
"""

import math

from _f4_10 import nodal_lines, patches, zero

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

SIX = [(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2)]
J01 = zero(0, 1)
ALL = sorted((zero(n, k) / J01, n, k) for n in range(0, 6) for k in range(1, 5))
TEN = [r for r, _, _ in ALL[:10]]
assert [round(zero(n, k) / J01, 3) for n, k in SIX] == [1.0, 1.593, 2.136, 2.295, 2.653, 2.917]
assert [round(r, 3) for r in TEN[6:]] == [3.155, 3.5, 3.598, 3.647]
UP, DOWN = tint("accent", 0.45), tint("ink", 0.7)

ALT = ("(a) Six discs, the first modes of a drum head seen from above, in two rows. Each is split into patches that "
       "are up, highlighted, and down, grey: the first is all up; the next three have one, two and three nodal "
       "diameters or a nodal circle; under each are its numbers, such as (0, 1), and its frequency over the lowest, "
       "1, 1.593, 2.136, 2.295, 2.653 and 2.917. (b) On a line from 1 to 4, ten highlighted dots for the drum, "
       "crowding closer as they go up, and four grey lines at 1, 2, 3 and 4 for the harmonics of a string; above 1 "
       "no dot sits on a line.")


def disc(c, cx, cy, n, k, s=0.8):
    for sign, poly in patches(n, k):
        shade = UP if sign > 0 else DOWN
        c.path([(cx + s * x, cy + s * y) for x, y in poly], color=shade, width=style.CONSTR, closed=True,
               fill=shade, layer=1)
    for line in nodal_lines(n, k):
        c.path([(cx + s * x, cy + s * y) for x, y in line], color="ink", width=style.CONSTR)
    c.circle((cx, cy), s, color="ink", width=style.VECTOR)


@figure("f4-10-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def opening(a, b):
    for i, (n, k) in enumerate(SIX):
        cx, cy = 2.0 * (i % 3), -2.45 * (i // 3)
        disc(a, cx, cy, n, k)
        a.label((cx, cy - 0.8), f"({n},{k})", pos="below", size="small", gap=2)
        a.label((cx, cy - 1.22), f"{zero(n, k) / J01:.3f}", pos="below", size="small", gap=2)
    a.caption = "the first six modes"

    f = ph.Frame(b, (0.8, 4.4), (0, 2.0), box=(0, 0, 2.6, 2.4))
    f.axes("f/f_{01}", "", "", "", xticks=[1, 2, 3, 4], yticks=[], grid=False)
    for h in (1, 2, 3, 4):
        b.path([f(h, 0.25), f(h, 1.75)], color="muted", width=style.CTRL)
    b.path([f(0.8, 1.35), f(4.4, 1.35)], color="light", width=style.GRID)
    for r in TEN:
        f.point(r, 1.35, color="accent", r=1.8)
    b.text(f(2.5, 1.6), "drum", pos="above", size="small")
    b.text(f(2.5, 0.55), "string", pos="center", size="small")
    b.caption = "ten modes and four harmonics"
