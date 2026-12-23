"""F4, Chapter 7, fig:sep-exr-block (exr:sep-block). The aluminium rod at 20 C with its ends dipped in ice water.

b_n = 80 K/(n pi) for odd n, tau1 = 93.145 s. (a) The start (dashed) and the sums of the first 2, 5 and 25 odd terms
(the last in accent), at t = 0: their highest points are 24.008, 23.647 and 23.582 C, near the ends (asserted). (b) The
profile after 10, 30 (accent) and 60 s from 200 odd terms; the middle reads 19.972, 17.987 and 13.346 C (asserted).
"""

import math

import numpy as np
from _f4_07 import L_AL, TAU1, fixed

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 3001)
XC = 100 * X
B = [80 / (n * math.pi) if n % 2 else 0.0 for n in range(1, 400)]
SUMS = {k: fixed(X, 0.0, B[:2 * k - 1]) for k in (2, 5, 25)}
assert [round(float(SUMS[k].max()), 3) for k in (2, 5, 25)] == [24.008, 23.647, 23.582]
PROF = {t: fixed(X, t, B) for t in (10, 30, 60)}
assert [round(float(PROF[t][1500]), 3) for t in (10, 30, 60)] == [19.972, 17.987, 13.346]

ALT = ("(a) Temperature along a rod 30 centimetres long at the start. The dashed start is flat at 20 degrees and drops "
       "to 0 at both ends. Three wavy sums of sines follow it; the sum with the most terms (highlighted) wiggles least "
       "but still overshoots to about 23.6 degrees next to each end. (b) The profile after 10, 30 (highlighted) and 60 "
       "seconds: smooth arches that sink and round off, with the middle at about 20, 18 and 13 degrees.")


@figure("f4-07-exr-block", size=(WIDE, 1.8), panels=2, ratios=(1.6, 1.6), share=False, alt=ALT)
def exr_block(a, b):
    f = ph.Frame(a, (0, 30), (0, 27), box=(0, 0, 1.45, 1.35))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 10, 20], grid=False)
    f.curve(([0, 0, 30, 30], [0, 20, 20, 0]), color="ink", width=style.VECTOR, dash="dashed")
    for k in (2, 5, 25):
        f.curve((XC, SUMS[k]), color="accent" if k == 25 else "ink", width=style.CURVE if k == 25 else style.VECTOR)
    a.caption = "the sums at the start"

    g = ph.Frame(b, (0, 30), (0, 27), box=(0, 0, 1.45, 1.35))
    g.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 10, 20], grid=False)
    for t in (10, 30, 60):
        g.curve((XC, PROF[t]), color="accent" if t == 30 else "ink", width=style.CURVE if t == 30 else style.VECTOR)
    b.caption = "later"
