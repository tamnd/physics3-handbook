"""E3, Chapter 10, fig:dif-pinhole-axis. The irradiance on the axis behind a pinhole of radius b = 0.50 mm (1.0 mm
across), LAM = 650 nm, relative to the open beam, against the distance L from 0.05 to 10 m on a logarithmic scale
(eq:dif-axis): I_P/I_A = 4 sin^2(pi N_F / 2) with N_F = b^2 / (lambda L) (solid). The plot runs on u = log10(L);
the curve is sampled on 2401 points equally spaced in u, which gives over 100 points per swing even at 0.05 m,
where N_F = 7.7 changes fastest. The dashed curve is the far form (pi N_F)^2, the centre of the Airy pattern of
the hole, drawn only where it is below 4.2 (L > 0.59 m).

The number of zones the hole holds is written over the peaks and zeros: "1 zone" over the first peak, at
L = b^2/lambda = 0.385 m, and 2 to 6 over the next zeros and peaks, at L = 0.192, 0.128, 0.0962, 0.0769 and
0.0641 m (N_F = 6 lies inside the range). Asserted: the peaks at 0.385 and 0.128 m, the zero at 0.192 m, the
irradiance 0.354 at 2.0 m and the far form 0.365 there, and the highest sample of the curve beyond 0.2 m lies within
2 mm of 0.385 m.
"""

import math

import numpy as np

from _e3_10 import LAM, W, hole_axis
from phb.figlib import figure, style
from phb.figlib import physics as ph

B = 0.50e-3
L0, L1 = 0.05, 10.0
YT = 4.2


def nf(L):
    return B * B / (LAM * np.asarray(L, float))


LZ = [B * B / (n * LAM) for n in range(1, 7)]            # where the hole holds n zones
assert round(LZ[0], 3) == 0.385 and round(LZ[2], 3) == 0.128 and round(LZ[1], 3) == 0.192
assert L0 < LZ[5] < L1 and round(LZ[5], 4) == 0.0641
assert round(float(hole_axis(nf(2.0))), 3) == 0.354 and round(float((math.pi * nf(2.0)) ** 2), 3) == 0.365
assert abs(float(hole_axis(1.0)) - 4) < 1e-12 and float(hole_axis(2.0)) < 1e-24

US = np.linspace(math.log10(L0), math.log10(L1), 2401)
IS = hole_axis(nf(10 ** US))
_far = US > math.log10(0.2)
assert abs(10 ** US[_far][np.argmax(IS[_far])] - LZ[0]) < 0.002
LFAR = B * B * math.pi / (LAM * math.sqrt(YT))          # the far form is 4.2 here
assert round(LFAR, 2) == 0.59

ALT = ("A graph of the irradiance on the axis behind a pinhole, relative to the open beam, from 0 to 4.2, against "
       "the distance L on a logarithmic scale from 0.05 to 10 metres. From the right, the solid curve rises slowly "
       "from near zero to a peak of 4 at 0.385 metres, marked 1 zone; to the left it falls to zero, rises to 4 "
       "again, and swings ever faster between 0 and 4. The peaks and zeros are numbered 2 to 6 by the zones the "
       "hole holds: zeros at 2, 4 and 6, peaks at 3 and 5. A dashed curve, the centre of the far pattern, follows "
       "the solid one on the right and climbs above it towards the first peak.")


@figure("e3-10-pinhole-axis", size=(W(1.0), 2.25), alt=ALT)
def pinhole_axis(c):
    f = ph.Frame(c, (math.log10(L0), math.log10(L1)), (0.0, YT), box=(0.0, 0.0, 4.3, 1.75))
    f.axes("L", r"I_P/I_A", "m", xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"], yticks=[0, 1, 2, 3, 4],
           grid=False, over=(0.25, 0.15))
    for i0 in range(0, len(US) - 1, 400):
        f.curve((US[i0:i0 + 401], IS[i0:i0 + 401]), color="accent", width=style.CURVE)
    uf = np.linspace(math.log10(LFAR), math.log10(L1), 300)
    f.curve((uf, (math.pi * nf(10 ** uf)) ** 2), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(math.log10(LZ[0]), 4.0), "1 zone", pos="above", gap=2.5)
    for n in range(2, 7):
        c.label(f(math.log10(LZ[n - 1]), 4.0), str(n), pos="above", gap=2.5, size="footnotesize")
