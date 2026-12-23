"""T1, Chapter 13, fig:rgs-predict. The Predict of the chapter: three bottles with the same density of moles.

Three equal steel bottles with 10 mol of helium, nitrogen and carbon dioxide for each litre at 300 K, each with a
gauge without a reading. The dashed line below them gives the ideal pressure nRT/V = 249 bar, asserted here.
"""

import math

from _t1_13 import R, STEEL, arc

from phb.figlib import WIDE, figure, style, tint

assert round(1e4 * R * 300 / 1e5) == 249

ALT = ("Three equal steel bottles side by side, labelled helium, nitrogen and carbon dioxide. Each has a round gauge "
       "on its neck, and the gauge shows a question mark instead of a needle. Under the bottles: 10 moles for each "
       "litre, 300 kelvin, and the ideal pressure of 249 bar.")


@figure("t1-13-predict", size=(WIDE, 2.3), alt=ALT)
def predict(c):
    for k, (name, col) in enumerate((("helium", "series1"), ("nitrogen", "series3"), ("carbon dioxide", "series5"))):
        x = 1.35 * k
        body = [(x - 0.27, 0), (x + 0.27, 0), (x + 0.27, 0.95)] + arc(x, 0.95, 0.27, 0, 75, 10)[1:]
        body += [(x + 0.07, 1.36), (x - 0.07, 1.36)] + arc(x, 0.95, 0.27, 105, 180, 10)
        c.polygon(body, fill=tint(col, 0.75), color="ink", width=style.VECTOR)
        c.polygon(arc(x, 1.55, 0.2, 0, 360, 40), fill="white", color="ink", width=style.VECTOR)
        for d in range(-120, 121, 40):
            s, w = math.sin(math.radians(d)), math.cos(math.radians(d))
            c.path([(x + 0.165 * s, 1.55 + 0.165 * w), (x + 0.2 * s, 1.55 + 0.2 * w)], color="ink", width=style.CONSTR)
        c.text((x, 1.55), "?", pos="center")
        c.path([(x - 0.27, 0.05), (x + 0.27, 0.05)], color=STEEL, width=style.CTRL)
        c.text((x, 0), name, pos="below", gap=4)
    c.label((1.35, -0.32), r"10\ \mathrm{mol/L}\,,\ 300\ \mathrm{K}\,,\ RT/V_\mathrm{m} = 249\ \mathrm{bar}",
            pos="below", gap=2)
