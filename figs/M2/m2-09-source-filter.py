"""M2, Chapter 9, fig:fou-source-filter. The source and filter model of the vowel /a/ with the pitch f_1 = 120 Hz, in
dB: (a) the source, harmonics n f_1 with the amplitudes 1/n; (b) the gain of the vocal tract, three resonances at the
formants of /a/ (730, 1090 and 2440 Hz, Peterson and Barney 1952); (c) the sound, the product of the two, each
harmonic set by the gain at its frequency."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FORMANTS, tract, vowel_lines

ALT = ("Three plots of level in decibels against frequency from 0 to 4 kilohertz. (a) The source: lines every 120 "
       "hertz whose heights fall slowly with frequency. (b) The filter: a smooth curve with three humps, at about "
       "0.7, 1.1 and 2.4 kilohertz. (c) The sound: lines every 120 hertz again, now tallest near the three humps, "
       "with the humps drawn dashed over them.")

F1 = 120.0
FMAX = 4000.0


def db(v):
    return 20 * np.log10(np.maximum(v, 1e-4))


@figure("m2-09-source-filter", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def source_filter(a, b, c):
    n = np.arange(1, int(FMAX / F1) + 1)
    fs = n * F1
    fq = np.linspace(0, FMAX, 801)
    gain = tract(fq, FORMANTS["a"])
    gmax = gain.max()
    lines, amps = vowel_lines(F1, FORMANTS["a"], FMAX)
    assert np.allclose(lines, fs)
    for cv, cap in ((a, "the source"), (b, "the filter"), (c, "the sound")):
        fr = ph.Frame(cv, (0, FMAX), (-40, 20), box=(0, 0, 3.0, 2.8))
        fr.axes("f", "\\text{level}", "kHz", "dB", xticks=[0, 1000, 2000, 3000, 4000],
                xticklabels=["0", "1", "2", "3", "4"], yticks=[-40, -20, 0], grid=True)
        if cv is a:
            for f, v in zip(fs, db(1 / n)):
                if v > -40:
                    cv.segment(fr(f, -40), fr(f, v), color="ink", width=style.CTRL)
        if cv is b:
            fr.curve((fq, np.maximum(db(gain / gmax), -40)), color="accent", width=style.CURVE)
        if cv is c:
            fr.curve((fq, np.maximum(db(gain / gmax), -40)), color="accent", width=style.CONSTR, dash="dashed")
            for f, v in zip(lines, db(amps)):
                if v > -40:
                    cv.segment(fr(f, -40), fr(f, v), color="ink", width=style.CTRL)
            for k, F in enumerate(FORMANTS["a"]):
                cv.label(fr(F, 0 if k < 2 else db(tract(np.array([F]), FORMANTS["a"]) / gmax)[0]),
                         f"F_{k + 1}", pos=("above left", "above right", "above")[k], gap=2, color="accent")
        cv.caption = cap
