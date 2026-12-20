"""M2, Chapter 9, fig:fou-tide-spectrum. (a) The hourly sea level at Boston (NOAA station 8443970) over January 2025,
744 hours, above mean sea level (data/M1/boston-tide-2025). (b) Its amplitude spectrum from 0 to 2.5 cycles per day,
from sims/M2/fourier (tide.csv): with no window (grey) and with the Hann window (accent). The bins are 1/31 cycles per
day apart. The Hann peaks of O1, K1 and M2 are named."""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FREQ, HERE, amplitude, tide

ALT = ("(a) The sea level at Boston over the 31 days of January 2025, rising and falling about twice a day by up to "
       "2 metres, with the range growing and shrinking over two weeks. (b) Its spectrum from 0 to 2.5 cycles per "
       "day. A tall peak of about 1.3 metres stands near 1.93 cycles per day, labelled M2, and two small peaks near "
       "0.93 and 1.0 cycles per day, labelled O1 and K1. The grey spectrum without a window has many side lobes "
       "around the big peak; the Hann spectrum is smooth away from the peaks.")


@figure("m2-09-tide-spectrum", size=(FULL, 3.4), panels=2, cols=1, share=True, alt=ALT)
def tide_spectrum(a, b):
    hours, h = tide()
    assert len(h) == 744
    fa = ph.Frame(a, (0, 31), (-2.2, 2.2), box=(0, 0, 10, 2.6))
    fa.axes("t", "h", "d", "m", xticks=[0, 5, 10, 15, 20, 25, 31], yticks=[-2, 0, 2], grid=False, xat=-2.2)
    fa.curve((hours / 24, h), color="ink", width=0.35)
    a.caption = "the record"
    d = ph.read_table(os.path.join(HERE, "..", "..", "sims", "M2", "fourier", "out", "tide.csv"))
    k = d["f_cpd"] <= 2.5
    f = d["f_cpd"][k]
    # the spectrum of the simulation agrees with the sum of _m2_09.amplitude
    for fx in (0.93, 1.0, 1.932, 2.0):
        i = int(np.argmin(np.abs(d["f_cpd"] - fx)))
        mine = amplitude(h, 1 / 24, d["f_cpd"][i])[0]
        assert abs(mine - d["amplitude_hann_m"][i]) < 2e-3, (fx, mine, d["amplitude_hann_m"][i])
    fb = ph.Frame(b, (0, 2.5), (0, 1.45), box=(0, 0, 10, 3.2))
    fb.axes("f", "\\text{amplitude}", "\\text{cycles/day}", "m", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
            yticks=[0, 0.5, 1], grid=False)
    fb.curve((f, d["amplitude_rect_m"][k]), color="muted", width=style.CONSTR)
    fb.curve((f, d["amplitude_hann_m"][k]), color="accent", width=style.VECTOR)
    for name, pos in (("O1", "above left"), ("K1", "above right"), ("M2", "right")):
        j = (np.abs(f - FREQ[name]) < 0.06)
        i = np.nonzero(j)[0][np.argmax(d["amplitude_hann_m"][k][j])]
        b.label(fb(f[i], d["amplitude_hann_m"][k][i]), f"\\mathrm{{{name[0]}}}_{name[1]}", pos=pos, gap=2)
    b.caption = "its spectrum"
