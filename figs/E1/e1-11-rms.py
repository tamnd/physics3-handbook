"""E1, Chapter 11, fig:lac-rms. The RMS value of a sine wave in three steps, against t/T over two periods: the voltage
V/V0 = cos(w t) (colour), its square cos^2(w t) (solid), the mean of the square over a period, 1/2 (dotted), and the
square root of the mean, 1/sqrt(2) = 0.707 (dashed)."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 2, 801)
V = np.cos(2 * math.pi * TS)
assert abs(float(np.mean(V[:400] ** 2)) - 0.5) < 1e-12 and round(1 / math.sqrt(2), 3) == 0.707

ALT = ("A graph against time over two periods. A cosine curve swings between minus 1 and plus 1. Its square is a "
       "curve that swings between 0 and 1 at twice the rate and is never negative. A dotted horizontal line at 0.5 is "
       "the mean of the square, and a dashed horizontal line at 0.707 is its square root, the RMS value.")


@figure("e1-11-rms", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def rms(c):
    f = ph.Frame(c, (0, 2), (-1.15, 1.15), box=(0, 0, 3.4, 2.0))
    f.axes("t/T", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, -0.5, 0, 0.5, 0.707, 1],
           yticklabels=["-1", "-0.5", "0", "0.5", "0.707", "1"], xat=0, over=(0.25, 0.1))
    f.curve((TS, V), color="accent")
    f.curve((TS, V ** 2), color="ink", width=style.VECTOR)
    f.curve(lambda t: 0.5, color="ink", width=style.CTRL, dash="dotted")
    f.curve(lambda t: 1 / math.sqrt(2), color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(0.62, -0.72), r"V/V_0", pos="right", color="accent")
    c.label(f(1.0, 1.0), r"(V/V_0)^2", pos="above right")
    c.text(f(2.0, 0.5), "mean", pos="right")
    c.label(f(2.0, 1 / math.sqrt(2)), r"V_\mathrm{rms}/V_0", pos="right")
