"""F3, Chapter 11: the simulated readings of the lab of the tower, lab:eig-tower.

The readings are simulated, not measured. The true tower: storeys of the sideways stiffness K_TRUE = 812, 790 and 805
N/m from the bottom up; floors (a cross ruler and its plasticine) of 201, 199 and 202 g; columns of two rulers of 0.4
g/cm, 9 cm a storey, so 7.2 g a storey, half of each storey lumped on the floor above and half on the floor below:
DM = 7.2, 7.2 and 3.6 g. The damping ratios of the three modes are 0.020, 0.015 and 0.015.

The static push (numpy default_rng, seed 2032, drawn in this order): a thread from the top floor over a pencil carries
100 to 500 g in steps of 100 g, g = 9.81 m/s^2. Each storey carries the whole pull F, so floor i shifts by the sum of
F/k up to i. Each shift is read from a photo against mm paper with a random error of 0.15 mm and rounded to 0.1 mm.
The storey shifts are the differences of the floor shifts, and each k is the slope F/d of a line through the origin,
by least squares, with the error of the slope from the scatter (n - 1 = 4). The model frequencies are those of
K and M from the measured k and the weighed floors, by @eq:eig-mass-weighted; their uncertainties are the standard
deviations of 2000 draws with k within its error and each floor mass within 0.6 g.

The video: three taps, on floors 1, 2 and 3 in turn. A tap gives the floor a start speed of 0.25 m/s times the
floor's share in each mode (the floors start at rest at their places); the floors then move as the sum of the three
damped modes of the true tower. The phone films 4 s at 240 frames per second, and Tracker reads each floor to 0.1 mm
with a random error of 0.05 mm. A Hann window, padding to 16 times the length, and a parabola through the three
highest points of each peak give the peak frequency; each mode is read on the floor where its peak is highest.
"""

from __future__ import annotations

import numpy as np

G = 9.81
K_TRUE = np.array([812.0, 790.0, 805.0])
M_TRUE = np.array([0.201, 0.199, 0.202])
DM = np.array([0.0072, 0.0072, 0.0036])
ZETA = np.array([0.020, 0.015, 0.015])
LOADS = np.array([0.100, 0.200, 0.300, 0.400, 0.500])
FPS, T_REC, PAD = 240, 4.0, 16
SEED = 2032
BANDS = ((3.0, 6.0), (10.0, 15.0), (15.0, 21.0))


def kmat(k):
    return np.array([[k[0] + k[1], -k[1], 0.0], [-k[1], k[1] + k[2], -k[2]], [0.0, -k[2], k[2]]])


def modes(k, m):
    """The frequencies (Hz) and the shapes (columns, floor shifts) of storeys k and floors m."""
    s = np.diag(1 / np.sqrt(m))
    w2, v = np.linalg.eigh(s @ kmat(k) @ s)
    return np.sqrt(w2) / (2 * np.pi), s @ v


def spectrum(x):
    n = len(x)
    win = np.hanning(n)
    fr = np.fft.rfftfreq(PAD * n, 1 / FPS)
    return fr, np.abs(np.fft.rfft((x - x.mean()) * win, PAD * n)) * 2 / win.sum()


def peak(fr, amp, lo, hi):
    sel = np.where((fr > lo) & (fr < hi))[0]
    i = sel[np.argmax(amp[sel])]
    y0, y1, y2 = np.log(amp[i - 1:i + 2])
    d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
    return fr[i] + d * (fr[1] - fr[0]), float(np.exp(y1 - 0.25 * (y0 - y2) * d))


def simulate(seed=SEED):
    rng = np.random.default_rng(seed)
    F = LOADS * G
    x = np.cumsum(np.outer(F, 1 / K_TRUE), axis=1) * 1000
    xr = np.round((x + rng.normal(0, 0.15, x.shape)) * 10) / 10          # the floor shifts read, mm
    d = np.diff(np.hstack([np.zeros((len(F), 1)), xr]), axis=1) / 1000   # the storey shifts, m
    k, uk = [], []
    for i in range(3):
        s = np.sum(F * d[:, i]) / np.sum(F * F)
        r = d[:, i] - s * F
        us = np.sqrt(np.sum(r ** 2) / (len(F) - 1) / np.sum(F * F))
        k.append(1 / s)
        uk.append(us / s ** 2)
    k, uk = np.array(k), np.array(uk)
    mw = np.round(M_TRUE * 1000) / 1000                                   # the floors weighed to 1 g
    fm, am = modes(k, mw)
    draws = np.array([modes(k + rng.normal(0, 1, 3) * uk, mw + rng.normal(0, 0.0006, 3))[0] for _ in range(2000)])
    ufm = draws.std(axis=0)
    mt = M_TRUE + DM
    ft, at = modes(K_TRUE, mt)
    w = 2 * np.pi * ft
    t = np.arange(int(FPS * T_REC)) / FPS
    taps = []
    for floor in range(3):
        xs = np.zeros((3, len(t)))
        for j in range(3):
            a = at[:, j]
            q0 = a[floor] * mt[floor] * 0.25
            wd = w[j] * np.sqrt(1 - ZETA[j] ** 2)
            xs += np.outer(a, q0 / wd * np.exp(-ZETA[j] * w[j] * t) * np.sin(wd * t))
        xs = np.round((xs * 1000 + rng.normal(0, 0.05, xs.shape)) * 10) / 10   # mm
        specs = [spectrum(xi) for xi in xs]
        pk, hts = [], []
        for lo, hi in BANDS:
            got = [peak(fr, amp, lo, hi) for fr, amp in specs]
            best = int(np.argmax([h for _, h in got]))
            pk.append(got[best][0])
            hts.append([h for _, h in got])
        taps.append(dict(x=xs, specs=specs, peaks=np.array(pk), heights=np.array(hts)))
    fpk = np.array([tp["peaks"] for tp in taps])
    return dict(F=F, xr=xr, d=d, k=k, uk=uk, mw=mw, fm=fm, am=am, ufm=ufm, ft=ft, at=at, t=t, taps=taps,
                fpk=fpk, fmean=fpk.mean(axis=0), fsd=fpk.std(axis=0, ddof=1),
                fcol=modes(k, mw + DM)[0], feq=modes(np.full(3, 800.0), np.full(3, 0.200))[0])


LAB = simulate()
