"""E2, Chapter 7, fig:nse-trace. The simulated output of fig:nse-opening (_e2_07.opening_record): 2 s at 48 000
samples each second, 18.0 mV rms about a mean of zero. (a) The first 5 ms, with dashed lines at plus and minus sigma
and 3 sigma. (b) The histogram of the 96 000 samples in bins of 4 mV, as a density per mV, with the normal curve of
the same sigma. The fractions within sigma and 3 sigma are 68 % and 99.7 % (checked below).
"""

import math

import numpy as np
from _e2_07 import FS, RMS_OPEN, opening_record

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

V = opening_record()
SIG = RMS_OPEN * 1e3
N5 = int(0.005 * FS)
IN1, IN3 = float(np.mean(np.abs(V) < SIG)), float(np.mean(np.abs(V) < 3 * SIG))
assert len(V) == 96000 and abs(float(np.mean(V))) < 0.5 and abs(IN1 - 0.683) < 0.01 and abs(IN3 - 0.997) < 0.002
EDGES = np.arange(-80, 81, 4)
COUNTS, _ = np.histogram(V, EDGES)
DENS = COUNTS / (len(V) * 4)
assert abs(float(DENS.max()) - 1 / (SIG * math.sqrt(2 * math.pi))) < 0.002

ALT = ("Two graphs. The first shows a ragged noise voltage against time from 0 to 5 milliseconds, on a scale from "
       "minus 60 to 60 millivolts, with dashed lines at plus and minus sigma, 18 millivolts, and at plus and minus "
       "3 sigma, 54 millivolts. Most of the trace lies between the inner lines, and almost none of it goes beyond "
       "the outer ones. The second is a histogram of the voltage of 96 000 samples, from minus 80 to 80 millivolts. "
       "Its bars form a bell with its top at zero, and a smooth bell curve of the same sigma runs over the tops of "
       "the bars. A band from minus sigma to plus sigma is marked 68 percent.")


@figure("e2-07-trace", size=(FULL, 2.1), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def trace(a, b):
    f = ph.Frame(a, (0, 5), (-60, 60), box=(0, 0, 2.4, 1.6))
    f.axes("t", "v", "ms", "mV", xticks=[0, 1, 2, 3, 4, 5], yticks=[-54, -18, 0, 18, 54],
           yticklabels=[r"-3\sigma", r"-\sigma", "0", r"\sigma", r"3\sigma"], grid=False, xat=-60)
    for v in (-3 * SIG, -SIG, SIG, 3 * SIG):
        a.path([f(0, v), f(5, v)], color="ink", dash="dashed", width=style.CTRL)
    f.curve(([k / FS * 1e3 for k in range(N5 + 1)], list(V[:N5 + 1])), color="accent", width=style.VECTOR)
    a.caption = "5 ms of the noise"
    g = ph.Frame(b, (-80, 80), (0, 0.027), box=(0, 0, 2.0, 1.6))
    g.axes("v", "", "mV", "", xticks=[-54, -18, 0, 18, 54], xticklabels=["-54", "-18", "0", "18", "54"],
           yticks=[], grid=False, yat=-80)
    b.region([g(-SIG, 0), g(SIG, 0), g(SIG, 0.027), g(-SIG, 0.027)], color="muted", k=0.85)
    for lo, d in zip(EDGES[:-1], DENS):
        b.path([g(lo, 0), g(lo + 4, 0), g(lo + 4, d), g(lo, d)], color="accent", width=0.4, closed=True,
               fill=tint("accent", 0.75))
    g.curve(lambda v: math.exp(-v * v / (2 * SIG * SIG)) / (SIG * math.sqrt(2 * math.pi)), -80, 80, color="ink",
            width=style.VECTOR)
    b.label(g(0, 0.0255), r"68\,\%", pos="center", size="footnotesize")
    b.caption = "the histogram of 2 s"
