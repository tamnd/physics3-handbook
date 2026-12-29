"""F5, Chapter 10, fig:fft-opening. A model guitar note and its spectrum.

(a) The model note of Example_guitar of guitar_test.go (note of _f5_10): the open A string, 110 Hz, plucked at a fifth
of its length, partial n with the amplitude sin(n pi/5)/n^2 relative to the first and the decay time 1.2/n s,
sampled at 48 kHz; the first 40 ms, 1920 samples. (b) The amplitudes of the first 32768 samples with the Hann window
(fft, amplitudes and hann of _f5_10), in decibels below the largest within four bins of 110 Hz, from 0 to 1250 Hz,
floored at -100 dB. The peaks of the partials agree with the decibels that Example_guitar prints; the fifth and the
tenth lie below -100 dB.
"""

import math

from _f5_10 import amplitudes, db, fft, hann, note

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS, N = 48000.0, 32768
TS = [j / FS for j in range(1921)]
XS = [note(t) for t in TS]
assert max(abs(v) for v in XS) < 1.85
W = hann(N)
A = amplitudes(fft([W[j] * note(j / FS) for j in range(N)]))
DF = FS / N


def peak(m):
    c = int(m * 110 / DF)
    return max(range(c - 4, c + 5), key=lambda k: A[k])


REF = A[peak(1)]
PEAKS = [db(A[peak(m)], REF) for m in range(1, 11)]
assert [f"{v:.1f}" for v in PEAKS[:4]] == ["0.0", "-10.3", "-19.9", "-31.5"]
assert [f"{v:.1f}" for v in PEAKS[5:9]] == ["-42.8", "-42.8", "-46.7", "-54.5"]
assert PEAKS[4] < -100 and PEAKS[9] < -100
KS = range(int(1250 / DF) + 1)
SPEC = [max(-100.0, db(A[k], REF)) for k in KS]

ALT = ("Two plots side by side. Left, the sound pressure in arbitrary units, from about -1.5 to 1.5, against the time "
       "from 0 to 40 ms. The wave repeats about every 9 ms, with a tall sharp peak and smaller wiggles in each "
       "period, and slowly grows smaller. Right, the level in decibels, from -100 to 0, against the frequency from 0 "
       "to 1250 Hz. Narrow peaks rise at 110, 220, 330 and 440 Hz, each lower than the one before, from 0 to about "
       "-30 dB. There is no peak at 550 Hz, marked n = 5. Peaks follow at 660, 770, 880 and 990 Hz, near -40 to -55 "
       "dB, and there is none at 1100 Hz, marked n = 10.")


@figure("f5-10-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening_fig(a, b):
    g = ph.Frame(a, (0, 41), (-1.9, 1.9), box=(0, 0, 2.3, 1.8))
    g.axes("t", "p", "ms", "", xticks=[0, 10, 20, 30, 40], yticks=[-1, 0, 1], grid=False, xat=-1.9)
    g.curve(([1000 * t for t in TS], XS), color="ink", width=style.CTRL)
    a.caption = "the first 40 ms"
    h = ph.Frame(b, (0, 1260), (-102, 5), box=(0, 0, 2.3, 1.8))
    h.axes("f", "\\text{level}", "Hz", "dB", xticks=[0, 250, 500, 750, 1000, 1250],
           xticklabels=["0", "", "500", "", "1000", ""], yticks=[-100, -80, -60, -40, -20, 0], grid=False)
    h.curve(([k * DF for k in KS], SPEC), color="accent", width=style.CTRL)
    b.label(h(550, -96), "n = 5", pos="above")
    b.label(h(1100, -96), "n = 10", pos="above")
    b.caption = "its spectrum, with the Hann window"
