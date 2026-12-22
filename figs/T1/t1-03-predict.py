"""T1, Chapter 3, fig:hwk-predict. The Predict of the chapter: two cups of tea brought to the same state.

Two panels with the same cup of tea and a thermometer in it, each reading 20 °C at the start and 25 °C at the end.
(a) A spoon stirs the tea hard (a curved arrow round it). (b) The cup stands on a warm plate. The figure does not say
which cup holds more energy: that is the question.
"""

import math

from phb.figlib import FULL, figure, style, tint

TEA = tint("accent", 0.75)
CUP = [(0.0, 0.0), (1.0, 0.0), (1.12, 1.1), (-0.12, 1.1)]
LEVEL = 0.85

ALT = ("Two drawings of the same cup of tea with a thermometer in it. Above each cup the reading goes from 20 to 25 "
       "degrees Celsius. (a) The cup stands on a table, and a spoon stirs the tea; a curved arrow shows it going "
       "round. (b) The cup stands on a warm plate.")


def cup(c):
    k = LEVEL / 1.1
    c.polygon([(0.0, 0.0), (1.0, 0.0), (1.0 + 0.12 * k, LEVEL), (-0.12 * k, LEVEL)], fill=TEA, color=None)
    c.path([CUP[3], CUP[0], CUP[1], CUP[2]], color="ink", width=style.CURVE)
    # the handle starts and ends on the wall of the cup
    wall = lambda y: CUP[1][0] + (CUP[2][0] - CUP[1][0]) * (y - CUP[1][1]) / (CUP[2][1] - CUP[1][1])
    arc = [(1.12 + 0.25 * math.cos(math.radians(t)), 0.6 + 0.25 * math.sin(math.radians(t))) for t in range(80, -81, -5)]
    c.path([(wall(arc[0][1]), arc[0][1])] + arc + [(wall(arc[-1][1]), arc[-1][1])], color="ink", width=style.CURVE)
    # the thermometer, leaning on the rim
    c.rounded_rect(0.72, 0.25, 0.78, 1.55, 0.03, color="ink", width=style.CTRL, fill="white")
    c.path([(0.75, 0.25), (0.75, 1.0)], color="ink", width=1.2)
    c.circle((0.75, 0.23), 0.05, color="ink", width=style.CTRL, fill="ink")
    c.label((0.5, 1.75), r"20\,^\circ\mathrm{C} \to 25\,^\circ\mathrm{C}", pos="center")


@figure("t1-03-predict", size=(FULL, 2.3), panels=2, alt=ALT)
def predict(a, b):
    cup(a)
    a.path([(0.3, 0.2), (0.3, 1.5)], color="ink", width=2.0)
    a.arc((0.3, 0.95), 0.2, 200, 340, color="ink", width=style.VECTOR, arrow="->")
    a.polygon([(-0.4, -0.18), (1.6, -0.18), (1.6, 0.0), (-0.4, 0.0)], fill="white", color="ink", width=style.VECTOR)
    a.text((0.6, -0.18), "table", pos="below", gap=3)
    a.caption = "stirred"
    cup(b)
    b.polygon([(-0.4, -0.18), (1.6, -0.18), (1.6, 0.0), (-0.4, 0.0)], fill=tint("muted", 0.5), color="ink",
              width=style.VECTOR)
    for x in (-0.27, 1.48):
        b.path([(x, 0.05), (x + 0.05, 0.2), (x - 0.05, 0.35), (x, 0.5)], color="ink", width=style.CTRL,
               smooth=True)
    b.text((0.6, -0.18), "warm plate", pos="below", gap=3)
    b.caption = "heated"
