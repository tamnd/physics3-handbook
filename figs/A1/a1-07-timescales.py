"""A1, Chapter 7, fig:str-timescales. How long each source could keep the Sun shining at today's power, on a log axis
of time in years: a Sun of coal (3e7 J/kg, ex:str-coal), 4900 years; the shrinking Sun, from 0.3 t_KH = 9.4 million
years (a uniform ball) to t_KH = 31 million years (eq:str-kh, ex:str-kh); fusion of a tenth of the mass of the Sun
from hydrogen into helium, at 0.71 percent of the mass turned into energy, 10 billion years. A dashed line marks the
age of the oldest solids of the Solar System, 4.57 billion years (connelly2012).
"""

import math

from phb.figlib import FULL, figure, style

from _a1_07 import AGE, T_COAL, T_KH, T_KH_UNIFORM, T_NUC

assert round(T_COAL, -2) == 4900
assert round(T_KH_UNIFORM / 1e6, 1) == 9.4 and round(T_KH / 1e6) == 31
assert 10.0 < T_NUC / 1e9 < 11.0

X0, X1 = 2.0, 11.0                 # log10 of the years at the ends of the axis
W = 9.0                            # the width of the axis in the drawing
ROWS = [("coal", T_COAL, None, "4900 years"),
        ("contraction", T_KH, T_KH_UNIFORM, "9 to 31 million years"),
        ("fusion", T_NUC, None, "10 billion years")]

ALT = ("Three horizontal bars on a log axis of time from 100 years to 100 billion years. Coal: a short bar to 4900 "
       "years. Contraction: a bar to between 9 and 31 million years. Fusion: a long bar to 10 billion years. A "
       "dashed vertical line at 4.57 billion years marks the age of the Solar System; only the fusion bar reaches "
       "past it.")


def x(t: float) -> float:
    return (math.log10(t) - X0) / (X1 - X0) * W


@figure("a1-07-timescales", size=(FULL, 1.9), aspect="auto", alt=ALT)
def timescales(c):
    c.path([(0, 0), (W + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(int(X0), int(X1) + 1):
        c.tick((x(10 ** k), 0), (0, 1))
        c.label((x(10 ** k), 0), f"10^{{{k}}}", pos="below", gap=2.6, tick=True)
    c.label((W + 0.3, 0), r"t\ (\mathrm{yr})", pos="right", gap=3)
    for j, (name, t, lo, words) in enumerate(ROWS):
        y = 2.4 - 0.75 * j
        c.region([(0, y - 0.22), (x(t), y - 0.22), (x(t), y + 0.22), (0, y + 0.22)], color="accent",
                 k=0.55, edge="accent")
        if lo is not None:
            c.path([(x(lo), y - 0.22), (x(lo), y + 0.22)], color="accent", width=style.VECTOR, dash="dashed")
        c.text((0.1, y), name, pos="right", gap=0)
        # the long labels sit inside their bars, clear of the dashed line of the age
        at = {0: ((x(t), y), "right"), 1: ((3.2, y), "center"), 2: ((5.0, y), "center")}[j]
        c.text(at[0], words, pos=at[1], gap=4)
    xa = x(AGE)
    c.path([(xa, 0), (xa, 3.1)], color="ink", width=style.CTRL, dash="dashed")
    c.text((xa, 3.1), "age of the Solar System", pos="above left", gap=2)
