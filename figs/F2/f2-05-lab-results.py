"""F2, Chapter 5, fig:bdg-lab-results. The simulated readings of the phone-pendulum lab; nothing here was measured.
(a) Simulated angular velocity of run 1 from the gyroscope, sampled at 100 Hz for the first 6 s: the amplitude of the
angle decays from 0.13 rad to 0.11 rad over the 36 s of the run, omega = (2 pi theta / T) cos(2 pi t / T) with
T = TBAR, plus normal gyroscope noise of standard deviation 0.004 rad/s from numpy.random.default_rng(55); the peaks,
each the largest sample within half a period, are marked with dots. (b) The five simulated periods RUNS of _f2_05,
each from twenty periods, as dots against the run number, with the mean TBAR = 1.800226 s as a line and the band
TBAR +- s(Tbar) shaded. (c) The budget after the pencil (_f2_05.CH_A) as horizontal bars of |u_i(g)| with the
share of each input, and the combined standard uncertainty u_c = 0.0187 m/s^2 as a last bar.
"""

import math

import numpy as np
from _f2_05 import CH_A, LABELS, NAMES, RUNS, S_MEAN, SHARE_A, TBAR, UC_A

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS, DUR, RUN = 100, 6.0, 36.0
TH0, TH1, NOISE, SEED = 0.13, 0.11, 0.004, 55
rng = np.random.default_rng(SEED)
t = np.arange(0, DUR + 1e-9, 1 / FS)
theta = TH0 * (TH1 / TH0) ** (t / RUN)
omega = 2 * math.pi * theta / TBAR * np.cos(2 * math.pi * t / TBAR) + rng.normal(0, NOISE, t.size)
half = int(FS * TBAR / 2)
PEAKS = [i for i in range(t.size) if omega[i] > 0.3 and omega[i] == omega[max(0, i - half):i + half + 1].max()]

assert round(2 * math.pi * TH0 / TBAR, 2) == 0.45 and abs(float(omega.max()) - 0.45) < 0.01
assert len(PEAKS) == 4 and len(t) == 601
assert len(RUNS) == 5 and round(TBAR, 6) == 1.800226 and round(S_MEAN * 1e3, 4) == 0.1109
assert round(UC_A, 4) == 0.0187
assert [round(SHARE_A[k], 1) for k in NAMES] == [10.6, 67.3, 0.5, 0.9, 18.1, 2.5]

ALT = ("Three panels of simulated data. (a) A noisy cosine wave of angular velocity omega in rad/s against time t "
       "from 0 to 6 s, swinging between about -0.45 and 0.45, with dots on its four peaks near 0, 1.8, 3.6 and 5.4 s. "
       "(b) Five dots, the periods T in s of runs 1 to 5, between 1.8000 and 1.8006, with a horizontal line at the "
       "mean 1.800226 labelled T bar and a shaded band about it. (c) Horizontal bars of u_i(g) in m/s^2 for l, d, T, "
       "theta_0, r_g^2 and C_b, each with its share: 10.6, 67.3, 0.5, 0.9, 18.1 and 2.5 percent; the bar of d is the "
       "longest and highlighted, and a last bar u_c reaches 0.0187.")


def wave(c):
    f = ph.Frame(c, (0, DUR), (-0.55, 0.55), box=(0, 0, 4.2, 2.4))
    f.axes("t", r"\omega", "s", "rad/s", xticks=(0, 2, 4, 6), yticks=(-0.4, 0, 0.4), grid=False, over=0.15)
    c.path([f(a, b) for a, b in zip(t, omega, strict=True)], color="accent", width=style.CTRL)
    for i in PEAKS:
        c.point(f(t[i], omega[i]), color="ink", r=1.6)


def runs(c):
    lo, hi = 1.79990, 1.80070
    f = ph.Frame(c, (0.4, 5.6), (lo, hi), box=(0, 0, 3.0, 2.4))
    yt = (1.8000, 1.8002, 1.8004, 1.8006)
    f.axes(r"\text{run}", "T", "", "s", xticks=range(1, 6), yticks=yt, yticklabels=[f"{y:.4f}" for y in yt], grid=False,
           over=0.15)
    c.region([f(0.4, TBAR - S_MEAN), f(5.6, TBAR - S_MEAN), f(5.6, TBAR + S_MEAN), f(0.4, TBAR + S_MEAN)],
             color="accent")
    c.segment(f(0.4, TBAR), f(5.6, TBAR), color="accent", width=style.CURVE)
    c.label(f(5.6, TBAR), r"\bar{T}", pos="right", color="accent", gap=3)
    for k, v in enumerate(RUNS, 1):
        c.point(f(k, v), color="ink", r=1.8)


def bars(c):
    xmax = 0.025
    f = ph.Frame(c, (0, xmax), (0, 8), box=(0, 0, 4.0, 3.5))
    f.axes("", "", "", "", xticks=(0, 0.01, 0.02), yticks=[], grid=False, over=(0.1, 0.0))
    big = max(NAMES, key=lambda k: abs(CH_A[k]))
    rows = [(LABELS[k], abs(CH_A[k]), f"{SHARE_A[k]:.1f}\\,\\%", k == big) for k in NAMES]
    rows.append((r"u_\mathrm{c}", UC_A, f"{UC_A:.4f}", None))
    for i, (lab, v, note, hi) in enumerate(rows):
        y = 7.3 - i - (0.35 if hi is None else 0)
        col = "ink" if hi is None else ("accent" if hi else "muted")
        c.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=col, width=style.CTRL,
                  fill="light" if col == "muted" else col)
        assert hi is not None or v < xmax
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(v, y), note, pos="right", gap=3, size="footnotesize")
    c.label(f(xmax, 0) + (0.1, 0), r"u_i(g)\ (\mathrm{m/s^2})", pos="right", gap=3)


@figure("f2-05-lab-results", size=(FULL, 3.6), panels=3, cols=2, ratios=(1.25, 1), alt=ALT)
def lab_results(a, b, c):
    wave(a)
    runs(b)
    bars(c)
