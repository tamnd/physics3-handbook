"""B1, Chapter 6, fig:cok-lab-fit, Section 6 (the lab). Simulated readings of the egg lab, not measurements.
Nine eggs from 4 °C in water at 100 °C for 4, 5 and 6 minutes; the runny core is the part below 63 °C. The model is
the sphere of _b1_06 (eq:cok-sphere-series) with the radius of a sphere of water of the same mass. The simulated widths
2a are the model widths with D = 1.5e-7 m^2/s plus a gaussian error of 1 mm (seed 6), rounded to the millimetre; they
are typed here as printed in the text. (a) a/R against D t / R^2 with D = 1.5e-7 m^2/s: the model curve and the nine
eggs. (b) D from each egg, from the printed table of a/R by linear interpolation (the text); the mean 1.53e-7 m^2/s,
the band of one standard error 0.05e-7 each side and the model value 1.5e-7 m^2/s (dashed)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import D_EGG, sphere

TH = (100 - 63) / (100 - 4)
EGGS = [(49, 4, 33), (52, 5, 29), (50, 6, 26), (59, 4, 36), (61, 5, 35), (60, 6, 31), (71, 4, 37), (69, 5, 36),
        (70, 6, 33)]                                            # mass g, time min, simulated 2a mm
MODEL_2A = [32.2, 30.5, 26.6, 35.5, 33.7, 30.6, 39.0, 36.1, 33.9]   # the model widths of the text


def a_over_r(fo):
    """The ratio a/R where theta = TH at D t / R^2 = fo, by bisection in the series."""
    s = math.pi ** 2 * fo
    if sphere(0.0, s) < TH:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if sphere(mid, s) > TH:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


TABLE = [(0.04, 0.8076), (0.05, 0.7747), (0.06, 0.7417), (0.07, 0.7080), (0.08, 0.6730), (0.09, 0.6361),
         (0.10, 0.5966), (0.11, 0.5534), (0.12, 0.5055)]
assert all(abs(a_over_r(f) - x) < 6e-5 for f, x in TABLE)


def radius_mm(m):
    return round(1000 * (3 * m / 1000 / (4 * math.pi * 1000)) ** (1 / 3), 1)


def radius_exact(m):
    return (3 * m / 1000 / (4 * math.pi * 1000)) ** (1 / 3)


def fo_model(m, t):
    return D_EGG * 60 * t / radius_exact(m) ** 2


assert all(abs(2000 * radius_exact(m) * a_over_r(fo_model(m, t)) - w) < 0.05 for (m, t, _), w in zip(EGGS, MODEL_2A))


def interp(x):
    for (f1, x1), (f2, x2) in zip(TABLE, TABLE[1:]):
        if x2 <= x <= x1:
            return f1 + (x1 - x) / (x1 - x2) * (f2 - f1)
    raise ValueError(x)


DS = []
for m, t, w in EGGS:
    x = round(w / 2 / radius_mm(m), 3)
    DS.append(round(round(interp(x), 4) * (radius_mm(m) / 1000) ** 2 / (60 * t) * 1e7, 2))
assert DS == [1.38, 1.66, 1.55, 1.45, 1.34, 1.47, 1.83, 1.50, 1.59]
MEAN = sum(DS) / 9
SD = math.sqrt(sum((d - MEAN) ** 2 for d in DS) / 8)
SE = SD / 3
assert (round(MEAN, 2), round(SD, 2), round(SE, 2)) == (1.53, 0.15, 0.05)

ALT = ("Two graphs of simulated readings. (a) a over R, from 0.4 to 0.9, against D t over R squared, from 0.04 to "
       "0.12: a falling model curve from about 0.81 to 0.51, and nine dots that lie close to it, a few above and a "
       "few below. (b) D in units of 10 to the minus 7 square metres per second, from 1.2 to 2.0, against the number "
       "of the egg, 1 to 9: nine dots between 1.34 and 1.83, a solid line at the mean 1.53 inside a shaded band from "
       "1.48 to 1.58, and a dashed line at 1.5.")


@figure("b1-06-lab-fit", size=(5.3, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def lab_fit(a, b):
    ph.plot_frame(a, 0.04, 0.12, 0.4, 0.9, x=r"Dt/R^2", y=r"a/R", xticks=[0.04, 0.06, 0.08, 0.10, 0.12],
                  yticks=[0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
    a.curve([(0.04 + 0.08 * k / 80, a_over_r(0.04 + 0.08 * k / 80)) for k in range(81)], color="ink", width=0.8)
    for m, t, w in EGGS:
        a.point((fo_model(m, t), w / 2000 / radius_exact(m)), color="accent", r=1.9)
    a.text((0.1, a_over_r(0.1)), "model", pos="above right")
    a.caption = "the core against the model"
    ph.plot_frame(b, 0, 10, 1.2, 2.0, x=r"\text{egg}", y=r"D", yunit=r"10^{-7}\,\mathrm{m^2/s}",
                  xticks=list(range(1, 10)), yticks=[1.2, 1.4, 1.6, 1.8, 2.0])
    b.region([(0.4, MEAN - SE), (9.6, MEAN - SE), (9.6, MEAN + SE), (0.4, MEAN + SE)], color="accent", k=0.8)
    b.segment((0.4, MEAN), (9.6, MEAN), color="accent", width=0.8)
    b.segment((0.4, 1.5), (9.6, 1.5), color="ink", width=0.6, dash="dashed")
    for k, d in enumerate(DS):
        b.point((k + 1, d), color="accent", r=1.9)
    b.label((9.6, MEAN), r"\text{mean}", pos="right", size="footnotesize", color="accent")
    b.label((9.6, 1.5), r"\text{model}", pos="below right", size="footnotesize")
    b.caption = "$D$ from each egg"
