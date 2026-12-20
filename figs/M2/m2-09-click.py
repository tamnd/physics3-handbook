"""M2, Chapter 9, fig:fou-click. Two rectangular clicks of the same height, t_w = 1 ms and t_w = 0.25 ms long (a),
and their amplitude spectra |X(f)| = A t_w |sinc(f t_w)| divided by the value A t_w of the longer one at f = 0 (b).
The first zeros are at 1/t_w = 1 kHz and 4 kHz."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Two rectangular clicks of the same height, one 1 millisecond long and one a quarter of a millisecond "
       "long. (b) Their spectra from 0 to 10 kilohertz. The long click has a tall narrow main lobe that reaches its "
       "first zero at 1 kilohertz, then smaller lobes. The short click has a main lobe a quarter as tall that "
       "reaches its first zero at 4 kilohertz.")

TW = (1.0, 0.25)


@figure("m2-09-click", size=(FULL, 2.2), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def click(a, b):
    fa = ph.Frame(a, (-0.5, 1.5), (0, 1.25), box=(0, 0, 3.0, 2.7))
    fa.axes("t", "x", "ms", "", xticks=[0, 0.5, 1], yticks=[0, 1], yticklabels=["0", "A"], grid=False, yat=-0.5)
    for tw, col, dash in zip(TW, ("ink", "accent"), ("solid", "solid")):
        fa.curve(([-0.5, 0, 0, tw, tw, 1.5], [0, 0, 1, 1, 0, 0]), color=col, width=style.CURVE, dash=dash)
    a.label(fa(1.0, 0.75), "1\\ \\mathrm{ms}", pos="right", color="ink", gap=3)
    a.label(fa(0.25, 0.4), "0.25\\ \\mathrm{ms}", pos="right", color="accent", gap=3)
    a.caption = "the clicks"
    fb = ph.Frame(b, (0, 10), (0, 1.1), box=(0, 0, 5.0, 2.7))
    fb.axes("f", "|X|/A", "kHz", "ms", xticks=[0, 1, 2, 4, 6, 8, 10], yticks=[0, 0.25, 1],
            yticklabels=["0", "0.25", "1"], grid=False)
    for tw, col in zip(TW, ("ink", "accent")):
        fb.curve(lambda f, tw=tw: tw * np.abs(np.sinc(f * tw)), 0, 10, color=col, width=style.CURVE, n=1000)
        fb.point(1 / tw, 0, color=col, r=1.8)
    # the transform of the rectangle by a sum agrees with A t_w sinc(f t_w)
    t = (np.arange(4000) + 0.5) / 4000
    for f in (0.3, 0.7, 2.5):
        num = abs(np.mean(np.exp(-2j * np.pi * f * t)))
        assert abs(num - abs(np.sinc(f))) < 1e-4
    b.caption = "their spectra"
