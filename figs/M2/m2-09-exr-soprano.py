"""M2, Chapter 9, fig:fou-exr-soprano. The gain of the vocal tract for /i/ (heed, the formants of Peterson and Barney
for men, dashed) in dB, and the lines of the same vowel at the pitch (a) 125 Hz and (b) 880 Hz, each line with the
amplitude 1/n times the gain, in dB below the strongest line. For exr:fou-soprano."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FORMANTS, tract, vowel_lines

ALT = ("Two plots of level in decibels against frequency from 0 to 3.5 kilohertz, each with the same dashed curve: "
       "a peak near 0.27 kilohertz, a broad dip, and two peaks near 2.3 and 3 kilohertz. (a) Many lines 125 hertz "
       "apart follow the curve. (b) Only four lines, at 0.88, 1.76, 2.64 and 3.52 kilohertz; the first lies far to "
       "the right of the first peak of the curve.")


def db(v):
    return 20 * np.log10(np.maximum(v, 1e-4))


@figure("m2-09-exr-soprano", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def exr_soprano(a, b):
    fq = np.linspace(0, 3600, 721)
    g = tract(fq, FORMANTS["i"])
    for cv, p, name in ((a, 125.0, "pitch 125 Hz"), (b, 880.0, "pitch 880 Hz")):
        fr = ph.Frame(cv, (0, 3600), (-50, 3), box=(0, 0, 4.2, 3.0))
        fr.axes("f", "\\text{level}", "kHz", "dB", xticks=[0, 1000, 2000, 3000], xticklabels=["0", "1", "2", "3"],
                yticks=[-50, -25, 0], grid=True)
        fr.curve((fq, np.maximum(db(g / g.max()), -50)), color="muted", width=style.CONSTR, dash="dashed")
        lines, amps = vowel_lines(p, FORMANTS["i"], 3600)
        for f, h in zip(lines, db(amps)):
            if h > -50:
                cv.segment(fr(f, -50), fr(f, h), color="accent", width=style.VECTOR)
        cv.caption = name
