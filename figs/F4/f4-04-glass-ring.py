"""F4, Chapter 4, fig:dlt-glass-ring. The simulated ring of the glass in the lab.

The signal is 1.152 exp(-t/0.3977) sin(2 pi 880.4 t) + 0.593 exp(-t/0.1474) sin(2 pi 2311 t + 0.7), plus a hum
0.003 sin(2 pi 50 t) and noise 0.002 N(0, 1) from a seeded generator, sampled at 8 kHz for 1 s. (a) The envelope:
the largest and smallest sample in each 2 ms (accent, shaded between). (b) The first 10 ms on a fine grid (accent).
(c) The size of the FFT of the 8000 samples in dB below its largest value, 0 to 3000 Hz (accent). The peaks fall in
the bins of 880 Hz and 2311 Hz, the second 10 to 20 dB below the first, and the hum shows at 50 Hz (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS = 8000
A1, T1, F1 = 1.152, 0.3977, 880.4
A2, T2, F2 = 0.593, 0.1474, 2311.0
RNG = np.random.default_rng(404)


def clean(t):
    return (A1 * np.exp(-t / T1) * np.sin(2 * math.pi * F1 * t)
            + A2 * np.exp(-t / T2) * np.sin(2 * math.pi * F2 * t + 0.7)
            + 0.003 * np.sin(2 * math.pi * 50 * t))


TS = np.arange(FS) / FS
SIG = clean(TS) + 0.002 * RNG.standard_normal(FS)
BINS = SIG.reshape(500, 16)
TB = (np.arange(500) + 0.5) * 0.002
HI, LO = BINS.max(axis=1), BINS.min(axis=1)
TF = np.linspace(0, 0.010, 2001)
FINE = clean(TF) + 0.002 * RNG.standard_normal(TF.size)
SPEC = np.abs(np.fft.rfft(SIG))
NU = np.fft.rfftfreq(FS, 1 / FS)
DB = 20 * np.log10(SPEC / SPEC.max())
KEEP = NU <= 3000
assert int(NU[np.argmax(SPEC)]) == 880
P2 = (NU > 2200) & (NU < 2400)
assert int(NU[P2][np.argmax(SPEC[P2])]) == 2311 and -20 < DB[P2].max() < -10
HUM = (NU > 30) & (NU < 70)
assert int(NU[HUM][np.argmax(SPEC[HUM])]) == 50 and DB[HUM].max() > -60

ALT = ("(a) A band around the time axis that is widest at the tap, about 1.7 each way, and narrows smoothly to almost "
       "nothing after 1 second. (b) The first 10 milliseconds: a wave of about 9 cycles with a faster ripple riding on "
       "it. (c) A spectrum in decibels from 0 to 3000 hertz, with a tall narrow peak at 880 hertz, a second peak about "
       "12 decibels lower at 2311 hertz, and a small peak at 50 hertz above a floor near minus 65 decibels.")


@figure("f4-04-glass-ring", size=(FULL, 1.8), panels=3, share=False, alt=ALT)
def glass_ring(a, b, c):
    f = ph.Frame(a, (0, 1), (-2, 2), box=(0, 0, 1.9, 1.5))
    f.axes("t", "\\text{signal}", xunit="s", xticks=[0, 0.5, 1], yticks=[-2, -1, 0, 1, 2], grid=False, xat=-2)
    band = [f(t, y) for t, y in zip(TB, HI, strict=True)] + [f(t, y) for t, y in zip(TB[::-1], LO[::-1], strict=True)]
    a.region(band, color="accent", k=0.75)
    f.curve((TB, HI), color="accent", width=style.VECTOR)
    f.curve((TB, LO), color="accent", width=style.VECTOR)
    a.caption = "one second"

    g = ph.Frame(b, (0, 10), (-2, 2), box=(0, 0, 1.9, 1.5))
    g.axes("t", "\\text{signal}", xunit="ms", xticks=[0, 5, 10], yticks=[-2, -1, 0, 1, 2], grid=False, xat=-2)
    b.path([g(0, 0.0), g(10, 0.0)], color="muted", width=style.GRID)
    g.curve((TF * 1000, FINE), color="accent", width=style.VECTOR)
    b.caption = "the first 10 ms"

    h = ph.Frame(c, (0, 3000), (-80, 0), box=(0, 0, 1.9, 1.5))
    h.axes("\\nu", "\\text{level}", xunit="Hz", yunit="dB", xticks=[0, 1000, 2000, 3000],
           xticklabels=["0", "1000", "", "3000"], yticks=[-80, -60, -40, -20, 0], grid=False, xat=-80)
    h.curve((NU[KEEP], np.clip(DB[KEEP], -80, 0)), color="accent", width=style.CTRL)
    c.caption = "the spectrum"
