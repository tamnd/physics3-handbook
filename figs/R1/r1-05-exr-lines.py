"""R1, Chapter 5, fig:std-exr-lines. The four lines of exr:std-read-lines on the diagram of S, x and ct in metres.

A is upright at x = 1. B is x = 0.5 ct from the origin. C is x = 3 - 0.75 ct from (3, 0) through (0, 4). D is
ct = (x + 1)/2 from (-1, 0) through (3, 2), flatter than light. The two rays of light from the origin are dashed. The
meeting of B and C, at (1.2, 2.4), is the answer of part (c) and is not marked.
"""

from _r1_05 import axes_st, light, ticks_st

from phb.figlib import figure, style

TOP = 4.2
assert abs(3.0 - 0.75 * 4.0) < 1e-12 and abs((3.0 + 1.0) / 2 - 2.0) < 1e-12

ALT = ("A spacetime diagram with x across from minus 1 to 3 metres and c t up from 0 to 4 metres. Line A is upright "
       "at x equal to 1. Line B rises from the origin and leans to the right, reaching x equal to 2 at c t equal to 4. "
       "Line C falls from x equal to 3 on the x axis to the c t axis at 4, leaning to the left as it rises. Line D "
       "rises from x equal to minus 1 on the x axis through x equal to 3 at c t equal to 2, flatter than light. Two "
       "grey dashed rays of light leave the origin at 45 degrees.")


@figure("r1-05-exr-lines", size=(3.0, 2.6), alt=ALT)
def exr_lines(c):
    c.view(-2.0, 4.2, -0.6, 4.7)
    axes_st(c, -1.5, 3.5, 0.0, TOP)
    ticks_st(c, xs=(-1, 1, 2, 3), ys=(1, 2, 3, 4))
    light(c, (0.0, 0.0), (3.5, 3.5))
    light(c, (0.0, 0.0), (-1.5, 1.5))
    c.path([(1.0, 0.0), (1.0, TOP)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (0.5 * TOP, TOP)], color="accent", width=style.CURVE)
    c.path([(3.0, 0.0), (3.0 - 0.75 * TOP, TOP)], color="ink", width=style.CURVE)
    c.path([(-1.0, 0.0), (3.5, 2.25)], color="accent", width=style.CURVE)
    c.text((1.0, TOP), "A", pos="above", gap=3)
    c.text((0.5 * TOP, TOP), "B", pos="above", color="accent", gap=3)
    c.text((3.0 - 0.75 * TOP, TOP), "C", pos="left", gap=3)
    c.text((3.5, 2.25), "D", pos="right", color="accent", gap=3)
