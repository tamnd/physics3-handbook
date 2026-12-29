"""E2, Chapter 5, fig:opa-gbw. The open-loop gain of the MCP6002 [microchip2020mcp6002], a single pole,
A(f) = A_0 / (1 + i f / f_a) with A_0 = 398 000 (112 dB) and f_GBW = A_0 f_a = 1.0 MHz, so f_a = 2.5 Hz; and the
closed loops G = A / (1 + A beta) of eq:opa-loop with 1/beta = 1, 10 and 100, whose corners by eq:opa-bandwidth are
f_GBW beta = 1 MHz, 100 kHz and 10 kHz. Both scales are logarithmic, from 1 Hz to 10 MHz.
"""

import math

from _e2_02 import log_ticks
from _e2_05 import A_TYP, GBW

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F_A = GBW / A_TYP
GAINS = (1, 10, 100)


def a_ol(f: float) -> complex:
    return A_TYP / (1 + 1j * f / F_A)


def closed(f: float, g: float) -> complex:
    a = a_ol(f)
    return a / (1 + a / g)


assert abs(F_A - 2.51) < 0.01
for g in GAINS:
    fc = GBW / g
    assert abs(abs(closed(fc, g)) / (g / math.sqrt(2)) - 1) < 0.01      # 1/sqrt(2) of the flat gain at f_GBW / g
assert abs(abs(a_ol(GBW)) - 1) < 1e-6
assert abs(abs(closed(2e4, 100)) - 44.7) < 0.1 and abs(abs(closed(2e4, 10)) ** 2 - 96.2) < 0.2

ALT = ("A graph of gain against frequency, both on logarithmic scales, the frequency from 1 hertz to 10 megahertz and "
       "the gain from 0.1 to a million. A thick line, the open loop, is flat near 400 000 up to about 2.5 hertz and "
       "then falls by ten for each decade, reaching 1 at 1 megahertz. Three thinner lines, the closed loops with "
       "gains 100, 10 and 1, are flat at their gains and bend down where they meet the thick line, at 10 kilohertz, "
       "100 kilohertz and 1 megahertz; after that they follow it down. A dot on each marks its corner.")


@figure("e2-05-gbw", size=(WIDE, 2.4), alt=ALT)
def gbw(c):
    f = ph.Frame(c, (0, 7), (-1, 6), box=(0, 0, 3.2, 1.9))
    f.axes("f", "|G|", "Hz", "", xticks=[0, 7], xticklabels=["", ""], yticks=[0, 2, 4, 6],
           yticklabels=["1", "100", "10^4", "10^6"], grid=False)
    log_ticks(c, f, 0, 7, -1, {0: "1", 2: "100", 4: "10^4", 6: "10^6"})
    for k in range(0, 8):
        c.path([f(k, -1), f(k, 6)], color="light", width=style.GRID)
    f.curve(lambda x: math.log10(abs(a_ol(10 ** x))), 0, 7, n=400, color="ink", width=style.CURVE * 1.4)
    for g in GAINS:
        f.curve(lambda x, g=g: max(-1.0, math.log10(abs(closed(10 ** x, g)))), 0, 7, n=400, color="accent",
                width=style.CURVE)
        fc = GBW / g
        f.point(math.log10(fc), math.log10(g / math.sqrt(2)), r=1.5, color="accent")
        c.label(f(0.9, math.log10(g)), rf"1/\beta_\mathrm{{f}} = {g}", pos="above", size="footnotesize", gap=2,
                color="accent")
    c.label(f(1.2, math.log10(A_TYP)), r"A_0 = 398\,000", pos="above right", size="footnotesize", gap=2)
    c.label(f(6, 0), r"f_\mathrm{GBW}", pos="above right", size="footnotesize", gap=3)
