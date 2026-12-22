"""A1, Chapter 7, fig:str-age-history. Estimates of the age of the Earth and of the time the Sun has shone, against
the year of the estimate, on a log scale of time:

- Darwin (1859): about 300 million years for the denudation of the Weald (darwin1859).
- Kelvin (1862), the Sun: most probably less than 100 million years and almost certainly less than 500 million
  (thomson1862sun); drawn as a bar from 100 to 500 million years.
- Kelvin (1862), the cooling Earth: 20 to 400 million years (england2007).
- Kelvin (1897): 20 to 40 million years (england2007).
- Holmes (1913): 1.6 billion years (dalrymple2001).
- Patterson (1956): 4.55 plus or minus 0.07 billion years (patterson1956).
- The oldest solids of the Solar System (2012): 4567.30 million years (connelly2012).

The Sun is in the accent colour, the Earth in ink. The two bars of Kelvin of 1862 are drawn at 1862 and 1866 so that
they do not cover each other. A dashed line marks today's age, 4.57 billion years.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import AGE

XR, YR = (1840.0, 2020.0), (7.0, 10.0)

ALT = ("A plot of age estimates on a log scale from 10 million to 10 billion years against the year of the estimate, "
       "from 1840 to 2020. Darwin's 300 million years for the Weald is a point in 1859. Kelvin's Sun of 1862 is a bar "
       "from 100 to 500 million years, and his cooling Earth of 1862 a bar from 20 to 400 million years. Kelvin's "
       "range of 1897 is a short bar from 20 to 40 million years. Holmes in 1913 is a point at 1.6 billion years, "
       "Patterson in 1956 a point at 4.55 billion years, and the oldest grains of 2012 a point at 4.567 billion "
       "years, on a dashed line for today's age.")


def bar(c, f, x, lo, hi, color):
    p, q = f(x, math.log10(lo)), f(x, math.log10(hi))
    c.path([p, q], color=color, width=style.VECTOR)
    for r in (p, q):
        c.path([r - (0.07, 0), r + (0.07, 0)], color=color, width=style.VECTOR)


@figure("a1-07-age-history", size=(FULL, 2.7), aspect="auto", alt=ALT)
def age_history(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.6))
    f.axes("", "", xticks=[1850, 1900, 1950, 2000], yticks=[7, 8, 9, 10],
           yticklabels=[r"10^7", r"10^8", r"10^9", r"10^{10}"], grid=True)
    c.label(f(XR[0], YR[1]) + (0, 0.35), r"\text{age}\ (\mathrm{yr})", pos="right", gap=4)
    c.label(f(XR[1], YR[0]) + (0.3, 0), r"\text{year}", pos="right", gap=3)
    y = math.log10(AGE)
    c.path([f(XR[0], y), f(XR[1], y)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(1990, y), "today: 4.57 billion years", pos="above left")
    f.point(1859, math.log10(3e8), color="ink", r=2.0)
    c.text(f(1859, math.log10(3e8)), "Darwin", pos="left", gap=3)
    bar(c, f, 1862, 1e8, 5e8, "accent")
    c.text(f(1862, math.log10(5e8)), "Kelvin, Sun", pos="above", color="accent", gap=3)
    bar(c, f, 1866, 2e7, 4e8, "ink")
    c.text(f(1866, 7.75), "Kelvin, Earth", pos="right", gap=4)
    bar(c, f, 1897, 2e7, 4e7, "ink")
    c.text(f(1897, math.log10(3e7)), "Kelvin", pos="right", gap=4)
    f.point(1913, math.log10(1.6e9), color="ink", r=2.0)
    c.text(f(1913, math.log10(1.6e9)), "Holmes", pos="below right", gap=3)
    f.point(1956, math.log10(4.55e9), color="ink", r=2.0)
    c.text(f(1956, math.log10(4.55e9)), "Patterson", pos="below", gap=4)
    f.point(2012, math.log10(AGE), color="ink", r=2.0)
    c.text(f(2012, math.log10(AGE)), "oldest grains", pos="below left", gap=4)
