"""M2, Chapter 4, fig:cpl-sound-beats. The sum cos(2 pi 440 t) + cos(2 pi 444 t) of two tones of amplitude 1.
(a) The first 10 ms: about 4.4 cycles of what looks like one tone. (b) The first second: the fast oscillation at
442 Hz is drawn through its crests and troughs, inside the dashed envelope +-2|cos(2 pi 2 t)|, which has the beat
period T_b = 1/(4 Hz) = 0.25 s."""

import math

import numpy as np

from _m2_04 import peaks
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two graphs of the sum of two tones against time. Top: the first 10 milliseconds, a cosine of amplitude "
       "nearly 2 with about four and a half cycles. Bottom: the first second, a dense band of oscillation whose "
       "width swells to 2 and shrinks to zero four times, inside a dashed envelope; a double arrow marks one beat "
       "period of 0.25 seconds.")


def s(t):
    return np.cos(2 * math.pi * 440 * t) + np.cos(2 * math.pi * 444 * t)


@figure("m2-04-sound-beats", size=(FULL, 3.0), alt=ALT)
def sound_beats(c):
    c.view(0, 10.6, 0, 6.0)
    f = ph.Frame(c, (0, 10), (-2.4, 2.4), box=(1.0, 3.6, 9.4, 5.5))
    f.axes("t", r"\text{sum}", "ms", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[-2, 0, 2], xat=-2.4, grid=False,
           xticklabels=["", "2", "4", "6", "8", "10"])
    t = np.linspace(0, 0.010, 800)
    f.curve((t * 1000, s(t)), color="ink", width=0.9)
    c.text((0.1, 5.85), "(a)", pos="right")
    g = ph.Frame(c, (0, 1), (-2.4, 2.4), box=(1.0, 0.4, 9.4, 2.3))
    g.axes("t", r"\text{sum}", "s", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-2, 0, 2], xat=-2.4, grid=False,
           xticklabels=["", "0.25", "0.5", "0.75", "1"])
    tt = peaks(s, 0.0, 1.0, 2 * math.pi * 442)
    g.curve((tt, s(tt)), color="muted", width=0.3)
    e = np.linspace(0, 1, 600)
    env = 2 * np.abs(np.cos(2 * math.pi * 2 * e))
    g.curve((e, env), color="ink", width=0.7, dash="dashed")
    g.curve((e, -env), color="ink", width=0.7, dash="dashed")
    ph.dimension(c, g(0.25, 2.3), g(0.5, 2.3), r"T_\mathrm{b}")
    c.text((0.1, 2.75), "(b)", pos="right")
