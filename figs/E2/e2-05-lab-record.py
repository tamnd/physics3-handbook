"""E2, Chapter 5, fig:opa-lab-record. The sample record of lab:opa-integrator, simulated, not measured.

The model: an ideal op-amp with V_OS = +1.2 mV in series with the non-inverting input, V_CC = 4.950 V,
V_ref = 2.478 V, R = 99.6 kohm, R_p = 1.00 Mohm and a true C = 98.3 nF. Pin 8 is a square wave between 0 and
V_CC; the current (v_in - v_n)/R flows into C and R_p in parallel, v_n = V_ref + V_OS. Euler steps of 1 us, a
second to settle, then 300 readings of A0, one each 112 us, each N = int(1024 v / V_CC + noise), the noise
Gaussian with a standard deviation of half a step from random.Random(1). The input A1 reads V_ref 1000 times in the
same way, the noise from random.Random(2), and V_ref is the mean.

Only whole ramps count: a ramp that the end of the record cuts off is left out (at 50 Hz the last rising ramp, of
3.6 ms, would give 260 V/s, since the leak makes a ramp steepest at its start). The middle is the mean of the value
of each fitted line at the middle time of its ramp, averaged over the rising and over the falling ramps apart.

(a) The readings at 125 Hz over 16 ms with straight lines fitted to the ramps (0.3 ms left out at each end), and
V_ref as A1 reads it dashed. (b) The size of the triangle at 50, 125 and 250 Hz against f, on log scales, with the line
V_CC / (4 f R C) for C = 100 nF.

The table of the lab prints the slopes, sizes and middles found here.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V_CC, V_REF, R, C, R_P, V_OS = 4.950, 2.478, 99.6e3, 98.3e-9, 1.00e6, 1.2e-3
DTS, N_READ = 112e-6, 300
FREQS = (50, 125, 250)


def record(f: float) -> list[tuple[float, int]]:
    rng = random.Random(1)
    vn, u, dt, t, per = V_REF + V_OS, 0.0, 1e-6, 0.0, 1 / f
    out, nxt = [], 1.0
    while t < 1.0 + N_READ * DTS:
        vin = V_CC if (t % per) < per / 2 else 0.0
        u += ((vin - vn) / R - u / R_P) / C * dt
        t += dt
        if t >= nxt:
            out.append((nxt - 1.0, int(1024 * (vn - u) / V_CC + rng.gauss(0, 0.5))))
            nxt += DTS
    return out


def line(pts):
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    return b, my - b * mx


def ramps(rec, f):
    """The readings of each whole half period, in V, without 0.3 ms at each end: {k: [(t, v)]}."""
    half, segs = 0.5 / f, {}
    for t, n in rec:
        ph_ = t % half
        if 0.3e-3 <= ph_ <= half - 0.3e-3:
            segs.setdefault(int(t // half), []).append((t, n * V_CC / 1024))
    return {k: v for k, v in segs.items() if (k + 1) * half <= rec[-1][0]}


RNG_A1 = random.Random(2)
A1 = sum(int(1024 * V_REF / V_CC + RNG_A1.gauss(0, 0.5)) for _ in range(1000)) / 1000 * V_CC / 1024


RES = {}
for f_ in FREQS:
    rec_ = record(f_)
    up, dn, mu, md = [], [], [], []
    for k_, v_ in ramps(rec_, f_).items():
        s_, i_ = line(v_)
        (up if s_ > 0 else dn).append(s_)
        (mu if s_ > 0 else md).append(i_ + s_ * (k_ + 0.5) * 0.5 / f_)
    vs = [n * V_CC / 1024 for _, n in rec_]
    mid = (sum(mu) / len(mu) + sum(md) / len(md)) / 2
    RES[f_] = (rec_, sum(up) / len(up), sum(dn) / len(dn), max(vs) - min(vs), (mid - A1) * 1e3)

TABLE = {50: (252.9, -252.5, 2.523, 43.7), 125: (252.7, -252.4, 1.010, 43.6), 250: (252.4, -252.3, 0.508, 43.4)}
for f_, (a_, b_, c_, d_) in TABLE.items():
    _, up_, dn_, pp_, mid_ = RES[f_]
    assert round(up_, 1) == a_ and round(dn_, 1) == b_ and round(pp_, 3) == c_ and round(mid_, 1) == d_, (f_, RES[f_][1:])
PRED = V_CC / (2 * R * 100e-9)
SLOPE = sum(RES[f_][1] - RES[f_][2] for f_ in FREQS) / 6
assert round(PRED, 1) == 248.5 and round(SLOPE, 1) == 252.5 and abs(PRED * 100e-9 / SLOPE - 98.4e-9) < 0.05e-9

ALT = ("Two graphs. (a) Voltage against time from 0 to 16 milliseconds: dots climb and fall in straight lines, a "
       "triangle between about 2.02 and 3.03 volts with four ramps, each with a fitted line through it; a dashed "
       "line at V ref, about 2.48 volts as the input A1 reads it, lies a little below the middle of the triangle. "
       "(b) The size of the triangle "
       "against the frequency, both on logarithmic scales: three dots at 50, 125 and 250 hertz, at about 2.5, 1.0 "
       "and 0.5 volts, sit just above a falling straight line.")


@figure("e2-05-lab-record", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def lab_record(a, b):
    rec, *_ = RES[125]
    f = ph.Frame(a, (0, 16), (1.9, 3.15), box=(0, 0, 2.4, 1.6))
    f.axes("t", "v", "ms", "V", xticks=[0, 4, 8, 12, 16], xticklabels=["0", "4", "8", "12", "16"],
           yticks=[2.0, 2.5, 3.0], yticklabels=["2.0", "2.5", "3.0"], grid=True)
    a.path([f(0, A1), f(16, A1)], color="ink", width=style.CTRL, dash="dashed")
    a.label(f(16, A1), r"V_\mathrm{ref}", pos="right", size="footnotesize", gap=2)
    for t, n in rec:
        if t <= 16e-3:
            f.point(t * 1e3, n * V_CC / 1024, r=0.9, color="accent")
    for k, pts in ramps(rec, 125).items():
        if pts[-1][0] <= 16e-3:
            s, i = line(pts)
            t0, t1 = k * 4e-3, (k + 1) * 4e-3
            a.path([f(t0 * 1e3, i + s * t0), f(t1 * 1e3, i + s * t1)], color="ink", width=style.CTRL)
    a.caption = "the record at 125 Hz"
    g = ph.Frame(b, (math.log10(30), math.log10(400)), (math.log10(0.3), math.log10(4)), box=(0, 0, 1.8, 1.6))
    g.axes("f", r"\mathrm{size}", "Hz", "V", xticks=[math.log10(x) for x in (50, 100, 200)],
           xticklabels=["50", "100", "200"],
           yticks=[math.log10(y) for y in (0.5, 1, 2)], yticklabels=["0.5", "1", "2"], grid=True)
    g.curve(lambda x: math.log10(V_CC / (4 * 10 ** x * R * 100e-9)), math.log10(30), math.log10(400), n=50,
            color="ink", width=style.CTRL)
    for f_ in FREQS:
        g.point(math.log10(f_), math.log10(RES[f_][3]), r=1.6, color="accent")
    b.caption = "the size of the triangle"
