"""F2, Chapter 2, fig:ins-peak-error. The standard uncertainty of a period from 20 periods against the sampling rate.

The swing is that of the lab: T = 0.8112 s and an acceleration amplitude A = 3.0 m/s^2, so A omega^2 = 180 m/s^4
with omega = 2 pi/T. The noise is that of the data sheet, 0.9 mg at 50 Hz, growing as the square root of the rate
(1.8 mg at 200 Hz). The sampling decides while the drop of the signal over one sampling interval from the peak,
A omega^2 dt^2/2, is at least two noise widths 2 sigma; then u(T) = dt/(N sqrt 6) with N = 20 (@eq:ins-peak-time).
Above, the half-width of a peak time is the delta of A omega^2 delta^2/2 = 2 sigma, and u(T) = 2 delta/(N sqrt 6).
The two meet at 66.5 Hz ("about 70 Hz"), where delta = dt and the judgement jumps by a factor of 2 (asserted). At
50 Hz the drop is 4.1 times the noise and u(T) = 0.41 ms; at 200 Hz it is 0.13 times, delta = 19.8 ms and
u(T) = 0.81 ms, the numbers of the lab (asserted). The clock, +-50 ppm as a rectangle, gives
0.8112 s x 5e-5/sqrt 3 = 23 us (asserted). Both axes are logarithmic: the frame holds log10 of the values.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T, A, N = 0.8112, 3.0, 20
AW2 = A * (2 * math.pi / T) ** 2
MG = 9.80665e-3                                       # m/s^2
F_LO, F_HI = 10.0, 1000.0


def sigma(fs):
    return 0.9 * MG * math.sqrt(fs / 50)


def delta(fs):
    return math.sqrt(4 * sigma(fs) / AW2)


def drop(fs):
    return 0.5 * AW2 / fs ** 2


def u_sampling(fs):
    return 1000 / fs / (N * math.sqrt(6))          # ms


def u_noise(fs):
    return 1000 * 2 * delta(fs) / (N * math.sqrt(6))  # ms


def u(fs):
    return u_sampling(fs) if drop(fs) >= 2 * sigma(fs) else u_noise(fs)


lo, hi = 50.0, 100.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if drop(mid) >= 2 * sigma(mid) else (lo, mid)
F_X = lo
U_CLOCK = 1000 * T * 5e-5 / math.sqrt(3)                 # ms
assert round(F_X, 1) == 66.5 and 60 < F_X < 75 and abs(delta(F_X) - 1 / F_X) < 1e-9
assert abs(u_noise(F_X) / u_sampling(F_X) - 2) < 1e-6
assert round(drop(50) / sigma(50), 1) == 4.1 and round(drop(200) / sigma(200), 2) == 0.13
assert round(u(50), 2) == 0.41 and round(1000 * delta(200), 1) == 19.8 and round(u(200), 2) == 0.81
assert round(1000 * U_CLOCK) == 23 and round(U_CLOCK, 2) == 0.02
assert round(u(10), 2) == 2.04 and round(u(1000), 2) == 1.21 and round(u_noise(F_X), 2) == 0.61

ALT = ("A plot on logarithmic axes of the standard uncertainty of a period from 20 periods, in ms, from 0.01 to 10, "
       "against the sampling rate, from 10 Hz to 1000 Hz. A curve falls in a straight line from 2.0 ms at 10 Hz to "
       "0.31 ms at 66 Hz, where the sampling decides. There a dotted vertical line jumps up by a factor of two to "
       "0.61 ms, and the curve, where the noise decides, rises slowly to 1.2 ms at 1000 Hz. A dashed horizontal line "
       "at 0.023 ms is the clock. Two dots, labelled lab, mark the simulated runs of the lab: 0.41 ms at 50 Hz on the "
       "falling part, and 0.81 ms at 200 Hz on the rising part.")

L10 = math.log10


@figure("f2-02-peak-error", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def peak_error(c):
    f = ph.Frame(c, (1, 3), (-2, 1), box=(0, 0, 3.0, 1.9))
    xt = (10, 20, 50, 100, 200, 500, 1000)
    yt = (0.01, 0.1, 1, 10)
    f.axes(r"f_\mathrm{s}", "u(T)", "Hz", "ms", xticks=[L10(x) for x in xt], yticks=[L10(y) for y in yt],
           xticklabels=[str(x) for x in xt], yticklabels=["0.01", "0.1", "1", "10"], grid=False)
    for k in (-2, -1, 0):
        for m in range(2, 10):
            c.tick(f(1, k + L10(m)), (1, 0), length=1.6)
    for k in (1, 2):
        for m in range(2, 10):
            c.tick(f(k + L10(m), -2), (0, 1), length=1.6)

    def pts(fa, fb, g, n=120):
        xs = [L10(fa) + (L10(fb) - L10(fa)) * i / n for i in range(n + 1)]
        return [x for x in xs], [L10(g(10 ** x)) for x in xs]

    f.curve(pts(F_LO, F_X, u_sampling), color="accent")
    f.curve(pts(F_X, F_HI, u_noise), color="accent")
    c.segment(f(L10(F_X), L10(u_sampling(F_X))), f(L10(F_X), L10(u_noise(F_X))), color="accent",
              width=style.CONSTR, dash="dotted")
    c.text(f(L10(20), L10(u_sampling(20))), "sampling", pos="above right", color="accent")
    c.text(f(L10(500), L10(u_noise(500))), "noise", pos="above", color="accent")
    c.segment(f(1, L10(U_CLOCK)), f(3, L10(U_CLOCK)), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(L10(500), L10(U_CLOCK)), "clock", pos="above", color="mutedtext")
    for fs, lab, pos in ((50, "lab, 50 Hz", "below left"), (200, "lab, 200 Hz", "below right")):
        f.point(L10(fs), L10(u(fs)), r=2.4)
        c.text(f(L10(fs), L10(u(fs))), lab, pos=pos)
