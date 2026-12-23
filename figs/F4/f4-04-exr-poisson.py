"""F4, Chapter 4, fig:dlt-exr-poisson. The Poisson sum for a Gaussian of sigma = 0.5 (exr:dlt-poisson).

(a) e^(-t^2/2 sigma^2) (ink) and its samples at the whole numbers -3..3 (dots), against t from -3.5 to 3.5; the sum of
the samples over |n| <= 40 is 1.271342 (asserted). (b) The transform sigma sqrt(2 pi) e^(-sigma^2 w^2/2) (ink, dashed)
and the sum of its copies 2 pi m apart for |m| <= 5 (accent), against w/2 pi from -2 to 2; the sum at w = 0 is
1.271342 too (asserted, to 1e-12), against 1.253314 for one copy.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG = 0.5
S1 = sum(math.exp(-n * n / (2 * SIG ** 2)) for n in range(-40, 41))
ONE = SIG * math.sqrt(2 * math.pi)


def copies(w):
    return sum(ONE * np.exp(-SIG ** 2 * (w - 2 * math.pi * m) ** 2 / 2) for m in range(-5, 6))


assert round(S1, 6) == 1.271342 and abs(float(copies(0.0)) - S1) < 1e-12 and round(ONE, 6) == 1.253314
T = np.linspace(-3.5, 3.5, 701)
U = np.linspace(-2, 2, 801)

ALT = ("(a) A narrow bell of height 1 centred on 0 against t from minus 3.5 to 3.5, with dots at the whole numbers: "
       "one dot at the top, two low dots at minus 1 and 1, and the others on the axis. (b) A dashed bell centred on "
       "0 against the frequency, and a coloured curve that follows it near 0 but repeats it at every whole number, "
       "so that it never falls to zero.")


@figure("f4-04-exr-poisson", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def exr_poisson(a, b):
    f = ph.Frame(a, (-3.5, 3.5), (0, 1.15), box=(0, 0, 2.3, 1.6))
    f.axes("t", "f(t)", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    f.curve((T, np.exp(-T ** 2 / (2 * SIG ** 2))), color="ink", width=style.CURVE)
    for n in range(-3, 4):
        f.point(n, math.exp(-n * n / (2 * SIG ** 2)), r=1.6)
    a.caption = "the samples"

    g = ph.Frame(b, (-2, 2), (0, 1.45), box=(0, 0, 2.3, 1.6))
    g.axes("\\omega/2\\pi", "\\tilde{f}", xticks=[-2, -1, 0, 1, 2], yticks=[0, 0.5, 1], grid=False)
    g.curve((U, ONE * np.exp(-SIG ** 2 * (2 * math.pi * U) ** 2 / 2)), color="ink", width=style.VECTOR,
            dash="dashed")
    g.curve((U, copies(2 * math.pi * U)), color="accent", width=style.CURVE)
    b.caption = "the copies of the transform"
