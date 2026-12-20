"""M2, Chapter 9, fig:fou-opening. A model of a voice that says the vowels /a/, /i/ and /u/ in one breath, with the
pitch falling from 140 to 100 Hz: (a) the signal, (b) its spectrogram (Hann windows of 32 ms every 8 ms, sampled at
8 kHz, the high frequencies boosted by a first difference). The signal comes from the source and filter model of _m2_09.py with the formants of Peterson and Barney
(1952); it is not a recording."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FORMANTS, shade, stft, voice

FS = 8000
SEG = [("a", 0.05, 0.40), ("i", 0.50, 0.85), ("u", 0.95, 1.30)]

ALT = ("(a) A signal 1.35 seconds long that wiggles fast; its loudness changes a little from one vowel to the next. "
       "(b) Its spectrogram: time across, frequency up to 3.5 kilohertz, darker for more sound, with the high frequencies boosted. Each vowel shows a "
       "stack of thin horizontal stripes, the harmonics, that slope gently down as the pitch falls. The stripes are "
       "dark in a few bands, the formants, and the bands sit at different heights for the three vowels: two low "
       "bands close together near 1 kilohertz for a, one band near 0.3 kilohertz and one near 2.3 kilohertz for i, and two low "
       "bands below 1 kilohertz for u.")


def signal():
    t = np.arange(int(1.35 * FS)) / FS
    f1 = 140 - 40 * t / 1.35
    F = np.zeros((len(t), 3))
    keys = [np.array(FORMANTS[v], float) for v, _, _ in SEG]
    for k in range(3):
        F[:, k] = np.interp(t, [0, 0.40, 0.50, 0.85, 0.95, 1.35],
                            [keys[0][k], keys[0][k], keys[1][k], keys[1][k], keys[2][k], keys[2][k]])
    env = np.clip(np.minimum(t, 1.35 - t) / 0.04, 0, 1)
    return t, env * voice(t, f1, F)


@figure("m2-09-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    t, x = signal()
    fa = ph.Frame(c, (0, 1.35), (-1.05, 1.05), box=(0, 4.15, 9, 5.05))
    c.segment(fa(0, 0), fa(1.35, 0), color="light", width=style.GRID)
    k = slice(None, None, 2)
    fa.curve((t[k], x[k] / np.abs(x).max()), color="ink", width=0.3)
    c.label(fa(0, 1.0), "(a)~\\text{the signal}", pos="above right", math=True)
    # Boost the high frequencies by a first difference, as speech spectrograms do, so the upper formants show.
    xp = np.append(x[0], x[1:] - 0.95 * x[:-1])
    ts, fs, db = stft(xp, FS, 256, 64)
    fr = ph.Frame(c, (0, 1.35), (0, 3500), box=(0, 0, 9, 3.6))
    shade(c, fr, ts, fs, db, fmax=3500)
    fr.axes("t", "f", "s", "kHz", xticks=[0, 0.5, 1.0], yticks=[0, 1000, 2000, 3000],
            yticklabels=["0", "1", "2", "3"], grid=False)
    for v, t0, t1 in SEG:
        c.label(fr(0.5 * (t0 + t1), 3500), f"\\text{{/{v}/}}", pos="above", gap=3)
    c.label(fr(1.35, 3500), "(b)", pos="above left", gap=3)
