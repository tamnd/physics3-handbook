"""F4, Chapter 3, fig:ftr-reconstruct. A signal of limited band rebuilt from its samples by a sum of sincs.

The signal f(t) = sinc^2(0.4 pi (t - 0.3)) + 0.6 sinc^2(0.4 pi (t - 3.1)), t in units of T_s; each sinc^2(a t) has
no frequency at or above 2a = 0.8 pi < pi = omega_s/2, so the sampling theorem holds. Against t from -5 to 8:
(a) the samples f(n) (dots) and the sincs f(n) sinc(pi (t - n)) for n from -5 to 8 (thin); (b) the sum of eq:ftr-
reconstruction over n from -400 to 400 (accent), which follows the signal (dashed) within 2e-3 on the plotted range
(asserted), and the samples (dots).
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def sig(t):
    t = np.asarray(t, float)
    return sinc(0.4 * math.pi * (t - 0.3)) ** 2 + 0.6 * sinc(0.4 * math.pi * (t - 3.1)) ** 2


T = np.linspace(-5, 8, 1301)
NS = np.arange(-400, 401)
REC = sum(sig(np.array([n]))[0] * sinc(math.pi * (T - n)) for n in NS)
assert np.max(abs(REC - sig(T))) < 2e-3
NV = np.arange(-5, 9)

ALT = ("(a) A graph against the time in steps from minus 5 to 8: dots mark the samples of a signal with a tall hump "
       "near 0 and a lower one near 3, and from each dot a thin wavy curve, of the same height at its own sample and "
       "zero at the others, spreads to both sides. (b) The sum of the thin curves, a coloured line, passes through "
       "every dot and lies on the dashed signal between them.")


@figure("f4-03-reconstruct", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def reconstruct(a, b):
    f = ph.Frame(a, (-5, 8), (-0.3, 1.1), box=(0, 0, 2.3, 1.6))
    f.axes("t/T_\\mathrm{s}", "", xticks=[-4, 0, 4, 8], yticks=[0, 0.5, 1], grid=False, xat=-0.3)
    a.path([f(-5, 0.0), f(8, 0.0)], color="muted", width=style.GRID)
    for n in NV:
        fn = sig(np.array([n]))[0]
        f.curve((T, fn * sinc(math.pi * (T - n))), color="ink", width=style.CONSTR)
        f.point(n, fn, r=1.6)
    a.caption = "samples and sincs"

    g = ph.Frame(b, (-5, 8), (-0.3, 1.1), box=(0, 0, 2.3, 1.6))
    g.axes("t/T_\\mathrm{s}", "", xticks=[-4, 0, 4, 8], yticks=[0, 0.5, 1], grid=False, xat=-0.3)
    b.path([g(-5, 0.0), g(8, 0.0)], color="muted", width=style.GRID)
    g.curve((T, sig(T)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((T, REC), color="accent", width=style.CURVE)
    for n in NV:
        g.point(n, sig(np.array([n]))[0], r=1.6)
    b.caption = "their sum"
