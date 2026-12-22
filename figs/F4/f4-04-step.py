"""F4, Chapter 4, fig:dlt-step. The step Theta and its derivative, the delta.

(a) The smooth steps (1 + erf(x/(eps sqrt 2)))/2, the running areas of the Gaussian pulse delta_eps of eq:dlt-families,
for eps = 0.4, 0.15 and 0.05 (series1 to series3), and the step Theta (ink), against x from -1.5 to 1.5. (b) Their
slopes, the pulses themselves, with the peaks 0.997, 2.660 and 7.979 (asserted); the centred differences of each
step agree with the pulse to 1e-3 (asserted).
"""

import math

import numpy as np
from _f4_04 import pulse, step

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS = (0.4, 0.15, 0.05)
X = np.linspace(-1.5, 1.5, 6001)
assert [round(1 / (e * math.sqrt(2 * math.pi)), 3) for e in EPS] == [0.997, 2.66, 7.979]
for e in EPS:
    assert np.max(abs(np.gradient(step(X, e), X) - pulse(X, e))) < 1e-3

ALT = ("(a) Three S-shaped curves against x from minus 1.5 to 1.5 that rise from 0 to 1 around x equals 0, each "
       "steeper than the last, and a step drawn in ink that jumps from 0 to 1 at x equals 0. (b) Their slopes: "
       "three bells centred on 0, of heights about 1, 2.7 and 8.")


@figure("f4-04-step", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def step_fig(a, b):
    f = ph.Frame(a, (-1.5, 1.5), (0, 1.15), box=(0, 0, 2.3, 1.6))
    f.axes("x", "\\text{step}", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[0, 0.5, 1], grid=False)
    g = ph.Frame(b, (-1.5, 1.5), (0, 8.5), box=(0, 0, 2.3, 1.6))
    g.axes("x", "\\delta_\\varepsilon", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[0, 2, 4, 6, 8], grid=False)
    f.curve((np.array([-1.5, 0.0]), np.array([0.0, 0.0])), color="ink", width=style.CURVE)
    f.curve((np.array([0.0, 1.5]), np.array([1.0, 1.0])), color="ink", width=style.CURVE)
    for i, e in enumerate(EPS):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve((X, step(X, e)), color=col, width=style.VECTOR, dash=dash)
        g.curve((X, pulse(X, e)), color=col, width=style.CURVE, dash=dash)
    a.label(f(0.9, 1.0), "\\Theta(x)", pos="above", size="small")
    for e, y, dx in ((0.4, 0.997, 0.45), (0.15, 2.66, 0.25), (0.05, 7.979, 0.12)):
        b.label(g(dx, y), f"\\varepsilon = {e:g}", pos="right", size="small")
    a.caption = "smooth steps"
    b.caption = "their slopes"
