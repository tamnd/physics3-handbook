"""T1, Chapter 8, fig:ent-free-expansion. The entropy count for a mole of gas that doubles its volume at 300 K, in two ways.

The gas gains R ln 2 = 5.763 J/K in both. (a) Slowly: the bath gives 1729 J at 300 K, so it loses 5.763 J/K, and no
entropy is made. (b) Through a valve: nothing outside changes, and all of it is made. Asserted: these numbers.
"""

import math

from _t1_08 import PALE, SOFT, R, rect

from phb.figlib import WIDE, figure, style

GAIN = R * math.log(2)
assert round(GAIN, 2) == 5.76 and round(300 * GAIN) == 1729

ALT = ("Two panels of upright bars, in joules per kelvin, above and below a zero line. (a) The slow expansion: the gas "
       "has a bar of plus 5.76 above the line, the bath one of minus 5.76 below it, and the entropy made is 0. (b) "
       "The expansion through a valve: the gas has a bar of plus 5.76, outside there is 0, and a strongly coloured "
       "bar of 5.76 is the entropy made.")

K = 0.82 / GAIN


def panel(c, vals, texts, names):
    c.path([(0, -1.0), (0, 1.0)], color="ink", width=style.AXIS)
    for j in (-1, 0, 1):
        c.path([(-0.05, K * 5 * j), (0, K * 5 * j)], color="ink", width=style.AXIS)
        c.label((-0.05, K * 5 * j), str(5 * j), pos="left", size="footnotesize", gap=2)
    c.label((0, 1.0), r"\Delta S\ (\mathrm{J/K})", pos="above", size="footnotesize", gap=3)
    for i, (v, t, name) in enumerate(zip(vals, texts, names)):
        x = 0.14 + 0.56 * i
        up = v >= 0
        if abs(v) > 1e-9:
            rect(c, x, 0, x + 0.42, K * v, (PALE, SOFT, "accent")[i])
        c.label((x + 0.21, K * v), t, pos="above" if up else "below", size="footnotesize", gap=2)
        c.text((x + 0.21, 0), name, pos="below" if up else "above", size="footnotesize", gap=3)
    c.path([(0, 0), (1.76, 0)], color="ink", width=style.AXIS)


@figure("t1-08-free-expansion", size=(WIDE, 2.7), panels=2, share=True, alt=ALT)
def free_expansion(a, b):
    panel(a, (GAIN, -GAIN, 0.0), ("+5.76", "-5.76", "0"), ("gas", "bath", "made"))
    panel(b, (GAIN, 0.0, GAIN), ("+5.76", "0", "+5.76"), ("gas", "outside", "made"))
    a.caption, b.caption = "slowly", "through a valve"
