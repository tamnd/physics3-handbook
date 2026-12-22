"""F3, Chapter 14, fig:fsr-exr-clipped. A sine that is too large for an amplifier, clipped at +-1.

The input 1.5 sin(omega t) (dashed) and the output, cut off at +-1 (accent), over one and a half periods. The output
is odd and has half-wave symmetry, so it has only odd sine harmonics: b_1 = 1.171 and b_3 = 0.176 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 1.5, 1501)
IN = 1.5 * np.sin(2 * math.pi * T)
OUT = np.clip(IN, -1, 1)
_t = (np.arange(200000) + 0.5) / 200000
_s = np.clip(1.5 * np.sin(2 * math.pi * _t), -1, 1)
assert abs(2 * np.mean(_s * np.sin(2 * math.pi * _t)) - 1.1713) < 1e-4
assert abs(2 * np.mean(_s * np.sin(6 * math.pi * _t)) - 0.1757) < 1e-4
assert abs(2 * np.mean(_s * np.sin(4 * math.pi * _t))) < 1e-9

ALT = ("A graph of voltage against time over one and a half periods. A dashed sine of amplitude 1.5 is the input. "
       "The output in the accent colour follows it until it reaches plus or minus 1, stays flat there, and follows "
       "the sine again on the way back, so its tops and bottoms are cut off.")


@figure("f3-14-exr-clipped", size=(3.6, 1.9), alt=ALT)
def clipped(c):
    f = ph.Frame(c, (0, 1.5), (-1.7, 1.7), box=(0, 0, 3.0, 1.5))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5), yticks=(-1.5, -1, 0, 1, 1.5), xat=-1.7)
    c.path([f(0, 0), f(1.5, 0)], color="light", width=style.GRID)
    c.label(f(0, 1.7) + (0, 0.15), r"V\;(\mathrm{V})", pos="right", gap=2)
    c.label(f(1.5, -1.7) + (0.2, 0), r"t/T", pos="right", gap=2)
    f.curve((T, IN), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, OUT), color="accent", width=style.VECTOR)
