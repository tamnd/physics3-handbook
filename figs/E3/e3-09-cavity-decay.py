"""E3, Chapter 9, fig:fpi-cavity-decay. Light that leaks out of a cavity after the source is switched off
(eq:fpi-storage, ex:fpi-ligo-arm).

(a) The stored energy W/W_0 for R1 R2 = 0.90 against the time t in round trips, 0 to 30: the steps 0.90^floor(t),
    and the smooth dashed curve exp(-t/tau) with tau = 2L / (c (1 - R1 R2)) = 1 / 0.10 = 10 round trips. The level
    1/e and t = tau are marked with dotted lines. (The steps lie a little below the curve: 0.90 < e^-0.1 = 0.905.)
(b) One arm of LIGO, L = 3994.5 m, finesse 450: the free spectral range c / (2L) = 37.53 kHz, the width of a peak
    37.53 kHz / 450 = 83.4 Hz, and tau = 1 / (2 pi 83.4 Hz) = 1.908 ms (1.91 ms in ex:fpi-ligo-arm, 1.9 ms in the
    caption; asserted). The power P/P_0 = exp(-t/tau) against t in ms, 0 to 8, with t = tau marked at 1/e.
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import C
from phb.figlib import figure, style
from phb.figlib import physics as ph

RR = 0.90
TAU_A = 1 / (1 - RR)
assert round(TAU_A, 6) == 10.0

L_ARM, FIN = 3994.5, 450
FSR_ARM = C / (2 * L_ARM)
WIDTH_ARM = FSR_ARM / FIN
TAU_B = 1 / (2 * math.pi * WIDTH_ARM) * 1e3          # ms
assert round(FSR_ARM / 1e3, 2) == 37.53 and round(WIDTH_ARM, 1) == 83.4
assert round(TAU_B, 2) == 1.91 and round(TAU_B, 1) == 1.9
E1 = 1 / math.e

BOX = (0.0, 0.0, 2.55, 1.45)

ALT = ("Two graphs of light that leaks out of a cavity, from 1 down to 0. (a) The stored energy against the time in "
       "round trips, from 0 to 30, for R1 R2 = 0.90: a staircase that falls by the factor 0.90 at each round trip, "
       "and close to it a smooth dashed curve, e to the minus t over tau with tau = 10 round trips. Dotted lines "
       "mark the level 1 over e and the time 10. (b) One arm of LIGO: the power that leaves against the time in "
       "milliseconds, from 0 to 8, a smooth falling curve. Dotted lines mark the level 1 over e, reached at "
       "tau = 1.9 milliseconds.")


def mark_e(c, f, t):
    """Dotted lines from the axes to the point (t, 1/e)."""
    c.segment(f(0, E1), f(t, E1), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(f(t, 0), f(t, E1), color="muted", width=style.CONSTR, dash="dotted")


@figure("e3-09-cavity-decay", size=(W(1.0), 1.95), panels=2, share=False, alt=ALT)
def cavity_decay(a, b):
    # ------------------------------------------------------------------------------------- (a) steps
    f = ph.Frame(a, (0, 30), (0, 1.05), box=BOX)
    f.axes("", r"W/W_0", xticks=[0, 10, 20, 30], yticks=[0, E1, 1], yticklabels=["0", "1/e", "1"], grid=False)
    a.text(f(15, 0) + (0.0, -0.3), "$t$ (round trips)", pos="below", gap=2)
    pts = []
    for k in range(30):
        pts += [f(k, RR ** k), f(k + 1, RR ** k)]
    a.path(pts, color="accent", width=style.VECTOR)
    ts = np.linspace(0, 30, 301)
    f.curve((ts, np.exp(-ts / TAU_A)), color="ink", width=style.CTRL, dash="dashed")
    mark_e(a, f, TAU_A)
    a.label(f(14.0, math.exp(-1.4)), r"\tau = 10", pos="above right", gap=3)
    a.caption = r"$R_1R_2 = 0.90$"
    # ------------------------------------------------------------------------------------- (b) LIGO arm
    g = ph.Frame(b, (0, 8), (0, 1.05), box=BOX)
    g.axes("", r"P/P_0", xticks=[0, 2, 4, 6, 8], yticks=[0, E1, 1], yticklabels=["0", "1/e", "1"],
           grid=False)
    b.text(g(4, 0) + (0.0, -0.3), "$t$ (ms)", pos="below", gap=2)
    tb = np.linspace(0, 8, 321)
    g.curve((tb, np.exp(-tb / TAU_B)), color="accent", width=style.CURVE)
    mark_e(b, g, TAU_B)
    b.point(g(TAU_B, E1), r=1.6)
    b.label(g(TAU_B, E1), r"\tau = 1.9\ \mathrm{ms}", pos="above right", gap=3)
    b.caption = "one arm of LIGO"
