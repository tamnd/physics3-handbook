"""M2, Chapter 9, fig:fou-spectrogram-whistle. One second of a model whistle that rises from 1 to 2 kHz with a
vibrato of 6 Hz and +-40 Hz, and two clicks 1 ms long at 0.3 s and 0.7 s, sampled at 8 kHz. Two spectrograms with
Hann windows: (a) 4 ms (32 samples), (b) 64 ms (512 samples). The short window shows the clicks as thin vertical lines
and the whistle as a wide band; the long window shows the whistle as a thin line that wiggles and smears each click
over 64 ms."""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _m2_09 import shade, stft

ALT = ("Two spectrograms of the same second of sound, frequency up to 4 kilohertz against time. The sound is a "
       "whistle that rises from 1 to 2 kilohertz with a small wobble, and two short clicks. (a) With a short window "
       "the clicks are thin dark vertical lines through all frequencies, and the whistle is a broad blurry band. "
       "(b) With a long window the whistle is a thin line whose wobble can be seen, and the clicks are wide grey "
       "patches.")

FS = 8000


def signal():
    t = np.arange(FS) / FS
    f = 1000 + 1000 * t + 40 * np.sin(2 * np.pi * 6 * t)
    x = 0.5 * np.sin(2 * np.pi * np.cumsum(f) / FS)
    for t0 in (0.3, 0.7):
        x += np.where((t >= t0) & (t < t0 + 1e-3), 3.0, 0.0)
    return t, x


@figure("m2-09-spectrogram-whistle", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def specs(a, b):
    t, x = signal()
    for cv, win, hop, cap in ((a, 32, 8, "a window of 4 ms"), (b, 512, 32, "a window of 64 ms")):
        ts, fs, db = stft(x, FS, win, hop)
        fr = ph.Frame(cv, (0, 1), (0, 4000), box=(0, 0, 4.4, 3.0))
        shade(cv, fr, ts, fs, db, levels=(-6, -12, -18, -24, -30), tints=(85, 65, 45, 28, 14))
        fr.axes("t", "f", "s", "kHz", xticks=[0, 0.5, 1], yticks=[0, 1000, 2000, 3000, 4000],
                xticklabels=["0", "0.5", "1"], yticklabels=["0", "1", "2", "3", "4"], grid=False)
        cv.caption = cap
