"""F2, Chapter 5, fig:bdg-exr-curvature (exr:bdg-curvature). The curve y = x^2, drawn in (a) from x = -0.3 to 2.3,
and in (b) enlarged near the origin. In (a) the steps from x = 2.0 to 1.9 and 2.1 change y by -0.39 and +0.41, almost
the same size; in (b) the steps from x = 0.1 to 0.0 and 0.2 change y by -0.01 and +0.03. Each change is drawn as a
vertical segment from the level of y(x) to the curve. The asserts check the four printed changes.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def sq(x):
    return x * x


assert (round(sq(2.1) - sq(2.0), 2), round(sq(1.9) - sq(2.0), 2)) == (0.41, -0.39)
assert (round(sq(0.2) - sq(0.1), 2), round(sq(0.0) - sq(0.1), 2)) == (0.03, -0.01)

ALT = ("Two plots of the parabola y = x squared. (a) The curve from x = -0.3 to 2.3, with y up to about 5.3. Three "
       "dots on the curve at x = 1.9, 2.0 and 2.1, a short dashed level line through the middle dot, and two vertical "
       "segments from it to the outer dots, labelled +0.41 and -0.39 by thin leader lines. (b) The same curve enlarged from x = -0.3 "
       "to 0.4, with y up to 0.16. Dots at x = 0, 0.1 and 0.2, a short dashed level line through the middle dot, and "
       "segments labelled +0.03 and -0.01 by leader lines.")


def steps(c, f, x0, h, labs, at):
    y0 = sq(x0)
    c.segment(f(x0 - h, y0), f(x0 + h, y0), color="muted", width=style.CTRL, dash="dashed")
    for x, lab, p in ((x0 + h, labs[0], at[0]), (x0 - h, labs[1], at[1])):
        c.segment(f(x, y0), f(x, sq(x)), color="accent", width=style.VECTOR)
        c.segment(f(x, 0.5 * (y0 + sq(x))), f(*p), color="muted", width=style.CTRL)
        c.label(f(*p), lab, pos="right" if p[0] > x else "left", gap=2)
    for x in (x0 - h, x0, x0 + h):
        c.point(f(x, sq(x)), color="ink")


@figure("f2-05-exr-curvature", size=(WIDE, 2.0), panels=2, share=False, alt=ALT)
def exr_curvature(a, b):
    f = ph.Frame(a, (-0.3, 2.3), (0, 5.5), box=(0, 0, 1.7, 1.6))
    f.axes("x", "y", "", "", xticks=(0, 1, 2), yticks=(0, 2, 4), grid=False, over=0.08)
    f.curve(sq, -0.3, 2.3, color="ink", width=style.CURVE)
    steps(a, f, 2.0, 0.1, ("+0.41", "-0.39"), ((2.25, 3.4), (1.6, 4.4)))
    g = ph.Frame(b, (-0.3, 0.4), (0, 0.16), box=(0, 0, 1.7, 1.6))
    g.axes("x", "y", "", "", xticks=(-0.2, 0, 0.2), yticks=(0, 0.05, 0.1, 0.15), grid=False, over=0.08)
    g.curve(sq, -0.3, 0.4, color="ink", width=style.CURVE)
    steps(b, g, 0.1, 0.1, ("+0.03", "-0.01"), ((0.27, 0.02), (0.03, 0.085)))
