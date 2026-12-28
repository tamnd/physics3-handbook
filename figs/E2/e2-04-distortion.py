"""E2, Chapter 4, fig:trn-distortion. The distortion of the common-emitter stage of fig:trn-amp.

(a) With the emitter bypassed, the collector current follows the exponential law, i_C/I_C = exp(x cos wt) with
x = V/V_T. For V = 10 mV, x = 0.389: the current rises by 47.6 % and falls by 32.2 %, against the dashed sine
1 + x cos wt of the same amplitude.

(b) The second harmonic of the collector current over the first, from a discrete Fourier transform of one cycle, against
the amplitude of the output across R_C || r_o = 4.55 kohm. Bypassed: I_C = 0.877 mA, the junction alone. Degenerated:
100 ohm left in the emitter at I_C = 0.947 mA (the bias of lab:trn-amp), so that the base voltage V cos wt is shared by
the junction and the resistor, V_T ln(1 + i/I_C) + R i = V cos wt. At 1 V out: 6.2 % against 1.26 %.
"""

import math

from _e2_04 import V_T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_OUT, IC_B, IC_D, R_DEG = 4.55e3, 0.877e-3, 0.947e-3, 100.0
N = 256


def wave(v: float, ic: float, r: float) -> list[float]:
    """One cycle of the signal current (A) for the base amplitude v (V), solved by bisection at N samples."""
    out = []
    for n in range(N):
        u = v * math.cos(2 * math.pi * n / N)
        if r == 0.0:
            out.append(ic * math.expm1(u / V_T))
            continue
        lo, hi = -ic * (1 - 1e-12), ic * 50
        for _ in range(70):
            m = (lo + hi) / 2
            if V_T * math.log1p(m / ic) + r * m > u:
                hi = m
            else:
                lo = m
        out.append(lo)
    return out


def harmonic(w: list[float], k: int) -> float:
    re = sum(w[n] * math.cos(2 * math.pi * k * n / N) for n in range(N))
    im = sum(w[n] * math.sin(2 * math.pi * k * n / N) for n in range(N))
    return 2 * math.hypot(re, im) / N


def point(v: float, ic: float, r: float) -> tuple[float, float]:
    """The output amplitude (V) and the second-harmonic distortion (%) for the base amplitude v."""
    w = wave(v, ic, r)
    h1 = harmonic(w, 1)
    return h1 * R_OUT, 100 * harmonic(w, 2) / h1


def at_output(vout: float, ic: float, r: float) -> float:
    """The distortion (%) at the output amplitude vout (V)."""
    lo, hi = 1e-6, 0.2
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if point(m, ic, r)[0] > vout else (m, hi)
    return point(lo, ic, r)[1]


X = 10e-3 / V_T
assert abs(math.exp(X) - 1.476) < 0.001 and abs(1 - math.exp(-X) - 0.322) < 0.001
HD_B1, HD_D1 = at_output(1.0, IC_B, 0.0), at_output(1.0, IC_D, R_DEG)
assert abs(HD_B1 - 6.2) < 0.05 and abs(HD_D1 - 1.26) < 0.01, (HD_B1, HD_D1)

ALT = ("Two graphs. The first shows the collector current divided by its steady value over two cycles of 1 "
       "millisecond each, for a sine of 10 millivolts at the base. The solid curve rises to 1.48 and falls only to "
       "0.68, so its tops are sharp and its bottoms flat; a dashed sine of the same size runs between 0.61 and 1.39 "
       "for comparison. The second graph shows the second-harmonic distortion in percent against the amplitude of the "
       "output, from 0 to 2 volts. Both lines are nearly straight through zero. With the emitter bypassed the line "
       "reaches 6.2 percent at 1 volt; with 100 ohms of degeneration it reaches only 1.3 percent at 1 volt, about "
       "five times less.")


@figure("e2-04-distortion", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def distortion(a, b):
    f = ph.Frame(a, (0, 2), (0.35, 1.6), box=(0, 0, 2.1, 1.5))
    f.axes("t", r"i_\mathrm{C}/I_\mathrm{C}", "ms", "", xticks=[0, 1, 2], yticks=[0.6, 1.0, 1.4],
           yticklabels=["0.6", "1.0", "1.4"], xat=0.35)
    a.path([f(0, 1.0), f(2, 1.0)], color="light", width=style.GRID)
    f.curve(lambda t: 1 + X * math.cos(2 * math.pi * t), 0, 2, n=400, color="ink", dash="dashed", width=style.VECTOR)
    f.curve(lambda t: math.exp(X * math.cos(2 * math.pi * t)), 0, 2, n=400)
    a.label(f(1.0, math.exp(X)), r"+48\ \%", pos="right", size="footnotesize", gap=4, halo=True)
    a.label(f(1.5, 1 - X), r"-32\ \%", pos="below", size="footnotesize", gap=2, halo=True)
    a.caption = "the current, 10 mV at the base"
    g = ph.Frame(b, (0, 2), (0, 14), box=(0, 0, 2.1, 1.5))
    g.axes("V_\\mathrm{out}", r"\mathrm{HD}_2", "V", r"\%", xticks=[0, 0.5, 1, 1.5, 2],
           xticklabels=["0", "0.5", "1", "1.5", "2"], yticks=[0, 5, 10], grid=True)
    for ic, r, top, color, width in ((IC_B, 0.0, 14e-3, "accent", None), (IC_D, R_DEG, 60e-3, "ink", style.VECTOR)):
        pts = [point(v, ic, r) for v in [top * k / 48 for k in range(1, 49)]]
        pts = [(0.0, 0.0)] + [p for p in pts if p[0] <= 2.0]
        if width is None:
            g.curve(([p[0] for p in pts], [p[1] for p in pts]), color=color)
        else:
            g.curve(([p[0] for p in pts], [p[1] for p in pts]), color=color, width=width)
    g.point(1.0, HD_B1, r=1.6)
    g.point(1.0, HD_D1, r=1.6, color="ink")
    b.label(g(1.25, at_output(1.25, IC_B, 0.0)), r"\text{bypassed, } |A| = 155", pos="below right",
            size="footnotesize", gap=4, halo=True)
    b.label(g(1.75, at_output(1.75, IC_D, R_DEG)), r"100\ \Omega\text{, } |A| = 37", pos="above left", size="footnotesize",
            gap=3, halo=True)
    b.caption = "second-harmonic distortion"
