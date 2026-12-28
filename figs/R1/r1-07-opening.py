"""R1, Chapter 7, fig:fvc-opening. The three arrows of the opening, from the departure of the ship at the origin, in
years and light years.

(a) The diagram of S, the frame of the Earth: A to (4, 5), L to (4, 4) along the ray of light, B to (4, 2), with the
two rays of light through the origin dashed.
(b) The diagram of S', which moves at 0.6c: A to (1.25, 3.25), L to (2, 2), B to (3.5, -0.5) (_r1_07). The numbers on
the x' axis sit above it, since B runs below it, and the name of the axis sits above the numbers. Both panels have
one scale on both axes.
"""

from _r1_05 import axes_st, light
from _r1_07 import ARROWS, ARROWS_P

from phb.figlib import FULL, figure, style

X1, TOP, OVER = 4.8, 5.6, 0.25

ALT = ("Two spacetime diagrams side by side, in years and light years, each with three arrows from the origin and "
       "two dashed rays of light. In the first, the diagram of the Earth, arrow A ends at x equal to 4 and c t equal "
       "to 5, arrow L runs along the ray of light to 4 and 4, and arrow B ends at 4 and 2, outside the cone. In the "
       "second, the diagram of a frame that moves at 0.6 c, arrow A ends at 1.25 and 3.25, arrow L at 2 and 2 on "
       "the ray of light, and arrow B at 3.5 and minus 0.5, below the space axis.")


def tick_label(c, p, n, d, pos):
    c.tick(p, n)
    c.label(p, d, pos=pos, size="footnotesize", gap=2.6, tick=True)


@figure("r1-07-opening", size=(FULL, 3.0), panels=2, alt=ALT)
def opening(a, b):
    for c, arrows, p in ((a, ARROWS, ""), (b, ARROWS_P, "'")):
        c.view(-1.0, 5.6, -1.4, TOP + 0.9)
        light(c, (-1.0, -1.0), (5.3, 5.3))
        light(c, (1.2, -1.2), (-1.0, 1.0))
        axes_st(c, -0.6, X1, -0.6 if not p else -1.0, TOP, xname="", yname="", over=OVER)
        c.text((X1 + OVER, 0.0), f"$x{p}$ (light years)", pos="above left", gap=3 if not p else 13)
        c.text((0.0, TOP + OVER), f"$ct{p}$ (years)", pos="right", gap=4)
        for x in (2, 4):
            tick_label(c, (float(x), 0.0), (0, 1), str(x), "below" if not p else "above")
        for y in (2, 4):
            tick_label(c, (0.0, float(y)), (1, 0), str(y), "left")
        for k, q in arrows.items():
            color = "accent" if k == "A" else "ink"
            c.path([(0.0, 0.0), q], color=color, width=style.VECTOR, arrow="->")
        xa, xl, xb = arrows["A"], arrows["L"], arrows["B"]
        c.text(xa, "$A$", pos="above", color="accent", gap=3)
        c.text(xl, "$L$", pos="below right", gap=3)
        c.text(xb, "$B$", pos="right", gap=3)
        c.point((0.0, 0.0), color="ink", r=2.2)
    a.caption = "the frame of the Earth"
    b.caption = "a frame at $0.6c$"
