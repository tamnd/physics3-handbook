"""M2, Chapter 6, fig:weq-predict. The two questions of the Predict part of index.md.

(a) Two pulses on one rope, a tall one and a low one of the same width, both sent to the right toward a wall. (b) The
end of the same rope moved up and down once, slowly and quickly, which gives a wide and a narrow pulse. The shapes are
drawn, not computed; the answers are in sec:weq-string and sec:weq-dalembert.
"""

import numpy as np

from _m2_06 import gauss

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two drawings of a rope that ends at a wall on the right. (a) A tall pulse and a low pulse of the same width "
       "on the same rope, both moving to the right. (b) Two ropes whose left ends were moved up and down once, one "
       "slowly and one quickly; the slow motion made a wide pulse and the quick motion a narrow one.")


def rope(c, y0, pulses):
    xs = np.linspace(0, 4, 300)
    ys = y0 + sum(h * gauss(xs - x0, w) for x0, h, w in pulses)
    c.path(list(zip(xs, ys)), color="ink", width=1.4)
    ph.wall(c, 4.0, y0 - 0.3, y0 + 0.5, side="right")


@figure("m2-06-predict", size=(FULL, 1.6), panels=2, share=False, alt=ALT)
def predict(a, b):
    rope(a, 0, [(0.9, 0.45, 0.22), (2.4, 0.18, 0.22)])
    for x0, h in ((0.9, 0.45), (2.4, 0.18)):
        a.arrow((x0 + 0.1, h + 0.12), (x0 + 0.6, h + 0.12), color="ink")
    a.text((0.9, -0.05), "tall", pos="below")
    a.text((2.4, -0.05), "low", pos="below")
    a.view(-0.2, 4.4, -0.45, 0.75)
    a.caption = "two heights"

    rope(b, 0.55, [(1.6, 0.28, 0.45)])
    rope(b, -0.35, [(1.6, 0.28, 0.12)])
    for y0, word in ((0.55, "slow"), (-0.35, "fast")):
        b.arrow((0.0, y0 - 0.15), (0.0, y0 + 0.25), color="ink", both=True)
        b.text((0.0, y0 - 0.17), word, pos="below")
    b.view(-0.4, 4.4, -0.7, 1.05)
    b.caption = "two shakes"
