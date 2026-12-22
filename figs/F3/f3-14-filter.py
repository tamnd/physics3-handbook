"""F3, Chapter 14, fig:fsr-filter. A smooth filter removes most of the overshoot, and the jump gets wider.

The square wave with harmonics up to N = 19. (a) Near the jump: the plain sum S_19 overshoots by 0.0899 of the jump;
with each harmonic n times the factor sigma_n = sin(pi n/20)/(pi n/20), the overshoot is 0.0117 of the jump (asserted),
and the rise from 10 to 90 percent of the jump takes 0.041 T in place of 0.022 T. (b) The factors: 1 for each harmonic
of S_19, and sigma_n, which falls from 1 to 0.05 at n = 19.
"""

import math

import numpy as np
from _f3_14 import partial

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 19


def sigma(n):
    return math.sin(math.pi * n / (N + 1)) / (math.pi * n / (N + 1))


T = np.linspace(-0.25, 0.25, 20001)
PLAIN = partial("square", N, T)
SMOOTH = partial("square", N, T, weight=sigma)


def rise(s):
    return T[np.argmax(s > 0.8)] - T[np.argmax(s > -0.8)]


assert abs((PLAIN.max() - 1) / 2 - 0.0899) < 1e-4 and abs((SMOOTH.max() - 1) / 2 - 0.0117) < 1e-4
assert abs(rise(PLAIN) - 0.022) < 1e-3 and abs(rise(SMOOTH) - 0.041) < 1e-3 and abs(sigma(19) - 0.0524) < 1e-4

ALT = ("Two panels. (a) The square wave near its jump at t = 0, from minus a quarter to a quarter of a period. "
       "The plain sum up to the 19th harmonic, a dashed curve, overshoots to 1.18 and ripples. The filtered "
       "sum, in the accent colour, rises a little more slowly through the jump and reaches only 1.02, with almost "
       "no ripple. (b) The factors for the odd harmonics 1 to 19: grey dots at 1 for the plain sum, and accent "
       "dots that fall from 1 at n = 1 to 0.05 at n = 19.")


@figure("f3-14-filter", size=(FULL, 2.3), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def filt(a, b):
    f = ph.Frame(a, (-0.25, 0.25), (-1.35, 1.35), box=(0, 0, 2.5, 1.8))
    f.axes("", "", xticks=(-0.25, 0, 0.25), yticks=(-1, 0, 1), xat=-1.35, yat=-0.25)
    a.path([f(-0.25, 0), f(0.25, 0)], color="light", width=style.GRID)
    a.label(f(-0.25, 1.35) + (0, 0.2), r"s/A", pos="right", gap=2)
    a.label(f(0.25, -1.35) + (0.2, 0), r"t/T", pos="right", gap=2)
    f.curve((T[::10], PLAIN[::10]), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T[::10], SMOOTH[::10]), color="accent", width=style.CURVE)
    a.label(f(0.035, 1.18), r"S_{19}", pos="above right", gap=2)
    a.label(f(0.16, 0.93), r"\text{filtered}", pos="below", color="accent", gap=3)
    a.caption = "near the jump"

    g = ph.Frame(b, (0, 21), (0, 1.15), box=(0, 0, 1.8, 1.8))
    g.axes("", "", xticks=(1, 5, 9, 13, 17), yticks=(0, 0.5, 1))
    b.label(g(0, 1.15) + (0, 0.2), r"\text{factor}", pos="right", gap=2)
    b.label(g(21, 0) + (0.2, 0), r"n", pos="right", gap=2)
    for n in range(1, N + 1, 2):
        b.point(g(n, 1.0), color="ink", r=1.4)
        b.path([g(n, 0), g(n, sigma(n))], color="accent", width=style.CTRL)
        b.point(g(n, sigma(n)), color="accent", r=1.6)
    b.label(g(12, sigma(12)), r"\sigma_n", pos="above right", color="accent", gap=4)
    b.caption = "the factors"
