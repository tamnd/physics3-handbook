"""E3, Chapter 8, fig:coh-two-sources. A simulated model of the light of two equal independent sources on a screen,
not measured data, with fixed seeds.

At each moment the two waves have a phase difference delta, and the irradiance across the screen is
I / (I1 + I2) = 1 + cos(2 pi y / s + delta), y the place on the screen and s the fringe spacing, here y/s from 0 to 3.
In the random-jump model delta takes a new value, uniform in [0, 2 pi), about once in a coherence time; the deltas of
moments a coherence time or more apart are taken as independent draws (a simplification: in the model both phases
keep their values over a time tau0 with the chance e^-2 = 0.14).

(a) Three moments t1, t2, t3, with the deltas 5.31, 1.01 and 3.50 rad (seed 17; any two at least 1.8 rad apart,
asserted), drawn in ink, in the accent colour and dashed in grey: fringes with the same spacing at three places.

(b) The mean of 1 + cos(2 pi y / s + delta_k) over 1000 independent deltas (seed 5): 1 + A cos(2 pi y / s + B) with
A = |mean of exp(i delta_k)|, of the order 1/sqrt(1000) = 0.03; A < 0.06 is asserted, so the line is nearly flat at
1, which is I1 + I2.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

YM = 3.0
D3 = 2 * math.pi * np.random.default_rng(17).random(3)
DN = 2 * math.pi * np.random.default_rng(5).random(1000)
assert [round(float(d), 2) for d in D3] == [5.31, 1.01, 3.50]
assert min(abs(np.angle(np.exp(1j * (D3[i] - D3[j])))) for i in range(3) for j in range(i + 1, 3)) > 1.8
AMP = abs(np.exp(1j * DN).mean())
assert AMP < 0.06

YS = np.linspace(0, YM, 601)
MEAN = 1 + np.cos(2 * math.pi * YS[:, None] + DN[None, :]).mean(axis=1)
assert np.all(np.abs(MEAN - 1) < 0.06)

STYLES = [("ink", "solid", r"t_1"), ("accent", "solid", r"t_2"), ("muted", "dashed", r"t_3")]
PEAK = [2, 2, 1]            # the label of each curve sits over its peak in this fringe, apart from the others

ALT = ("Two graphs of the irradiance over I 1 plus I 2, from 0 to 2, against the place y on the screen over the "
       "fringe spacing s, from 0 to 3, from a simulated model of two independent sources. (a) Three cosine curves for "
       "three moments t 1, t 2 and t 3: each swings between 0 and 2 with the same spacing, but the three are shifted "
       "to random places. (b) The mean over 1000 coherence times: a line that is nearly flat at 1, marked I 1 plus "
       "I 2.")


@figure("e3-08-two-sources", size=(W(1.0), 2.0), panels=2, share=True, alt=ALT)
def two_sources(a, b):
    for c in (a, b):
        f = ph.Frame(c, (0, YM), (0, 2), box=(0, 0, 3.2, 2.0))
        f.axes(r"y/s", r"I/(I_1 + I_2)", xticks=[0, 1, 2, 3], yticks=[0, 1, 2], grid=False)
        if c is a:
            for d, (col, dash, lab), k in zip(D3, STYLES, PEAK):
                f.curve((YS, 1 + np.cos(2 * math.pi * YS + d)), color=col, width=style.VECTOR, dash=dash)
                yp = (-d / (2 * math.pi)) % 1.0 + k
                a.label(f(yp, 2.0), lab, pos="above", color="mutedtext" if col == "muted" else col, gap=2)
        else:
            f.curve((YS, MEAN), color="accent", width=style.CURVE)
            b.label(f(YM, float(MEAN[-1])), r"I_1 + I_2", pos="above left", color="accent", gap=4)
    a.caption = "three moments"
    b.caption = "mean over 1000 coherence times"
