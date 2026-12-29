"""Q2, Chapter 10, fig:idp-plane-points. Two arrangements of two particles, on the line and as points of the plane.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Picture a: two lines of the length L with the numbers 0, 0.2, 0.7 and 1. On the upper one, called P, particle 1 is at "
       "0.2 and particle 2 at 0.7. On the lower one, called P prime, they are exchanged. Picture b: a square with x 1 to the "
       "right and x 2 upwards. P is the point 0.2, 0.7 and P prime the point 0.7, 0.2. The dashed diagonal lies "
       "halfway between them.")


@figure("q2-10-plane-points", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def points(a, b):
    for y, name, red, black in ((1.9, "P", 0.2, 0.7), (0.5, "P'", 0.7, 0.2)):
        a.segment((0, y), (3.6, y), color="ink", width=style.AXIS)
        for x in (0, 0.2, 0.7, 1):
            a.tick((3.6 * x, y), (0, 1))
            a.label((3.6 * x, y), f"{x:g}" if x < 1 else "L", pos="below", size="footnotesize", gap=5)
        for x, n, color in ((red, "1", "accent"), (black, "2", "ink")):
            a.circle((3.6 * x, y + 0.24), 0.17, color=color, width=style.AXIS)
            a.label((3.6 * x, y + 0.24), n, pos="center", size="footnotesize", color=color)
        a.label((-0.45, y), rf"\mathrm{{{name}}}", pos="center")
    a.view(-0.8, 3.9, -0.15, 2.7)
    f = ph.Frame(b, (0, 1), (0, 1), box=(0, 0, 2.6, 2.6))
    f.axes("x_1/L", "x_2/L", "", "", xticks=(0, 0.2, 0.7, 1), yticks=(0, 0.2, 0.7, 1), over=(0.15, 0.15))
    b.segment(f(0, 0), f(1, 1), color="ink", width=style.CTRL, dash="dashed")
    b.segment(f(0.2, 0.7), f(0.7, 0.2), color="muted", width=style.AXIS, dash="dotted")
    for x, y, n, pos in ((0.2, 0.7, "P", "above right"), (0.7, 0.2, "P'", "above right")):
        f.point(x, y, color="accent", r=2.6)
        b.label(f(x, y), rf"\mathrm{{{n}}}", pos=pos, gap=3)
    a.caption, b.caption = "on the line", "in the plane"
