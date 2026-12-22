"""F2, Chapter 2, fig:ins-spring-lab-record. The simulated records of @lab:ins-spring-period.

The records are made here by the code of the simulation of the lab, with its parameters and seeds: a mass of 0.200 kg on
a spring of 12.0 N/m (T = 0.8112 s), an acceleration amplitude of 3.0 m/s^2, a sampling phase drawn at random, and a
Gaussian noise of 0.9 mg at 50 Hz (seed 3) and 1.8 mg at 200 Hz (seed 2). The time of a peak is that of the largest
sample within a quarter period of the true peak. (a) and (b) The first 2.5 s, with the largest sample of each of its
three peaks marked; an inset magnifies 60 ms around the second peak, where at 200 Hz the noise shows against the true
sine. (c) The 20 single periods of each record. At 50 Hz they are all 800 ms or 820 ms (asserted); the period from 20
periods is 0.8110 s at 50 Hz and 0.8115 s at 200 Hz, and the scatter of the single periods is 10.2 ms and 13.0 ms
(asserted, the numbers of the table of the lab).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K = 0.200, 12.0                       # kg, N/m
T_TRUE = 2 * math.pi * math.sqrt(M / K)  # s
A = 3.0                                  # m/s^2, amplitude of the acceleration
G0 = 9.80665
RUNS = {50: (0.9, 3), 200: (1.8, 2)}     # rate in Hz: (RMS noise in mg from the BMI160 data sheet, seed)


def record(fs):
    noise_mg, seed = RUNS[fs]
    rng = np.random.default_rng(seed)
    dt = 1 / fs
    t = rng.uniform(0, dt) + dt * np.arange(int(18.5 * fs))
    a = A * np.cos(2 * math.pi / T_TRUE * (t - 0.3)) + rng.normal(0, noise_mg * 1e-3 * G0, t.size)
    return t, a


def peaks(t, a):
    out = []
    for j in range(21):
        tc = 0.3 + j * T_TRUE
        sel = (t > tc - T_TRUE / 4) & (t < tc + T_TRUE / 4)
        out.append(t[np.argmax(np.where(sel, a, -np.inf))])
    return np.array(out)


REC = {fs: record(fs) for fs in RUNS}
PK = {fs: peaks(*REC[fs]) for fs in RUNS}
D = {fs: 1000 * np.diff(PK[fs]) for fs in RUNS}              # ms
T20 = {fs: (PK[fs][20] - PK[fs][0]) / 20 for fs in RUNS}     # s
SHOW = 2.5                                                    # s
assert round(T_TRUE, 4) == 0.8112
assert set(np.round(D[50]).astype(int).tolist()) == {800, 820}
assert round(T20[50], 4) == 0.8110 and round(T20[200], 4) == 0.8115
assert round(float(D[50].std(ddof=1)), 1) == 10.2 and round(float(D[200].std(ddof=1)), 1) == 13.0
assert [int(np.sum(PK[fs] < SHOW)) for fs in RUNS] == [3, 3]
assert 785 < min(D[200].min(), D[50].min()) and max(D[200].max(), D[50].max()) < 840
TC1, HW = 0.3 + T_TRUE, 0.030                                 # the peak of the inset and its half-width, s
IN_LO, IN_HI = 2.86, 3.06
for _fs in RUNS:
    _t, _a = REC[_fs]
    _w = (_t > TC1 - HW) & (_t < TC1 + HW)
    assert IN_LO < _a[_w].min() and _a[_w].max() < IN_HI
assert [int(np.sum((REC[fs][0] > TC1 - HW) & (REC[fs][0] < TC1 + HW))) for fs in RUNS] == [3, 12]

ALT = ("Simulated data, in three panels. (a) A plot of the vertical acceleration, in m/s^2, from -3 to +3, against "
       "time, from 0 to 2.5 s, at 50 Hz: dots 20 ms apart, joined by a line, trace a smooth cosine of period 0.81 s "
       "with peaks near 0.30, 1.11 and 1.92 s, and the largest sample of each peak is marked. An inset on the right "
       "magnifies 60 ms around the peak near 1.11 s, from 2.86 to 3.06 m/s^2: it holds three samples, close to a "
       "dashed curve of the true signal, and the largest is marked. (b) The same at 200 Hz, with dots 5 ms apart. "
       "In its inset twelve samples scatter by about 0.02 m/s^2 about the dashed curve, and the largest, "
       "marked, is one that the noise lifts. (c) A plot of the single periods, in ms, from 785 to 840, against "
       "their number, from 1 to 20. Filled dots for 50 Hz lie only at 800 and 820 ms. Open circles for 200 Hz "
       "spread from 790 to 835 ms. A solid line at 811.0 ms is the period from 20 periods at 50 Hz, and a dashed "
       "line at 811.5 ms is that at 200 Hz; the two lines nearly coincide and are labelled T 20.")


def trace(c, fs, r):
    t, a = REC[fs]
    w = t < SHOW
    f = ph.Frame(c, (0, SHOW), (-3.6, 3.6), box=(0, 0, 3.3, 1.0))
    f.axes("t", "a", "s", r"m/s^2", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=(-3, 0, 3), grid=False, xat=-3.6,
           over=0.1)
    c.segment(f(0, 0), f(SHOW, 0), color="muted", width=style.CONSTR)
    f.curve((t[w], a[w]), color="ink", width=style.CONSTR)
    for x, y in zip(t[w], a[w]):
        f.point(x, y, r=r)
    for p in PK[fs][PK[fs] < SHOW]:
        f.point(p, a[t == p][0], color="accent", r=2.4)
    # the inset: 60 ms around the second peak
    w = (t > TC1 - HW) & (t < TC1 + HW)
    g = ph.Frame(c, (TC1 - HW, TC1 + HW), (IN_LO, IN_HI), box=(3.85, 0.0, 4.65, 1.0))
    c.polygon([g(TC1 - HW, IN_LO), g(TC1 + HW, IN_LO), g(TC1 + HW, IN_HI), g(TC1 - HW, IN_HI)], color="muted",
              width=style.CONSTR)
    g.curve(lambda x: A * math.cos(2 * math.pi / T_TRUE * (x - 0.3)), TC1 - HW, TC1 + HW, color="muted",
            width=style.CTRL, dash="dashed")
    g.curve((t[w], a[w]), color="ink", width=style.CONSTR)
    for x, y in zip(t[w], a[w]):
        g.point(x, y, r=1.3)
    p1 = PK[fs][1]
    g.point(p1, a[t == p1][0], color="accent", r=2.4)
    c.text(g(TC1, IN_LO), "60 ms", pos="below", color="mutedtext")
    for y in (2.9, 3.0):
        c.tick(g(TC1 + HW, y), (1, 0))
        c.label(g(TC1 + HW, y), f"{y:.1f}", pos="right", size="footnotesize", gap=2.6, tick=True)


@figure("f2-02-lab-record", size=(FULL, 3.6), panels=3, cols=1, aspect="auto", share=False, alt=ALT)
def lab_record(pa, pb, pc):
    trace(pa, 50, 1.0)
    pa.caption = "50 Hz"
    trace(pb, 200, 0.6)
    pb.caption = "200 Hz"

    h = ph.Frame(pc, (0, 21), (785, 840), box=(0, 0, 3.3, 1.0))
    h.axes("n", r"T_n", "", "ms", xticks=(1, 5, 10, 15, 20), yticks=(790, 810, 830), grid=False, over=0.1)
    pc.segment(h(0.5, 1000 * T20[50]), h(20.5, 1000 * T20[50]), color="accent", width=style.CTRL)
    pc.segment(h(0.5, 1000 * T20[200]), h(20.5, 1000 * T20[200]), color="accent", width=style.CTRL, dash="dashed")
    pc.label(h(20.5, 1000 * (T20[50] + T20[200]) / 2), r"T_{20}", pos="right", color="accent")
    n = np.arange(1, 21)
    for x, y in zip(n, D[50]):
        h.point(x, y, r=2.0)
    for x, y in zip(n, D[200]):
        h.point(x, y, r=2.0, hollow=True)
    lx = 25.5
    pc.point(h(lx, 832), r=2.0)
    pc.text(h(lx + 0.5, 832), "50 Hz", pos="right")
    pc.point(h(lx, 792), r=2.0, hollow=True)
    pc.text(h(lx + 0.5, 792), "200 Hz", pos="right")
    pc.caption = "single periods"
