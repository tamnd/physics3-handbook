"""Q1, Chapter 1, fig:cri-misc-ratio. The Rayleigh-Jeans law at 2.725 K divided by the measured brightness of the
cosmic microwave background (FIRAS, data/Q1/cobe-firas) and by the law of Chapter 3, (e^x - 1)/x with
x = h nu / (k_B T), on log scales from 1 to 1000 GHz.

The program checks the numbers of the text: 1.93 at the lowest point of FIRAS, 1.037 at 4.08 GHz and 1.013 at
1.42 GHz.
"""

import math

from _q1_01 import H, K_B, MJY, T_CMB, firas, log_ticks, rj_nu

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def ratio(nu_ghz: float) -> float:
    x = H * nu_ghz * 1e9 / (K_B * T_CMB)
    return math.expm1(x) / x


PTS = [(nu, rj_nu(nu * 1e9, T_CMB) / (i * MJY)) for nu, i, _ in firas()]
assert f"{PTS[0][1]:.2f}" == "1.93" and f"{ratio(4.08):.3f}" == "1.037" and f"{ratio(1.42):.3f}" == "1.013"
assert max(abs(math.log10(r / ratio(nu))) for nu, r in PTS[:30]) < 0.02
assert 1e3 < PTS[-1][1] < 1e4 and PTS[-1][0] < 650

ALT = ("A plot of the ratio of the Rayleigh-Jeans law at 2.725 K to the spectrum of the cosmic microwave "
       "background, on a log scale from 1 to 10 000, against the frequency on a log scale from 1 to 1000 GHz. A "
       "curve rises from near 1 at 1 GHz, through 1.04 at 4.08 GHz and 1.93 at 68 GHz, and grows fast above 100 "
       "GHz. The FIRAS points lie on the curve from 68 to about 640 GHz. Two marks show 1.42 and 4.08 GHz.")


@figure("q1-01-misc-ratio", size=(WIDE, 2.4), alt=ALT)
def misc_ratio(c):
    g = ph.Frame(c, (0, 3), (0, 4), box=(0, 0, 6.2, 2.8))
    g.axes(r"\nu", r"\text{ratio}", "GHz", "", xticks=[], yticks=[])
    log_ticks(c, g, 0, 3, 0, labels={0: "1", 1: "10", 2: "100", 3: "1000"})
    log_ticks(c, g, 0, 4, 0, which="y", minor=False, labels={0: "1", 1: "10", 2: "100", 3: "1000", 4: "10^4"})
    g.curve(lambda u: math.log10(ratio(10 ** u)), 0, math.log10(700), color="series2", n=400)
    for nu, r in PTS:
        if r < 1e4:
            g.point(math.log10(nu), math.log10(r), color="series1", r=1.5)
    for nu, name in ((1.42, "1.42"), (4.08, "4.08")):
        u = math.log10(nu)
        c.segment(g(u, 0), g(u, 1.1), color="muted", width=style.CTRL, dash="dashed")
        c.label(g(u, 1.1), name, pos="above", size="footnotesize")
    c.text(g(math.log10(300), math.log10(12)), "FIRAS", pos="right", color="series1")
