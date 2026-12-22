"""F3, Chapter 14, fig:fsr-exr-pulse. A train of rectangular pulses.

Pulses of height A and width tau, one each period T, centred on t = 0, k T, ... The figure shows tau = T/4, the
duty cycle of the exercise; the signal is even and its mean is A tau/T = A/4 (asserted).
"""

import numpy as np
from _f3_14 import frac

from phb.figlib import figure, style
from phb.figlib import physics as ph

TAU = 0.25
T = np.linspace(-1.25, 1.25, 2501)


def pulse(t):
    return np.where(np.abs(frac(t)) < TAU / 2, 1.0, 0.0)


assert abs(np.mean(pulse((np.arange(20000) + 0.5) / 20000)) - TAU) < 1e-9
assert pulse(0.0) == 1.0 and pulse(-0.2) == 0.0

ALT = ("A graph of a signal against time over two and a half periods. It is zero, with a rectangular pulse of height "
       "A centred on t = 0, minus T and T. Each pulse is a quarter of a period wide. A brace above the pulse at 0 "
       "marks its width tau, and a brace below the axis marks the period T from the centre of one pulse to the next.")


@figure("f3-14-exr-pulse", size=(3.6, 1.9), alt=ALT)
def pulse_train(c):
    f = ph.Frame(c, (-1.25, 1.25), (-0.85, 1.35), box=(0, 0, 3.0, 1.4))
    f.axes("", "", xticks=(-1, 0, 1), yticks=(1,), yticklabels=("A",), xticklabels=("-T", "0", "T"),
           xat=0, yat=-1.25)
    c.label(f(1.25, 0) + (0.2, 0), r"t", pos="right", gap=2)
    for k in (-1, 0, 1):
        x0, x1 = k - TAU / 2, k + TAU / 2
        c.region([f(x0, 0), f(x0, 1), f(x1, 1), f(x1, 0)], color="accent", edge="accent", width=style.VECTOR)
    c.path([f(-1.25, 0), f(1.25, 0)], color="accent", width=style.VECTOR)
    c.brace(f(-TAU / 2, 1.08), f(TAU / 2, 1.08), r"\tau", amplitude=4)
    c.brace(f(1, -0.4), f(0, -0.4), r"T", amplitude=4)
