"""F5, Chapter 3, fig:rts-cycle. Newton's method caught in a cycle on x³ - 2x + 2.

(a) The cubic with its one real root, -1.769292. From x0 = 0 the tangent meets the axis at 1, and from 1 it meets the
axis at 0 again: the dashed tangents and dotted verticals of the loop. (b) The guesses of Newton against the step,
from 0.1 (filled dots) and from -2 (hollow dots), as ExampleNewton_cycle of examples/F5/roots (newton_steps of
_f5_03). From 0.1 they settle on the cycle of 0 and 1; from -2 they reach the root in five steps.
"""

from _f5_03 import CUBIC_ROOT, FROM01, FROM2, cubic

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(FROM01[-1]) < 1e-3 and abs(FROM01[-2] - 1) < 1e-3 and abs(FROM2[5] - CUBIC_ROOT) < 1e-12

ALT = ("Two graphs. (a) The curve of x cubed minus 2x plus 2 for x from -2.2 to 1.6. It rises from below, crosses "
       "the line y = 0 at a dot labelled root near -1.77, has a hump and a dip, and stays above the line for x above "
       "the root. Dots on the curve at x = 0, height 2, and at x = 1, height 1. A dashed line runs from the dot at 0 "
       "down to the line y = 0 at x = 1, and a dotted line rises from there to the dot at 1. A second dashed line runs "
       "from the dot at 1 down to y = 0 at x = 0, and a dotted line rises to the dot at 0, closing a loop. (b) The "
       "guess against the step, from 0 to 10. Filled dots, labelled from 0.1, start at 0.1 and jump between about 1 "
       "and about 0. Hollow dots, labelled from -2, start at -2 and settle on a dashed line at -1.77, labelled root, "
       "by the fifth step.")


@figure("f5-03-cycle", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cycle(a, b):
    f = ph.Frame(a, (-2.3, 1.7), (-4.5, 3.2), box=(0, 0, 2.3, 1.7))
    f.axes("x", "y", "", "", xticks=[-2, -1, 0, 1], yticks=[-4, -2, 0, 2], grid=False, xat=-4.5, yat=-2.3)
    a.segment(f(-2.3, 0), f(1.7, 0), color="ink", width=style.CONSTR)
    f.curve(cubic, -2.2, 1.6, color="accent", width=style.CURVE)
    a.segment(f(0, 2), f(1, 0), color="ink", width=style.CTRL, dash="dashed")
    a.segment(f(1, 0), f(1, 1), color="ink", width=style.CONSTR, dash="dotted")
    a.segment(f(1, 1), f(0, 0), color="ink", width=style.CTRL, dash="dashed")
    a.segment(f(0, 0), f(0, 2), color="ink", width=style.CONSTR, dash="dotted")
    f.point(0, 2, r=1.8)
    f.point(1, 1, r=1.8)
    f.point(CUBIC_ROOT, 0, r=2.2, color="accent")
    a.text(f(CUBIC_ROOT, 0), "root", pos="below right")
    a.caption = "the cycle"

    g = ph.Frame(b, (-0.5, 10.5), (-2.3, 1.6), box=(0, 0, 2.3, 1.7))
    g.axes("n", "x_n", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[-2, -1, 0, 1], grid=False, xat=-2.3)
    b.segment(g(-0.5, CUBIC_ROOT), g(10.5, CUBIC_ROOT), color="ink", width=style.CONSTR, dash="dashed")
    b.path(g.pts(range(len(FROM01)), FROM01), color="ink", width=style.CONSTR)
    b.path(g.pts(range(len(FROM2)), FROM2), color="ink", width=style.CONSTR)
    for n, x in enumerate(FROM01):
        g.point(n, x, r=1.8)
    for n, x in enumerate(FROM2):
        g.point(n, x, r=1.8, hollow=True)
    b.text(g(10.5, CUBIC_ROOT), "root", pos="above left")
    b.text(g(1.0, 1.32), "from 0.1", pos="right")
    b.label(g(1.5, -2.12), "\\text{from }{-2}", pos="right")
    b.caption = "the guesses"
