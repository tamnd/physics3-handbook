"""F4, Chapter 4, fig:dlt-narrow-pulses. Gaussian pulses of area 1 grow taller and narrower as their width shrinks.

(a) The Gaussian delta_eps(x) = exp(-x^2/2 eps^2)/(eps sqrt(2 pi)) of eq:dlt-families for eps = 1, 0.5, 0.25 and
0.125 (series1 to series4), with the peaks 0.399, 0.798, 1.596 and 3.192 (asserted), against x from -3 to 3. (b)
Their running areas from -infinity to x, the smooth steps (1 + erf(x/(eps sqrt 2)))/2; the trapezoid sum of each
pulse over the window agrees with 1 to 1e-6 (asserted for eps <= 0.5; eps = 1 loses 0.0027 beyond |x| = 3).
"""

import math

import numpy as np
from _f4_04 import pulse, running, step

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS = (1.0, 0.5, 0.25, 0.125)
X = np.linspace(-3, 3, 6001)
PEAKS = [round(1 / (e * math.sqrt(2 * math.pi)), 3) for e in EPS]
assert PEAKS == [0.399, 0.798, 1.596, 3.192]
for e in EPS[1:]:
    assert abs(running(X, pulse(X, e))[-1] - 1) < 1e-6

ALT = ("(a) Four bell-shaped curves centred on 0, against x from minus 3 to 3: the widest is lowest, with the peak "
       "0.4, and each narrower one is twice as tall, up to a peak of about 3.2. (b) Their running areas: four "
       "S-shaped curves that rise from 0 on the left to 1 on the right, the steepest for the narrowest pulse.")


@figure("f4-04-narrow-pulses", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def narrow_pulses(a, b):
    f = ph.Frame(a, (-3, 3), (0, 3.4), box=(0, 0, 2.3, 1.6))
    f.axes("x", "\\delta_\\varepsilon", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 1, 2, 3], grid=False)
    g = ph.Frame(b, (-3, 3), (0, 1.1), box=(0, 0, 2.3, 1.6))
    g.axes("x", "\\text{area}", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    for i, e in enumerate(EPS):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve((X[::3], pulse(X[::3], e)), color=col, width=style.CURVE, dash=dash)
        g.curve((X[::3], step(X[::3], e)), color=col, width=style.CURVE, dash=dash)
    for e, (dx, dy) in zip(EPS, ((1.3, 0.55), (0.75, 1.0), (0.4, 1.6), (0.25, 3.0))):
        a.label(f(dx, dy), f"\\varepsilon = {e:g}", pos="right", size="small")
    a.caption = "pulses of area 1"
    b.caption = "their running areas"
