"""Q2, Chapter 10, fig:idp-five. Five electrons and five bosons on the lowest levels of a box.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EL = (1, 1, 4, 4, 9)
assert sum(EL) == 19
ALT = ("Two pictures with levels at 1, 4 and 9 on a scale of the energy. Picture a: two arrows, one up and one down, on the "
       "level 1, two on the level 4, and one arrow up on the level 9. Picture b: five red dots on the level 1, and "
       "none on the levels 4 and 9.")


@figure("q2-10-five", size=(0.9 * FULL, 2.4), panels=2, share=True, alt=ALT)
def five(a, b):
    for c in (a, b):
        g = ph.Frame(c, (0, 1), (0, 10), box=(0, 0, 2.6, 2.6))
        g.axes("", "E/E_1", "", "", xticks=(), yticks=(0, 1, 4, 9), over=(0, 0.15), grid=False)
        for n in (1, 2, 3):
            c.segment(g(0.12, n * n), g(1, n * n), color="ink", width=style.VECTOR)
        if c is a:
            for e, x, s in ((1, 0.5, 1), (1, 0.62, -1), (4, 0.5, 1), (4, 0.62, -1), (9, 0.56, 1)):
                c.arrow(g(x, e - 0.75 * s), g(x, e + 0.75 * s), color="accent", width=style.VECTOR)
        else:
            for i in range(5):
                g.point(0.36 + 0.1 * i, 1, color="accent", r=3.0)
    a.caption, b.caption = "five electrons", "five bosons"
