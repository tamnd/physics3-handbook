"""F4, Chapter 3, fig:ftr-exr-alias-tone. The lines of a tone of 30 kHz and their copies at a rate of 44.1 kHz.

Against nu in kHz from -80 to 80: the lines of the tone at +-30 kHz (accent, height 1) and their copies moved by m x
44.1 kHz inside the range (ink): at -74.1, -58.2, -14.1, 14.1, 58.2 and 74.1 kHz (asserted). The shaded band from
-22.05 to 22.05 kHz holds the copies at -+14.1 kHz only (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NUS, TONE = 44.1, 30.0
COP = sorted(round(s * TONE + m * NUS, 6) for s in (-1, 1) for m in range(-3, 4)
             if m != 0 and abs(s * TONE + m * NUS) <= 80)
assert COP == [-74.1, -58.2, -14.1, 14.1, 58.2, 74.1]
assert [x for x in COP if abs(x) < NUS / 2] == [-14.1, 14.1]

ALT = ("A graph against the frequency from minus 80 to 80 kilohertz. Two coloured lines of height 1 stand at minus "
       "and plus 30 kilohertz. Six dark lines of the same height stand at minus 74.1, minus 58.2, minus 14.1, 14.1, "
       "58.2 and 74.1 kilohertz. A shaded band from minus 22.05 to 22.05 kilohertz holds only the two dark lines at "
       "minus and plus 14.1.")


@figure("f4-03-exr-alias-tone", size=(FULL, 1.6), alt=ALT)
def exr_alias_tone(c):
    f = ph.Frame(c, (-80, 80), (0, 1.25), box=(0, 0, 4.4, 1.4))
    f.axes("\\nu", "", "kHz", "", xticks=[-80, -60, -40, -20, 0, 20, 40, 60, 80], yticks=[0, 1], grid=False)
    h = NUS / 2
    c.region([tuple(f(-h, 0)), tuple(f(h, 0)), tuple(f(h, 1.2)), tuple(f(-h, 1.2))], color="muted", k=0.85)
    for x in COP:
        c.path([f(x, 0), f(x, 1.0)], color="ink", width=style.CURVE)
        c.point(tuple(f(x, 1.0)), r=1.6)
    for x in (-TONE, TONE):
        c.path([f(x, 0), f(x, 1.0)], color="accent", width=style.CURVE)
        c.point(tuple(f(x, 1.0)), r=1.6, color="accent")
    c.label(tuple(f(14.1, 1.0)), "14.1", pos="above right")
    c.label(tuple(f(30.0, 1.0)), "30", pos="above right", color="accent")
