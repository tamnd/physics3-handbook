"""M2, Chapter 12, fig:itf-exr-record (problem exr:itf-phone-clocks). Two phones play the same 2.000 kHz test tone
from one file, each from its own clock. A microphone records the amplitude of the change of pressure over a minute.
The amplitudes of the two waves at the microphone are 10 mPa and 8 mPa, and the clocks differ by 50 parts per
million, so the two frequencies differ by 0.10 Hz. The recorded amplitude is |A1 + A2 e^{i phi(t)}| with
phi(t) = 2 pi (0.10 Hz) t + phi_0, phi_0 = 0.2 pi: between A1 - A2 = 2 mPa (at t = 4, 14, ..., 54 s) and A1 + A2 =
18 mPa (at t = 9, 19, ..., 59 s)."""

import math

import numpy as np

from phb.figlib import TEXT_WIDTH, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the recorded amplitude in millipascals against the time from 0 to 60 seconds. The curve rises and "
       "falls six times. It drops to a sharp low of 2 millipascals at 4, 14, 24, 34, 44 and 54 seconds, and it "
       "reaches broad highs of 18 millipascals half way between. A grid helps to read the values.")

A1, A2, DF, PHI0 = 10.0, 8.0, 0.10, 0.2 * math.pi
assert abs(2000.0 * 50e-6 - DF) < 1e-12


def amp(t):
    return np.abs(A1 + A2 * np.exp(1j * (2 * math.pi * DF * t + PHI0)))


@figure("m2-12-exr-record", size=(0.85 * TEXT_WIDTH, 2.0), aspect="auto", alt=ALT)
def record(c):
    f = ph.Frame(c, (0, 60), (0, 20), box=(0, 0, 5.4, 2.4))
    f.axes("t", "A", xunit="\\mathrm{s}", yunit="\\mathrm{mPa}", xticks=[0, 10, 20, 30, 40, 50, 60],
           yticks=[0, 5, 10, 15, 20], grid=True)
    ts = np.linspace(0, 60, 2401)
    f.curve((ts, amp(ts)))
    assert abs(amp(4.0) - 2.0) < 1e-9 and abs(amp(9.0) - 18.0) < 1e-9
