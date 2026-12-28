"""E3, Chapter 11, fig:fop-n-slits. The pattern of N slits, computed, for N = 2, 5 and 20.

The slits are A = 0.05 mm wide, with their centres D = 0.25 mm apart. Each panel is the irradiance against f_x
(mm^-1) from -25 to 25, in units of its value at the centre (N^2 times that of one slit), from eq:fop-n-slits:
I / I(0) = [sin(N pi D f_x) / (N sin(pi D f_x))]^2 sinc^2(pi A f_x), with the envelope sinc^2(pi A f_x) of one slit
dashed. Ticks at the multiples of 4 mm^-1, numbered at the multiples of 8. The orders lie at f_x = 4 m mm^-1, where
the factor of the N slits is 1 (asserted for N = 20 and m = -6 to 6). Between the orders 0 and 1 the factor has
N - 1 zeros, 19 for N = 20 (asserted, by the sign changes of sin(N pi D f_x) between 0 and 1/D). The curves are
sampled at 6001 points, so that the dots of N = 20, 0.4 mm^-1 wide between their zeros, keep their shape. The value
of N stands at the upper right of each frame.
"""

import math

import numpy as np

from _e3_11b import W, nslit, sinc
from phb.figlib import figure, style
from phb.figlib import physics as ph

A, D = 0.05, 0.25                 # mm
NS = (2, 5, 20)
FR = 25.0
BOX = (0.0, 0.0, 7.0, 0.62)
assert all(abs(float(nslit(20, D, 4 * m)) - 1) < 1e-9 for m in range(-6, 7))
assert all(abs(4 * m - m / D) < 1e-12 for m in range(-6, 7))
_t = np.linspace(1e-6, 1 / D - 1e-6, 200001)
_s = np.sign(np.sin(20 * math.pi * D * _t))
assert int(np.count_nonzero(_s[1:] != _s[:-1])) == 19
XT = list(range(-24, 25, 4))
XL = [str(x) if x % 8 == 0 else "" for x in XT]

ALT = ("Three graphs, one above the other, of the pattern of N slits 0.05 millimetres wide with their centres 0.25 "
       "millimetres apart, against the spatial frequency f x from minus 25 to 25 per millimetre, each in units of "
       "its value at the centre, with the dashed envelope of one slit. (a) N = 2: smooth fringes, as wide as the "
       "gaps between them, with tops at the multiples of 4 per millimetre under the envelope. (b) N = 5: the tops "
       "stay at the multiples of 4 but are narrower, with three small humps between each pair. (c) N = 20: sharp "
       "narrow peaks at the multiples of 4, touching the envelope, with a nearly flat floor between them. The peaks "
       "at plus and minus 20 per millimetre fall on the zeros of the envelope in all three.")


@figure("e3-11-n-slits", size=(W(1.0), 3.3), panels=3, cols=1, share=False, alt=ALT)
def n_slits(*panels):
    fs = np.linspace(-FR, FR, 6001)
    env = sinc(math.pi * A * fs) ** 2
    for c, n in zip(panels, NS, strict=True):
        f = ph.Frame(c, (-FR, FR), (0, 1.0), box=BOX)
        f.axes("f_x", r"I/I_0", "mm^{-1}", xticks=XT, xticklabels=XL, yticks=[0, 1], grid=False, over=(0.2, 0.1))
        f.curve((fs, nslit(n, D, fs) * env), color="accent", width=style.CURVE)
        f.curve((fs, env), color="ink", width=style.CURVE, dash="dashed")
        c.label(f(FR, 0.95), f"N = {n}", pos="left", gap=2)
