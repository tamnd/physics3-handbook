"""F4, Chapter 11, fig:grn-causal. The causal Green's function of the car corner, against t and against t'.

From _f4_11: m = 350 kg, f0 = 1.2 Hz, 0.30 of critical damping; G(t, t') = h(t - t') in mm per N s, at most 0.254
(asserted), the period Td = 0.87 s. (a) Against t for a kick at t' = 0.2 s: zero before it, then the damped ring.
(b) Against t' for t = 1.5 s (dashed line): the weight of a force at t' in the answer at 1.5 s, largest 0.18 s
back, below zero between Td/2 = 0.44 s and Td = 0.87 s back, so at 0.6 s back (asserted), and zero after
1.5 s.
"""

import numpy as np

from _f4_11 import TD, car_h

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TP, TN = 0.2, 1.5
TS = np.linspace(0, 2.5, 1001)
hmm = lambda t: 1e3 * car_h(t)
assert round(float(hmm(TS).max()), 3) == 0.254 and round(TD, 2) == 0.87 and float(hmm(0.6)) < 0
assert abs(float(TS[np.argmax(hmm(TS))]) - 0.176) < 0.003

ALT = ("(a) The Green's function of the car corner against the time t, for a kick at 0.2 seconds: zero up to the "
       "kick, then a jump of slope into a ring that swings about zero with a period of 0.87 seconds and dies away. "
       "(b) The same function against the time t prime of the force, for the moment 1.5 seconds, marked by a "
       "dashed line: zero to the right of the line, largest less than a fifth of a second before it, below zero "
       "about 0.6 seconds before it, and small for forces long before.")


@figure("f4-11-causal", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def causal(a, b):
    f = ph.Frame(a, (0, 2.5), (-0.18, 0.32), box=(0, 0, 2.4, 1.6))
    f.axes("t", "G", "s", "mm/(N\\,s)", xticks=[0, 0.2, 1, 2], xticklabels=["0", "", "1", "2"],
           yticks=[-0.1, 0, 0.1, 0.2], grid=False, xat=-0.18)
    a.path([f(0, 0), f(2.5, 0)], color="muted", width=style.CONSTR)
    f.curve((TS, hmm(TS - TP)), color="accent")
    a.label(f(TP, -0.18), "t'", pos="below", size="small", gap=3)
    a.caption = "a kick at 0.2 s"

    g = ph.Frame(b, (0, 2.5), (-0.18, 0.32), box=(0, 0, 2.4, 1.6))
    g.axes("t'", "G", "s", "mm/(N\\,s)", xticks=[0, 1, 1.5, 2], xticklabels=["0", "1", "", "2"],
           yticks=[-0.1, 0, 0.1, 0.2], grid=False, xat=-0.18)
    b.path([g(0, 0), g(2.5, 0)], color="muted", width=style.CONSTR)
    b.path([g(TN, -0.18), g(TN, 0.32)], color="muted", width=style.CTRL, dash="dashed")
    g.curve((TS, hmm(TN - TS)), color="accent")
    b.label(g(TN, 0.32), "t = 1.5\\,\\mathrm{s}", pos="right", size="small", gap=3)
    b.caption = "the weights at 1.5 s"
