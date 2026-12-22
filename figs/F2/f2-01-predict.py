"""F2, Chapter 1, fig:msr-predict. Two pairs of results, each as a point with a bar of one standard uncertainty.

(a) The mass of a bag: 497 g and 503 g, each with u = 3 g. (b) The length of a desk: 1502.0 mm and 1504.0 mm, each with
u = 0.5 mm. The two panels draw the bars at the same length on the page, 3 g and 0.5 mm, so that the reader judges
the gap in units of u: 6 g is 2u in (a), 2.0 mm is 4u in (b) (asserted).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PAIRS = {"a": ((497.0, 503.0), 3.0, "m", "g", (488, 512), (490, 495, 500, 505, 510), "{:.0f}"),
         "b": ((1502.0, 1504.0), 0.5, "L", "mm", (1501.0, 1505.0), (1501, 1502, 1503, 1504, 1505), "{:.0f}")}
assert (PAIRS["a"][0][1] - PAIRS["a"][0][0]) / PAIRS["a"][1] == 2
assert (PAIRS["b"][0][1] - PAIRS["b"][0][0]) / PAIRS["b"][1] == 4

W = 2.1   # the length of each line on the page, inches

ALT = ("Two panels, each a line with two dots, one above the other, and a bar of one standard uncertainty on each side "
       "of each dot. (a) A line of mass from 490 g to 510 g with the results 497 g and 503 g, each with a bar of 3 g; "
       "the two bars meet at 500 g. (b) A line of length from 1501 mm to 1505 mm with the results 1502.0 mm and "
       "1504.0 mm, each with a bar of 0.5 mm; the two bars are far apart.")


def pair(c, key):
    vals, u, q, unit, (x0, x1), ticks, f = PAIRS[key]

    def X(v):
        return (v - x0) * W / (x1 - x0)

    c.path([(0, 0), (W + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in ticks:
        c.tick((X(t), 0), (0, 1))
        c.label((X(t), 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((W + 0.15, 0), ph.quantity(q, unit), pos="right", gap=3)
    for k, v in enumerate(vals):
        y = 0.35 + 0.3 * k
        ph.errorbars(c, [X(v)], [y], xerr=u * W / (x1 - x0))
        c.text((X(v + u) + 0.07, y), (f"{v:.0f} " if unit == "g" else f"{v:.1f} ") + unit, pos="right")


@figure("f2-01-predict", size=(FULL, 1.5), panels=2, share=False, alt=ALT)
def predict(a, b):
    pair(a, "a")
    a.caption = "the mass of a bag"
    pair(b, "b")
    b.caption = "the length of a desk"
