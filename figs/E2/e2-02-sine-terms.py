"""E2, Chapter 2, fig:sig-sine-terms. Two sines of 1 kHz: V0 cos(omega t), and a smaller one delayed by 0.1 ms.

The delay is a tenth of the period T = 1 ms, so the phase of the second is -360 deg / 10 = -36 deg. The second has
0.6 of the amplitude of the first. Marks: the amplitude V0, the period T between two crests of the first, and the
delay between a crest of the first and the next crest of the second.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T, DT, K = 1.0, 0.1, 0.6                     # ms, ms, the second amplitude over the first
assert abs(-360 * DT / T + 36) < 1e-12

ALT = ("A graph of two sines against time, from 0 to 2.2 milliseconds. The solid sine has the amplitude V 0 and "
       "crests at 0, 1 and 2 milliseconds; a bar marks the period T of 1 millisecond between two crests. The dashed "
       "sine is smaller and has its crests 0.1 millisecond later, at 0.1, 1.1 and 2.1 milliseconds; a short bar "
       "marks this delay, Delta t.")


@figure("e2-02-sine-terms", size=(WIDE, 2.0), alt=ALT)
def sine_terms(c):
    f = ph.Frame(c, (0, 2.2), (-1.3, 1.5), box=(0, 0, 3.4, 1.6))
    f.axes("t", "v", "ms", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, 0, 1],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0"], yticklabels=["", "0", r"V_0"], grid=False, xat=0)
    f.curve(lambda t: math.cos(2 * math.pi * t / T), 0, 2.2, n=300)
    f.curve(lambda t: K * math.cos(2 * math.pi * (t - DT) / T), 0, 2.2, n=300, color="ink", dash="dashed",
            width=style.VECTOR)
    # the period, between the crests at 1 and 2 ms
    y = 1.3
    c.path([f(1, y), f(2, y)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(1.5, y), "T", pos="above", size="footnotesize")
    for x in (1, 2):
        c.path([f(x, 1.0), f(x, y + 0.08)], color="ink", width=style.CONSTR, dash="dotted")
    # the delay, between the crest at 1 ms and the dashed crest at 1.1 ms
    c.path([f(1.1, K), f(1.1, -0.2)], color="ink", width=style.CONSTR, dash="dotted")
    c.path([f(1.0, -0.2), f(1.1, -0.2)], color="ink", width=style.CTRL)
    c.label(f(1.05, -0.2), r"\Delta t", pos="below", size="footnotesize")
    c.path([f(1.0, 1.0), f(1.0, -0.25)], color="ink", width=style.CONSTR, dash="dotted")
