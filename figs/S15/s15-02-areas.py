"""S15, Chapter 2, fig:wrk-areas (sec:wrk-graphs). Force against distance, no numbers. (a) A constant force F over the
distance d: the shaded rectangle has the area F d, the work. (b) A force that changes (a smooth made-up curve), cut
into ten thin strips; each strip is a rectangle as high as the curve at its middle, and the strips together nearly
fill the area under the curve.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph


def push(x):
    """A made-up force that rises and falls, in the units of the axes."""
    return 0.9 + 1.5 * math.sin(math.pi * x / 4.6) + 0.25 * x


N, X1 = 10, 4.0

ALT = ("Two graphs of force against distance, with no numbers. (a) A level line at the height F from 0 to the distance "
       "d. The rectangle under it is shaded and marked F d. (b) A curve that rises and then falls a little, from 0 to "
       "d. The region under it is cut into ten thin shaded strips, each a narrow rectangle whose top meets the curve "
       "at its middle.")


@figure("s15-02-areas", size=(5.1, 2.0), panels=2, aspect="auto", alt=ALT)
def areas(a, b):
    a.caption = "a constant force"
    fa = ph.Frame(a, (0, 5), (0, 3.6), box=(0, 0, 2.2, 1.5))
    fa.axes(r"\text{distance}", r"\text{force}", xticks=[X1], yticks=[2.0], xticklabels=["d"], yticklabels=["F"],
            grid=False, over=(0.15, 0.12))
    a.region([fa(0, 0), fa(X1, 0), fa(X1, 2.0), fa(0, 2.0)], color="series1", k=style.REGION_STRONG)
    a.path([fa(0, 2.0), fa(X1 + 0.6, 2.0)], color="ink", width=style.CURVE)
    a.path([fa(X1, 0), fa(X1, 2.0)], color="muted", width=style.CTRL, dash="dashed")
    a.label(fa(X1 / 2, 1.0), "F d", pos="center")
    b.caption = "a force that changes"
    fb = ph.Frame(b, (0, 5), (0, 3.6), box=(0, 0, 2.2, 1.5))
    fb.axes(r"\text{distance}", r"\text{force}", xticks=[X1], yticks=[], xticklabels=["d"], grid=False,
            over=(0.15, 0.12))
    dx = X1 / N
    for i in range(N):
        x0 = i * dx
        h = push(x0 + dx / 2)
        b.region([fb(x0, 0), fb(x0 + dx, 0), fb(x0 + dx, h), fb(x0, h)], color="series1", k=style.REGION_STRONG,
                 edge="series1", width=style.CTRL)
    fb.curve(push, 0, X1 + 0.6, color="ink")
