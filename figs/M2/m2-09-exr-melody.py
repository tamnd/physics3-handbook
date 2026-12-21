"""M2, Chapter 9, fig:fou-exr-melody. The spectrogram of three notes of a model recorder for exr:fou-melody: C5, E5
and G5 (523.25, 659.26 and 783.99 Hz), each 0.35 s long with 0.05 s of silence after it, with the harmonics 2 and 3
at 0.3 and 0.15 of the fundamental. Hann windows of 50 ms every 5 ms at 8 kHz, shaded as fig:fou-spectrogram-whistle."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _m2_09 import shade, stft

ALT = ("A spectrogram from 0 to 1.2 seconds and from 0 to 2.5 kilohertz. Three notes follow one another, each about "
       "0.35 seconds long with a short gap. Each note is a stack of three dark horizontal lines: the lowest and "
       "darkest is the fundamental, near 0.52, 0.66 and 0.78 kilohertz for the three notes, and two fainter lines "
       "sit at two and three times that frequency.")

RATE = 8000.0
NOTES = (523.25, 659.26, 783.99)


def signal():
    t = np.arange(int(1.2 * RATE)) / RATE
    x = np.zeros_like(t)
    for k, f in enumerate(NOTES):
        on = (t >= 0.4 * k) & (t < 0.4 * k + 0.35)
        for n, a in ((1, 1.0), (2, 0.3), (3, 0.15)):
            x += np.where(on, a * np.sin(2 * math.pi * n * f * t), 0.0)
    return x


@figure("m2-09-exr-melody", size=(FULL, 2.6), alt=ALT)
def exr_melody(c):
    ts, fs, db = stft(signal(), RATE, 400, 40)
    fr = ph.Frame(c, (0, 1.2), (0, 2500), box=(0, 0, 8.0, 3.4))
    shade(c, fr, ts, fs, db, fmax=2500)
    fr.axes("t", "f", "s", "kHz", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
            yticks=[0, 500, 1000, 1500, 2000, 2500], yticklabels=["0", "0.5", "1", "1.5", "2", "2.5"], grid=False)
