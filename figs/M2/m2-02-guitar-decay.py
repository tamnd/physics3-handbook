"""M2, Chapter 2, fig:dmp-guitar-decay. The decay of a guitar note at 196 Hz with Q = 1000 (ex:dmp-guitar).

gamma = 2 pi x 196 Hz/1000 = 1.23 1/s. (a) The band between the envelopes +-e^(-gamma t/2) of the string, over
4 s; the 196 oscillations in each second are too close to draw. (b) The energy in decibels, 10 log10(E/E0) =
-10 gamma t/ln 10, a straight line that reaches -60 dB at t = ln(10^6)/gamma = 11.2 s.
"""

import math

import numpy as np
from _m2_02 import GUITAR_F, GUITAR_Q

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAM = 2 * math.pi * GUITAR_F / GUITAR_Q
T60 = math.log(1e6) / GAM
assert round(GAM, 3) == 1.232 and round(T60, 1) == 11.2

ALT = ("Two graphs. The first shows a shaded band between two curves that close in from 1 and minus 1 over 4 "
       "seconds: the envelope of the vibration of the string. The second shows the energy in decibels against time "
       "from 0 to 12 seconds: a straight line that falls from 0 to minus 60 decibels at 11.2 seconds.")


@figure("m2-02-guitar-decay", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def guitar_decay(a, b):
    f = ph.Frame(a, (0, 4), (-1.1, 1.1), box=(0, -1.0, 3.0, 1.0))
    f.axes("t", r"x/x_0", "s", "", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], xat=0, over=0.15)
    t = np.linspace(0, 4, 300)
    env = np.exp(-GAM * t / 2)
    a.region(np.vstack([f.pts(t, env), f.pts(t[::-1], -env[::-1])]), color="accent")
    f.curve((t, env), color="accent", width=style.VECTOR)
    f.curve((t, -env), color="accent", width=style.VECTOR)
    a.caption = "the envelope of the string"
    g = ph.Frame(b, (0, 12.5), (-70, 0), box=(0, 0, 3.0, 2.0))
    g.axes("t", r"10\log_{10}(E/E_0)", "s", "dB", xticks=[0, 4, 8, 12], yticks=[-60, -40, -20, 0], over=0.15)
    g.curve(lambda s: -10 * GAM * s / math.log(10), 0, 12.5, color="accent")
    b.segment(g(0, -60), g(T60, -60), color="muted", width=style.CONSTR, dash="dotted")
    b.segment(g(T60, -70), g(T60, -60), color="muted", width=style.CONSTR, dash="dotted")
    g.point(T60, -60, color="accent", r=2.0)
    b.label(g(T60, -60), r"11.2\ \mathrm{s}", pos="above right")
    b.caption = "the energy in decibels"
