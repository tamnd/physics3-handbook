"""R1, Chapter 11, fig:emr-lab-runs, lab:emr-coil and ex:emr-coil-emf. Simulated readings, not a measurement, drawn
from a fixed seed.

The magnet is a cylinder 10 mm across and 10 mm long with mu0 M = 1.28 T, so its moment is 0.80 A m^2, the magnet of
E1 Chapter 10. It is modelled as a stack of 20 thin current rings (a uniformly magnetized cylinder is a sheet of
bound current on its side). The coil has 300 turns of wire 0.15 mm thick in a band 5 mm wide on a tube of outer radius
8.1 mm: ten layers, from 8.18 mm to 9.67 mm, each sampled at five places across the band. The flux through a turn
from a coaxial ring is the mutual inductance of two rings, with the elliptic integrals K and E by the
arithmetic-geometric mean. A table of the flux linkage N Phi(z) every 0.5 mm out to 80 mm, with the 1/z^3 tail
beyond, gives the emf -dN Phi/dt for a magnet at the distance z before the middle of the coil.

Each run is one pass at the speed v0 (0.2 to 0.9 m/s), with the speed changing by up to 15 percent through the coil.
The board reads A0 every 1 ms; each reading is the bias (511 or 512) plus the voltage of the coil in steps of
5.00 V/1023, rounded, with a random error of 0.7 step. With the coil wound as in step 2 of the lab, A0 = bias minus
the emf in the sense of the winding, so the reading first dips. The analysis is that of the lab: the rest level from
the first 200 readings, Vp as half the difference of the highest and lowest voltage, dt_pp the time between them, and
the area of each lobe from the crossing of zero out to 300 ms. Ten runs with the magnet moving (A) and ten with the
coil moving (B), seed 1105.
(a) The run of each kind nearest to 0.5 m/s, against the time from the crossing of zero.
(b) Vp against 1/dt_pp for the twenty runs, and the line through the origin fitted to all of them.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MU0 = 4e-7 * math.pi
RM, LM = 0.005, 0.010
MAG = 1.28 / MU0                      # A/m
MOMENT = MAG * math.pi * RM * RM * LM
NT = 300
LAYERS = [0.0081 + 0.000165 * (k + 0.5) for k in range(10)]
BAND = 0.005
STEP = 5.00 / 1023
DZ = 0.0005
NZ = 160


def kek(k: float):
    a, b = 1.0, math.sqrt(1 - k * k)
    s, p = 0.5 * k * k, 1.0
    while abs(a - b) > 1e-15:
        d = (a - b) / 2
        a, b = (a + b) / 2, math.sqrt(a * b)
        p *= 2
        s += p * d * d / 2
    kk = math.pi / (2 * a)
    return kk, kk * (1 - s)


def mutual(r1: float, r2: float, d: float) -> float:
    k = math.sqrt(4 * r1 * r2 / ((r1 + r2) ** 2 + d * d))
    kk, ee = kek(k)
    return MU0 * math.sqrt(r1 * r2) * ((2 / k - k) * kk - 2 / k * ee)


def linkage(z: float) -> float:
    """N Phi in Wb for the centre of the magnet at z from the middle of the coil."""
    s = 0.0
    for a in LAYERS:
        for j in range(5):
            zc = -BAND / 2 + (j + 0.5) * BAND / 5
            for i in range(20):
                zm = z - LM / 2 + (i + 0.5) * LM / 20
                s += MAG * LM / 20 * mutual(RM, a, zc - zm)
    return s * NT / (len(LAYERS) * 5)


HALF = [linkage(DZ * i) for i in range(NZ + 1)]


def flux(z: float) -> float:
    x = abs(z) / DZ
    if x >= NZ:
        return HALF[NZ] * (NZ / x) ** 3
    i = int(x)
    f = x - i
    return HALF[i] * (1 - f) + HALF[i + 1] * f


def run(rng, v0: float):
    k = rng.uniform(-0.15, 0.15)
    n0 = rng.choice([511, 512])
    t0 = rng.uniform(0.9, 1.3)

    def z(t: float) -> float:
        return v0 * t + k * 0.035 * math.log(math.cosh(v0 * t / 0.035))

    out = []
    for i in range(3000):
        t, h = i * 1e-3 - t0, 1e-5
        wind = (flux(z(t + h)) - flux(z(t - h))) / (2 * h)     # the emf in the sense of the winding
        out.append(min(1023, max(0, n0 - round(wind / STEP + rng.gauss(0.0, 0.7)))))
    return out


def analyse(rd):
    n0 = sum(rd[:200]) / 200
    v = [(x - n0) * STEP for x in rd]
    lo = min(range(len(v)), key=lambda i: v[i])
    hi = max(range(len(v)), key=lambda i: v[i])
    zc = next(i for i in range(lo, hi) if v[i] <= 0 < v[i + 1])
    return dict(v=v, zc=zc, vp=(v[hi] - v[lo]) / 2, dt=(hi - lo) * 1e-3, dip=lo < hi,
                a1=-sum(v[zc - 300:zc + 1]) * 1e-3, a2=sum(v[zc + 1:zc + 301]) * 1e-3)


RNG = random.Random(1105)
RUNS = {}
for kind in ("A", "B"):
    RUNS[kind] = []
    for _ in range(10):
        v0 = RNG.uniform(0.2, 0.9)
        r = analyse(run(RNG, v0))
        r["v0"] = v0
        RUNS[kind].append(r)
ALLR = RUNS["A"] + RUNS["B"]
SLOPE = sum(r["vp"] / r["dt"] for r in ALLR) / sum(1 / r["dt"] ** 2 for r in ALLR)
AREA = {kd: sum((r["a1"] + r["a2"]) / 2 for r in RUNS[kd]) / 10 for kd in RUNS}
SD = {kd: math.sqrt(sum(((r["a1"] + r["a2"]) / 2 - AREA[kd]) ** 2 for r in RUNS[kd]) / 9) for kd in RUNS}
SHOW = {kd: min(RUNS[kd], key=lambda r: abs(r["v0"] - 0.5)) for kd in RUNS}

# the model: the moment of E1, the lobe area N Phi(0), the peak emf at 0.5 m/s
assert round(MOMENT, 2) == 0.80 and round(HALF[0] * 1e3, 1) == 15.5
PEAK = max(abs(flux(DZ * i + 1e-5) - flux(DZ * i - 1e-5)) / 2e-5 for i in range(1, 40))
assert round(0.5 * PEAK, 2) == 0.70
assert all(r["dip"] for r in ALLR)
# the numbers of the caption and of the text
assert round(SLOPE * 1e3, 1) == 16.2 and round(AREA["A"] * 1e3, 2) == 15.44 and round(AREA["B"] * 1e3, 2) == 15.45
assert all(round(SHOW[kd]["v0"], 2) == 0.51 and abs(SHOW[kd]["dt"] / 2 - 0.012) < 0.001 for kd in SHOW)
assert all(abs(min(SHOW[kd]["v"]) + 0.7) < 0.02 and abs(max(SHOW[kd]["v"]) - 0.7) < 0.02 for kd in SHOW)
if __name__ == "__main__":
    print("moment", MOMENT, "NPhi0 mV s", HALF[0] * 1e3, "peak emf at 0.5 m/s", 0.5 * PEAK)
    for kd in RUNS:
        for r in RUNS[kd]:
            print(kd, "v0 %.3f vp %.3f dt %.0f ms a1 %.2f a2 %.2f" % (r["v0"], r["vp"], r["dt"] * 1e3, r["a1"] * 1e3,
                                                                     r["a2"] * 1e3))
        print(kd, "area %.2f sd %.2f mV s" % (AREA[kd] * 1e3, SD[kd] * 1e3), "shown v0 %.3f vp %.3f dt %.0f" % (
            SHOW[kd]["v0"], SHOW[kd]["vp"], SHOW[kd]["dt"] * 1e3))
    print("slope mV s %.2f" % (SLOPE * 1e3), "1/dt range", min(1 / r["dt"] for r in ALLR), max(1 / r["dt"] for r in ALLR),
          "vp max", max(r["vp"] for r in ALLR))

ALT = ("Simulated readings, two graphs side by side. The first shows the voltage of the coil in volts, from minus 0.8 "
       "to 0.8, against the time in milliseconds from minus 40 to 40, for one run with the magnet moving, as filled "
       "dots, and one with the coil moving, as open dots, both near 0.5 metres per second. Both dip to about minus "
       "0.7 volts and rise to about 0.7 volts, with the peaks 11 to 12 milliseconds before and after zero, and the "
       "two sets of dots lie on one curve. The second shows the peak voltage in volts, from 0 to 1.4, against one "
       "over the time between the peaks, in units of one per second from 0 to 80. Ten filled and ten open dots lie "
       "on one straight line through the origin.")


@figure("r1-11-lab-runs", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def lab_runs(a, b):
    f = ph.Frame(a, (-40, 40), (-0.8, 0.8), box=(0, 0, 2.2, 1.8))
    f.axes("t", "V", "ms", "V", xticks=[-40, -20, 0, 20, 40], yticks=[-0.8, -0.4, 0, 0.4, 0.8],
           xticklabels=["\u221240", "\u221220", "0", "20", "40"],
           yticklabels=["\u22120.8", "\u22120.4", "0", "0.4", "0.8"], grid=False, xat=-0.8, yat=-40)
    a.path([f(-40, 0.0), f(40, 0.0)], color="ink", width=style.GRID, dash="dotted")
    for kd, hollow in (("A", False), ("B", True)):
        r = SHOW[kd]
        for i in range(r["zc"] - 40, r["zc"] + 41):
            f.point(i - r["zc"], r["v"][i], color="ink" if hollow else "accent", r=1.0, hollow=hollow)
    a.text(f(4, -0.48), "magnet moves", pos="right", gap=2, color="accent")
    a.text(f(4, -0.64), "coil moves", pos="right", gap=2)
    a.caption = "two runs near 0.5 m/s"
    g = ph.Frame(b, (0, 80), (0, 1.4), box=(0, 0, 2.2, 1.8))
    g.axes(r"1/\Delta t_\mathrm{pp}", r"V_\mathrm{p}", "1/s", "V", xticks=[0, 20, 40, 60, 80],
           yticks=[0, 0.4, 0.8, 1.2], grid=False)
    b.path([g(0, 0), g(80, 80 * SLOPE)], color="ink", width=style.CONSTR)
    for kd, hollow in (("A", False), ("B", True)):
        for r in RUNS[kd]:
            g.point(1 / r["dt"], r["vp"], color="ink" if hollow else "accent", r=1.6, hollow=hollow)
    b.label(g(50, 50 * SLOPE), r"%.1f\ \mathrm{mV\,s}" % (SLOPE * 1e3), pos="above left", gap=4)
    b.caption = "twenty runs"
