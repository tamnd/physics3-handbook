"""F2, Chapter 2, fig:ins-sampled-peak. A peak between two samples.

(a) The sine a/A = cos(2 pi t/T) with T = 0.8112 s, the period of the lab, near its peak at t = 0, and its samples at
50 Hz, 20 ms apart, with the phase that puts one sample 6 ms after the peak: the samples are at 6 + 20k ms. The
largest of them is the one at +6 ms (asserted), so the time of the largest sample is 6 ms late. (b) The error of the
peak time, the time of the largest sample minus that of the peak, against the phase phi of the samples, the time from
the peak to the next sample. For a smooth peak with no noise the largest sample is the nearest one, so the error is
phi for phi < dt/2 and phi - dt above: a sawtooth between -dt/2 = -10 ms and +dt/2 = +10 ms (asserted from the
samples of the sine). The point phi = 6 ms is the case of (a).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = 0.8112                  # s, the period of the lab
DT = 20.0                   # ms, 50 Hz
PHI = 6.0                   # ms, the phase of (a)
W = 60.0                    # ms, the half-width of the window of (a)


def sig(t_ms):
    return math.cos(2 * math.pi * t_ms / (1000 * T))


def error(phi):
    """The time of the largest sample minus the time of the peak, for samples at phi + k dt (no noise)."""
    ts = [phi + k * DT for k in range(-5, 6)]
    return max(ts, key=sig)


SAMPLES = [PHI + k * DT for k in range(-3, 3)]
assert SAMPLES == [-54.0, -34.0, -14.0, 6.0, 26.0, 46.0] and all(abs(t) < W for t in SAMPLES)
assert error(PHI) == 6.0
PHIS = [0.5 * i for i in range(81)]
assert all(abs(error(p) - ((p + DT / 2) % DT - DT / 2)) < 1e-9
           for p in PHIS if abs(p % DT - DT / 2) > 1e-9)
assert max(error(p) for p in PHIS) <= DT / 2 and min(error(p) for p in PHIS) >= -DT / 2

ALT = ("Two panels. (a) A plot of the acceleration divided by its amplitude, from 0.85 to 1, against the time from "
       "the true peak, from -60 ms to +60 ms. A curve of a sine wave of period 0.81 s rises to 1 at zero, where a "
       "dashed vertical line marks the true peak, and falls again. Six dots on the curve are the samples at 50 Hz, 20 "
       "ms apart, at -54, -34, -14, +6, +26 and +46 ms. The largest, at +6 ms, is marked, with a thin vertical line "
       "under it, and a label 6 ms above gives its time after the true peak. (b) A plot of the error of the peak "
       "time, in ms, from -10 to +10, against the phase of the samples, the time from the true peak to the next "
       "sample, from 0 to 40 ms. The error is a sawtooth: it rises with a slope of one from 0 to +10 ms at a phase of "
       "10 ms, jumps, along a dotted line, to -10 ms, rises to +10 ms at 30 ms, jumps again, and rises to 0 at 40 ms; "
       "a thin grey line marks zero. Dashed lines at -10 and +10 ms are labelled minus and plus half the sampling "
       "interval. A dot marks the phase of 6 ms, with the error +6 ms, the case of (a).")


@figure("f2-02-sampled-peak", size=(FULL, 2.1), panels=2, alt=ALT)
def sampled_peak(a, b):
    f = ph.Frame(a, (-W, W), (0.85, 1.01), box=(0, 0, 2.2, 1.45))
    f.axes("t", "a/A", "ms", "", xticks=(-60, -40, -20, 0, 20, 40, 60), yticks=(0.85, 0.9, 0.95, 1.0), grid=False)
    a.segment(f(0, 0.85), f(0, 1.01), color="muted", width=style.CTRL, dash="dashed")
    f.curve(sig, -W, W, color="ink", width=style.CTRL)
    for t in SAMPLES:
        if t != PHI:
            f.point(t, sig(t), r=2.0)
    a.segment(f(PHI, sig(PHI)), f(PHI, 0.85), color="accent", width=style.CONSTR)
    f.point(PHI, sig(PHI), color="accent", r=2.6)
    a.text((f(0, 1.0) + f(PHI, 1.0)) / 2 + (0, 0.1), "6 ms", pos="above", color="accent")
    a.caption = "samples at 50 Hz"

    g = ph.Frame(b, (0, 40), (-15, 12), box=(0, 0, 2.2, 1.45))
    g.axes(r"\varphi", "e", "ms", "ms", xticks=(0, 10, 20, 30, 40), yticks=(-10, 0, 10), grid=False, xat=-15)
    for y, lab in ((10, r"+\Delta t/2"), (-10, r"-\Delta t/2")):
        b.segment(g(0, y), g(40, y), color="muted", width=style.CONSTR, dash="dashed")
        b.label(g(40, y), lab, pos="right")
    b.segment(g(0, 0), g(40, 0), color="muted", width=style.CONSTR)
    for x0, x1, e0 in ((0, 10, 0), (10, 30, -10), (30, 40, -10)):
        g.curve(lambda p, x0=x0, e0=e0: e0 + (p - x0), x0, x1, color="accent")
    for x in (10, 30):
        b.segment(g(x, 10), g(x, -10), color="accent", width=style.CONSTR, dash="dotted")
    g.point(PHI, error(PHI), color="accent", r=2.6)
    b.label(g(PHI, error(PHI)), "6", pos="above left", color="accent")
    b.caption = "error of the peak time"
