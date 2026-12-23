"""T1, Chapter 10, fig:fre-predict. The question before the chapter: three boxes in a room at 20 °C.

(a) 1 kg of water at 40 °C, (b) a bottle of 10 L of air at 20 °C and 200 bar, (c) the same bottle pumped empty. A
drawing, not to scale. The answers, asserted: 2.73 kJ, 861 kJ and 1.0 kJ of available work.
"""

import math

from _t1_10 import GREY, PALE, available, rect

from phb.figlib import FULL, figure, style, tint

PV = 200 * 100.0 * 10 / 1000                       # kJ
assert round(available(40), 2) == 2.73 and round(PV * math.log(200) - (PV - 1.0)) == 861 and 100 * 0.010 == 1.0

ALT = ("Three drawings in a room at 20 degrees Celsius. (a) An open pot with one kilogram of water at 40 degrees. "
       "(b) A steel bottle with a valve, full of dots that stand for air, 10 litres at 200 bars and 20 degrees. "
       "(c) The same bottle with nothing inside, a pressure of zero.")


def bottle(c, full):
    w, h, t = 0.28, 1.05, 0.05
    out = [(-w, 0), (w, 0), (w, h), (0.09, h + 0.2), (0.09, h + 0.3), (-0.09, h + 0.3), (-0.09, h + 0.2), (-w, h)]
    c.polygon(out, fill=GREY, color="ink", width=style.VECTOR)
    a = w - t
    c.polygon([(-a, t), (a, t), (a, h - 0.02), (0.05, h + 0.14), (-0.05, h + 0.14), (-a, h - 0.02)],
              fill=PALE if full else "white", color="ink", width=style.CTRL)
    rect(c, -0.05, h + 0.3, 0.05, h + 0.38, "white", width=style.CTRL)
    c.path([(-0.13, h + 0.41), (0.13, h + 0.41)], color="ink", width=style.CURVE)
    if full:
        for i in range(9):
            for j in range(4):
                x, y = -0.165 + 0.11 * j + 0.03 * math.sin(5 * i + j), 0.13 + 0.105 * i + 0.02 * math.cos(3 * j + i)
                c.circle((x, y), 0.011, color=None, fill="accent")


@figure("t1-10-predict", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def predict(a, b, c):
    rect(a, -0.42, 0.0, 0.42, 0.55, tint("accent", 0.7), color=None)
    a.path([(-0.42, 0.55), (0.42, 0.55)], color="ink", width=style.CONSTR)
    a.path([(-0.42, 0.75), (-0.42, 0), (0.42, 0), (0.42, 0.75)], color="ink", width=style.CURVE)
    a.label((0, 0.37), r"1\,\mathrm{kg}", pos="center", size="footnotesize")
    a.label((0, 0.17), r"40\,^\circ\mathrm{C}", pos="center", size="footnotesize")
    bottle(b, True)
    b.label((0.3, 0.78), r"10\,\mathrm{L}", pos="right", gap=3, size="footnotesize")
    b.label((0.3, 0.55), r"200\,\mathrm{bar}", pos="right", gap=3, size="footnotesize")
    b.label((0.3, 0.32), r"20\,^\circ\mathrm{C}", pos="right", gap=3, size="footnotesize")
    bottle(c, False)
    c.label((0.3, 0.78), r"10\,\mathrm{L}", pos="right", gap=3, size="footnotesize")
    c.label((0.3, 0.55), r"0\,\mathrm{bar}", pos="right", gap=3, size="footnotesize")
    for k, words in ((a, "warm water"), (b, "air under pressure"), (c, "nothing")):
        k.path([(-0.6, 0), (0.95, 0)], color="ink", width=style.CTRL)
        k.caption = words
