"""F4, Chapter 10, fig:bsl-exr-patterns. Four nodal patterns for exr:bsl-patterns, in a mixed order.

(a) mode (2, 2): two diameters and one circle at 0.610 a. (b) (0, 2): one circle at 0.436 a. (c) (3, 1): three
diameters. (d) (1, 3): one diameter and circles at 0.377 a and 0.690 a (all asserted). The patches that are up in a tint
of accent, those that are down grey, the nodal lines thin, as in fig:bsl-opening. The discs carry no numbers.
"""

from _f4_10 import nodal_lines, patches, zero

from phb.figlib import FULL, figure, style, tint

FOUR = [(2, 2), (0, 2), (3, 1), (1, 3)]
assert round(zero(2, 1) / zero(2, 2), 3) == 0.610 and round(zero(0, 1) / zero(0, 2), 3) == 0.436
assert [round(zero(1, i) / zero(1, 3), 3) for i in (1, 2)] == [0.377, 0.690]
UP, DOWN = tint("accent", 0.45), tint("ink", 0.7)

ALT = ("Four discs, each a drum head seen from above, split by nodal lines into patches that are up, highlighted, and "
       "down, grey. (a) Two diameters at right angles and one circle a little over halfway out, eight patches. (b) "
       "One circle a little under halfway out, a disc inside a ring. (c) Three diameters, six wedges. (d) One "
       "diameter and two circles, six patches.")


def disc(c, n, k):
    for sign, poly in patches(n, k):
        shade = UP if sign > 0 else DOWN
        c.path([tuple(p) for p in poly], color=shade, width=style.CONSTR, closed=True, fill=shade, layer=1)
    for line in nodal_lines(n, k):
        c.path([tuple(p) for p in line], color="ink", width=style.CONSTR)
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)


@figure("f4-10-exr-patterns", size=(FULL, 1.45), panels=4, share=False, alt=ALT)
def patterns(a, b, c, d):
    for p, (n, k) in zip((a, b, c, d), FOUR):
        disc(p, n, k)
        p.caption = ""
