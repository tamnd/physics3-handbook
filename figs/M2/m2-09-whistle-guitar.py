"""M2, Chapter 9, fig:fou-whistle-guitar. Two sounds over 2 periods of 110 Hz and their line spectra in dB below the
strongest line. (a) A whistle, close to a pure tone at 1 kHz: one line. (b) The force of a guitar string (f_1 = 110 Hz,
plucked at one fifth of its length) on the bridge. For the ideal string of Chapter 8 it follows the slope of the string
at the end, a train of rectangular pulses with a fifth of the period high; the harmonics have the amplitudes
|sin(n pi/5)|/n, with none at n = 5, 10, 15."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A whistle: a smooth sine wave with 18 cycles over 18 milliseconds, and a spectrum with a single line "
       "at 1 kilohertz. (b) A guitar string: a wave that jumps up for a fifth of each period and sits low for the "
       "rest, repeating every 9.1 milliseconds, and a spectrum of many lines 110 hertz apart that slowly get "
       "shorter, with gaps at 550, 1100, 1650 and 2200 hertz.")

F1 = 110.0
P = 0.2


def bridge(t):
    """The rectangular wave of duty P and period 1/F1 (t in s), with its mean removed."""
    return np.where(((t * F1 + P / 2) % 1) < P, 1.0, 0.0) - P


@figure("m2-09-whistle-guitar", size=(FULL, 2.8), panels=2, share=True, alt=ALT)
def whistle_guitar(a, b):
    T = 2 / F1 * 1e3
    t = np.linspace(0, T, 4001)
    n = np.arange(1, 21)
    amp = np.abs(np.sin(n * np.pi * P)) / n
    # the coefficients of the pulse train by a sum over one period
    tt = (np.arange(40000) + 0.5) / 40000 / F1
    for k in (1, 2, 3, 5, 7):
        c = abs(np.mean(bridge(tt) * np.exp(-2j * np.pi * k * F1 * tt)))
        assert abs(c - abs(np.sin(k * np.pi * P)) / (k * np.pi)) < 2e-4
    for cv in (a, b):
        fw = ph.Frame(cv, (0, T), (-1.1, 1.1), box=(0, 2.4, 4.4, 3.9))
        cv.segment(fw(0, 0), fw(T, 0), color="light", width=style.GRID)
        fs = ph.Frame(cv, (0, 2200), (-40, 6), box=(0, 0, 4.4, 1.7))
        fs.axes("f", "\\text{level}", "kHz", "dB", xticks=[0, 500, 1000, 1500, 2000],
                xticklabels=["0", "0.5", "1", "1.5", "2"], yticks=[-40, -20, 0], grid=True)
        if cv is a:
            fw.curve(lambda s: np.sin(2 * np.pi * 1.0 * s), 0, T, color="ink", width=style.VECTOR, n=1200)
            cv.segment(fs(1000, -40), fs(1000, 0), color="accent", width=style.VECTOR)
            cv.caption = "a whistle"
        else:
            y = bridge(t * 1e-3) / (1 - P)
            cut = np.nonzero(np.abs(np.diff(y)) > 0.5)[0]
            pts = []
            for i in range(len(t)):
                pts.append((t[i], y[i]))
                if i in cut:
                    pts.append((t[i + 1], y[i]))
            fw.curve((np.array([p[0] for p in pts]), np.array([p[1] for p in pts])), color="ink", width=style.VECTOR)
            for k, v in zip(n, 20 * np.log10(np.maximum(amp / amp.max(), 1e-6))):
                if v > -40:
                    cv.segment(fs(k * F1, -40), fs(k * F1, v), color="accent", width=style.VECTOR)
                else:
                    fs.point(k * F1, -40, color="accent", hollow=True, r=1.6)
            cv.caption = "a guitar string"
        cv.label(fw(T, 0), "t", pos="right", gap=3)
