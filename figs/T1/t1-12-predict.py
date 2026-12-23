"""T1, Chapter 12, fig:phs-predict. A steel cylinder of carbon dioxide for a soda machine at home, with a pressure
gauge on its valve, in a kitchen at 20 °C, and beside it a full bottle of soda and an empty one.

A drawing, not to scale. The needle of the gauge points to no number, since the reading is the question of the
section Predict of the chapter; sec:phs-phases and ex:phs-cylinder answer it.
"""

import math

from _t1_12 import STEEL, WATER

from phb.figlib import figure, style

ALT = ("A tall steel cylinder labelled CO2 stands on a kitchen bench. On its valve at the top sits a round pressure "
       "gauge with a scale and a needle, but no numbers. Beside it stand two plastic bottles of soda water, one "
       "full and one empty. A label reads 20 °C, the temperature of the kitchen.")


def bottle(c, x, y, w, h, fill):
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.68 * h), (x + w / 5, y + 0.84 * h), (x + w / 5, y + h),
           (x - w / 5, y + h), (x - w / 5, y + 0.84 * h), (x - w / 2, y + 0.68 * h)]
    c.polygon(pts, fill=fill, color="ink", width=style.CTRL)


@figure("t1-12-predict", size=(3.7, 2.4), alt=ALT)
def predict(c):
    c.path([(-0.4, 0.0), (4.2, 0.0)], color="ink", width=style.VECTOR)
    c.rounded_rect(0.0, 0.0, 0.8, 2.4, 0.25, fill=STEEL, color="ink", width=style.VECTOR)
    c.label((0.4, 1.2), r"\mathrm{CO_2}", pos="center")
    c.polygon([(0.28, 2.4), (0.52, 2.4), (0.52, 2.65), (0.28, 2.65)], fill=STEEL, color="ink", width=style.CTRL)
    c.path([(0.52, 2.55), (0.85, 2.55)], color="ink", width=style.VECTOR)
    gx, gy, gr = 1.15, 2.55, 0.3
    c.circle((gx, gy), gr, fill="white", color="ink", width=style.VECTOR)
    for k in range(9):
        a = math.radians(210 - 30 * k)
        c.path([(gx + 0.8 * gr * math.cos(a), gy + 0.8 * gr * math.sin(a)),
                (gx + gr * math.cos(a), gy + gr * math.sin(a))], color="ink", width=style.CTRL)
    a = math.radians(100)
    c.path([(gx, gy), (gx + 0.75 * gr * math.cos(a), gy + 0.75 * gr * math.sin(a))], color="series5",
           width=style.VECTOR)
    c.circle((gx, gy), 0.03, fill="ink", color="ink", width=style.CTRL)
    bottle(c, 2.2, 0.0, 0.45, 1.5, WATER)
    bottle(c, 3.3, 0.0, 0.45, 1.5, "white")
    c.text((2.2, 0.0), "full", pos="below", gap=3)
    c.text((3.3, 0.0), "empty", pos="below", gap=3)
    c.label((3.6, 2.6), r"20\,^\circ\mathrm{C}", pos="center")
