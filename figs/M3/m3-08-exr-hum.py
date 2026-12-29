"""M3, Chapter 8, fig:gyr-exr-hum. A computed model, not a recording: the spectrum a phone might show of the hum of
the toy gyroscope of the lab spinning at 47.0 turns a second, on 0 to 400 Hz in dB. The rotor sings at its turning
rate and its harmonics, 47, 94, 141 and 188 Hz, each a narrow peak (half width 1.5 Hz) over a noise floor near -72 dB;
the heights fall from the second harmonic up (-31, -40, -47 dB), and the fundamental (-37 dB) is weaker than the
second harmonic because the small microphone of a phone loses the low notes. The noise of the floor is from numpy
default_rng(47)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F1 = 47.0
LEVEL = (-37.0, -31.0, -40.0, -47.0)          # the heights of the four peaks, dB
FF = np.linspace(0, 400, 4001)
_rng = np.random.default_rng(47)
FLOOR = 10 ** ((-72 + 4 * np.exp(-FF / 60) + _rng.normal(0, 1.6, FF.size)) / 10)
PEAKS = sum(10 ** (lv / 10) / (1 + ((FF - n * F1) / 1.5) ** 2) for n, lv in enumerate(LEVEL, 1))
DB = 10 * np.log10(FLOOR + PEAKS)
TOPS = [float(FF[np.argmax(np.where(abs(FF - n * F1) < 10, DB, -200))]) for n in range(1, 5)]
HIGH = [float(np.max(np.where(abs(FF - n * F1) < 10, DB, -200))) for n in range(1, 5)]
assert TOPS == [47.0, 94.0, 141.0, 188.0]
assert HIGH[0] < HIGH[1] and HIGH[1] > HIGH[2] > HIGH[3] and all(abs(h - lv) < 0.5 for h, lv in zip(HIGH, LEVEL))
assert np.max(DB[FF > 200]) < -60 and np.min(DB) > -85
ALT = ("A computed model of a spectrum, not a recording: sound level in decibels against frequency from 0 to 400 "
       "hertz. A ragged noise floor runs near minus 72 decibels. Four narrow peaks rise from it at 47, 94, 141 and "
       "188 hertz. The peak at 94 is the tallest, near minus 31; the one at 47 is lower, near minus 37, and those "
       "at 141 and 188 fall to near minus 40 and minus 47. Nothing stands above the floor beyond 200 hertz.")


@figure("m3-08-exr-hum", size=(0.7 * FULL, 2.3), alt=ALT)
def hum(c):
    f = ph.Frame(c, (0, 400), (-85, -25), box=(0, 0, 3.4, 2.0))
    f.axes("f", "", "Hz", "", xticks=[0, 100, 200, 300, 400], yticks=[-80, -60, -40])
    c.label(f(0, -25) + (0, 0.22), r"\text{level (dB)}", pos="right", gap=2)
    f.curve((FF, DB), color="accent", width=style.CTRL)
    for n, (x, h) in enumerate(zip(TOPS, HIGH), 1):
        c.label(f(x, h), rf"{x:.0f}", pos="above", gap=2, size="small")
    c.label(f(400, -28), r"\text{a model, not a recording}", pos="left", gap=0, size="small", color="mutedtext")
