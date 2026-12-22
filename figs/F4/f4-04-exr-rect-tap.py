"""F4, Chapter 4, fig:dlt-exr-rect-tap. A rectangle and half a sine of 1.0 ms with the same impulse (exr:dlt-rect-tap).

|F~|/J for the rectangle, |sin(w tau/2)/(w tau/2)| (ink), and for the half sine, |pi^2 cos(w tau/2)/(pi^2 - (w tau)^2)|
(accent), tau = 1.0 ms, w = 2 pi nu, against nu in kHz from 0 to 5. The rectangle stays within 1 % to 78.1 Hz and the
half sine to 103.6 Hz (asserted by bisection); at 880 Hz they give 0.133 and 0.443 (asserted). The dashed line marks
880 Hz.
"""

import math

import numpy as np
from _f4_04 import halfsine_spec

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU = 1.0e-3


def rect(nu):
    return np.abs(np.sinc(np.asarray(nu, float) * TAU))


def edge(fn):
    lo, hi = 1.0, 400.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fn(mid) > 0.99 else (lo, mid)
    return lo


assert round(edge(rect), 1) == 78.1 and round(edge(lambda n: halfsine_spec(n, TAU)), 1) == 103.6
assert round(float(rect(880.0)), 3) == 0.133 and round(float(halfsine_spec(880.0, TAU)), 3) == 0.443
assert abs(float(rect(500.0)) - 2 / math.pi) < 1e-12
NU = np.linspace(0, 5000, 2001)

ALT = ("A graph against the frequency from 0 to 5 kilohertz of two curves that start at 1: an ink curve that falls "
       "to zero at 1 kilohertz and goes on in low lobes, and a coloured curve that falls more slowly, reaches zero "
       "at 1.5 kilohertz and has smaller lobes after it. A dashed vertical line marks 880 hertz.")


@figure("f4-04-exr-rect-tap", size=(WIDE, 1.8), alt=ALT)
def exr_rect_tap(c):
    f = ph.Frame(c, (0, 5), (0, 1.1), box=(0, 0, 3.6, 1.6))
    f.axes("\\nu", "|\\tilde{F}|/J", "kHz", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1], grid=False)
    c.path([f(0.88, 0.0), f(0.88, 1.1)], color="muted", width=style.CTRL, dash="dashed")
    f.curve((NU / 1e3, rect(NU)), color="ink", width=style.CURVE)
    f.curve((NU / 1e3, halfsine_spec(NU, TAU)), color="accent", width=style.CURVE)
    c.label(f(0.88, 1.05), "880\\,\\mathrm{Hz}", pos="right", size="small")
