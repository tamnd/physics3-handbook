"""M2, Chapter 10, fig:dsp-buoy-spectrogram. Measured: the wave spectra of NDBC buoy 46086 (San Clemente Basin,
California) from 26 to 30 November 2024, from data/M2/ndbc-spectra/extract/spectra.csv. Each cell is the mean of the
spectral density over one hour in one frequency band of the buoy; the darker the cell, the more energy. The swell
ridge rises from 0.05 Hz to 0.07 Hz. The dashed line is the fit of the ridge from 36 h to 102 h (_m2_10c.FIT); the
dotted lines show the spread of the fits on the 20 windows of _m2_10c.FITS."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_10c import FIT, FITS, FREQS, HOURS, SPEC, WINDOW

ALT = ("A map of the wave energy measured by a buoy off southern California from 26 to 30 November 2024. Time runs "
       "to the right over five days and the frequency goes up from 0.04 to 0.11 hertz. A dark band of swell "
       "appears near 0.05 hertz during the second day and climbs on a straight slant to about 0.07 hertz on the "
       "fifth day. A dashed line follows the band; two dotted lines close to it show the spread of the fits.")

F0, F1 = 0.04, 0.11


def edges(freqs):
    mid = (freqs[1:] + freqs[:-1]) / 2
    return np.concatenate([[freqs[0] - (mid[0] - freqs[0])], mid, [freqs[-1] + (freqs[-1] - mid[-1])]])


@figure("m2-10-buoy-spectrogram", size=(FULL, 2.8), alt=ALT)
def spectrogram(c):
    days = HOURS / 24
    f = ph.Frame(c, (0, 5), (F0, F1), box=(0, 0, 9.0, 4.2))
    e = edges(FREQS)
    hourly = SPEC.reshape(120, 2, -1).mean(axis=1)          # two spectra each hour
    smax = np.percentile(hourly[:, (FREQS > F0) & (FREQS < F1)], 99.5)
    for i in range(120):
        for j, fr in enumerate(FREQS):
            lo, hi = max(e[j], F0), min(e[j + 1], F1)
            if hi <= lo:
                continue
            k = min(1.0, hourly[i, j] / smax)
            level = round(k * 8) / 8
            if level < 0.125:
                continue
            c.path([f(i / 24, lo), f((i + 1) / 24, lo), f((i + 1) / 24, hi), f(i / 24, hi)], color=None,
                   closed=True, fill=tint("accent", 1 - 0.85 * level), layer=0)
    f.axes("t", "f", "d", "Hz", xticks=(0, 1, 2, 3, 4, 5), yticks=(0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11),
           grid=False, over=0.3)
    t0, t1 = 1.0, 4.75
    c.path(f.fn(lambda d: FIT["a"] + FIT["b"] * 24 * d, t0, t1, 2), color="ink", width=style.VECTOR, dash="dashed")
    for pick in (min, max):
        q = pick(FITS, key=lambda q: q["D"])
        c.path(f.fn(lambda d, q=q: q["a"] + q["b"] * 24 * d, t0, t1, 2), color="ink", width=style.CONSTR,
               dash="dotted")
    c.label(f(t1, FIT["a"] + FIT["b"] * 24 * t1), "f = m\\,(t - t_0)", pos="above left", halo=True)
    assert days[0] < 0.01 and WINDOW == (36.0, 102.0)
