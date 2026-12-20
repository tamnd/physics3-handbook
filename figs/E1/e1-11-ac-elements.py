"""E1, Chapter 11, fig:lac-ac-elements. The voltage V (solid) and the current I (colour) of one part driven by an
alternating source, each over its amplitude, against t/T. (a) A resistor: V and I in step. (b) A coil: V = L dI/dt
peaks a quarter of a period before I. (c) A capacitor: I = C dV/dt peaks a quarter of a period before V."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 1.5, 301)
COS = np.cos(2 * math.pi * TS)
AHEAD = np.cos(2 * math.pi * TS + math.pi / 2)            # a quarter of a period ahead
# the coil: V = L dI/dt with I = cos(2 pi t / T); the derivative of cos is -sin = cos(. + pi/2)
assert np.allclose(-np.sin(2 * math.pi * TS), AHEAD)
PANELS = [("resistor", COS, COS, None), ("coil", AHEAD, COS, "V"), ("capacitor", COS, AHEAD, "I")]

ALT = ("Three graphs of a voltage and a current, each over its amplitude, against time over one period, from 0 to 1.5. "
       "For a resistor the two cosine curves lie on top of each other. For a coil the voltage curve peaks at 0.75 and "
       "the current at 1, so the voltage is a quarter of a period ahead. For a capacitor the current peaks at 0.75 "
       "and the voltage at 1, so the current is a quarter of a period ahead.")


@figure("e1-11-ac-elements", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def ac_elements(a, b, c):
    for cv, (name, v, i, ahead) in zip((a, b, c), PANELS):
        f = ph.Frame(cv, (0, 1.5), (-1.3, 1.3), box=(0, 0, 2.0, 1.6))
        f.axes("t/T", "", xticks=[0, 0.5, 1, 1.5], yticks=[-1, 0, 1], xat=0, over=(0.2, 0.15))
        f.curve((TS, v), color="ink", width=style.VECTOR)
        f.curve((TS, i), color="accent")
        if ahead is None:
            cv.label(f(0.5, -1.0), "V, I", pos="below")
        else:
            first, second = ("V", "I") if ahead == "V" else ("I", "V")
            cv.label(f(0.75, 1.0), first, pos="above", color="accent" if first == "I" else "ink")
            cv.label(f(1.0, 1.0), second, pos="above right", color="accent" if second == "I" else "ink")
            cv.arrow(f(0.75, -1.15), f(1.0, -1.15), color="ink", width=style.CTRL)
            cv.label(f(0.875, -1.15), r"T/4", pos="below")
        cv.caption = name
