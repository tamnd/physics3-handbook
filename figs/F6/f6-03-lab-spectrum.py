"""F6, Chapter 3, fig:nlf-lab-spectrum. The simulated spectra of the glass lab, data/F6/phone-resonance.

(a) The amplitude spectrum of the held glass, bins 2.93 Hz apart, with the fit of Line, a0 / sqrt(1 + (2(f - f0) /
Gamma)^2), to the 41 bins from 725 to 845 Hz: a0 = 23.14, f0 = 783.85 Hz, Gamma = 12.20 Hz. (b) The residuals of
that fit divided by s = 0.167; 24 of the 41 are positive, in 25 runs. (c) The spectrum of the glass held by its
stem, which rings for 0.4 s: the peak is one or two bins wide, set by the block of 0.341 s and not by the glass. A
fit of Line to it does not converge. The readings are simulated, not measured.
"""
import numpy as np

from _f6_03b import PH, SH, glass, line

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AF, AA = glass("held.csv", 690, 880)
WF, WA = glass("held.csv", 725, 845)
FF, FA = glass("free.csv", 760, 820)
R = (WA - line(WF, PH)) / SH
assert len(WF) == 41 and int((R > 0).sum()) == 24 and abs(R).max() < 3 and FA.max() > 160

ALT = ("Three graphs of simulated spectra. (a) Against frequency from 690 to 880 Hz, dots rise from about 3 to a "
       "rounded peak of 23 near 784 Hz and fall again; a solid curve passes through the dots between 725 and 845 "
       "Hz. (b) The residuals of that fit, between -3 and 3, against frequency from 725 to 845 Hz, scatter on both "
       "sides of zero without a pattern. (c) Against frequency from 760 to 820 Hz, dots joined by thin lines stay "
       "below 20 except for one sharp spike: a bin at 98 and the next at 162, near 790 Hz.")


@figure("f6-03-lab-spectrum", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def spectrum(a, b, c):
    f = ph.Frame(a, (690, 880), (0, 25), box=(0, 0, 1.45, 1.25))
    f.axes("f", "a", "Hz", "", xticks=[700, 780, 860], yticks=[0, 10, 20], grid=False, over=0.1)
    xs = np.linspace(725, 845, 300)
    f.curve((xs, line(xs, PH)), color="accent")
    for x, y in zip(AF, AA):
        f.point(x, y, r=1.1, color="ink")
    a.caption = "held glass"
    g = ph.Frame(b, (725, 845), (-3, 3), box=(0, 0, 1.45, 1.25))
    g.axes("f", "r", "Hz", "", xticks=[725, 785, 845], yticks=[-3, 0, 3], grid=False, over=0.1)
    b.segment(g(725, 0), g(845, 0), color="light", width=style.VECTOR)
    for x, r in zip(WF, R):
        g.point(x, r, r=1.1, color="ink")
    b.caption = "residuals"
    h = ph.Frame(c, (760, 820), (0, 170), box=(0, 0, 1.45, 1.25))
    h.axes("f", "a", "Hz", "", xticks=[760, 790, 820], yticks=[0, 50, 100, 150], grid=False, over=0.1)
    c.path(h.pts(FF, FA), color="light", width=style.VECTOR)
    for x, y in zip(FF, FA):
        h.point(x, y, r=1.1, color="ink")
    c.caption = "free glass"
