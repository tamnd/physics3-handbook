"""E1, Chapter 4, fig:pot-mis-spark. Why a high voltage by itself does not make a source dangerous.

A model in which a resistance R_b = 1 kOhm stands for a path through the body, and the source is joined to it at
t = 0. The dome is that of exr:pot-dome-spark: a sphere of radius 0.15 m at 300 kV, so C = R/k = 16.7 pF and
Q = CV = 5.0 uC, with U = QV/2 = 0.75 J. Through R_b it discharges with the time constant tau = R_b C = 17 ns, so
I(t) = (V/R_b) exp(-t/tau), from 300 A, and the energy given to R_b is U (1 - exp(-2t/tau)). The mains is a source
of 230 V (rms) that keeps its voltage; it drives the steady rms current 230 V / 1 kOhm = 0.23 A, and gives
P = V^2/R_b = 53 W, so 53 J in each second. The resistance of a spark gap and of the skin is left out.

(a) The current against the time, on logarithmic scales. The spark starts with a larger current, but it is over in
a few tenths of a microsecond. (b) The energy given to R_b up to the time t. The spark gives its 0.75 J in about
20 ns and then no more. The mains passes the same 0.75 J at 14 ms and gives 53 J by 1 s. It also passes the 5.0 uC
of the dome in 22 us.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 8.988e9                                      # N m^2/C^2, 1/(4 pi eps0)
R_DOME, V_DOME = 0.15, 3.0e5                     # m, V: the dome of exr:pot-dome-spark
R_B = 1.0e3                                      # Ohm, the model of the body
V_MAINS = 230.0                                  # V rms
C = R_DOME / K
Q, U = C * V_DOME, 0.5 * C * V_DOME ** 2
TAU = R_B * C
I0, I_MAINS = V_DOME / R_B, V_MAINS / R_B
P_MAINS = V_MAINS ** 2 / R_B

assert round(Q * 1e6, 1) == 5.0 and round(U, 2) == 0.75          # as in the answer to exr:pot-dome-spark
assert round(TAU * 1e9) == 17 and I0 == 300.0                     # 17 ns and 300 A
assert round(I_MAINS, 2) == 0.23 and round(P_MAINS) == 53         # 0.23 A and 53 W
assert round(U / P_MAINS * 1e3) == 14                             # the mains gives 0.75 J by 14 ms
assert round(Q / I_MAINS * 1e6) == 22                             # and passes 5.0 uC by 22 us


def i_dome(t):
    return I0 * math.exp(-t / TAU)


def w_dome(t):
    return U * (1 - math.exp(-2 * t / TAU))


ALT = ("Two panels that compare a spark from the dome of a Van de Graaff generator at 300 kilovolts with the "
       "mains at 230 volts, each joined at time zero to a resistance of 1 kilohm that stands for the body. Both "
       "use logarithmic scales, with the time from 1 nanosecond to 1 second. The first shows the current. The spark "
       "starts at 300 amperes but falls off a cliff after a few tens of nanoseconds and is gone before a "
       "microsecond. The mains current is a flat line at 0.23 amperes for the whole second. The second shows the "
       "energy given to the resistance so far. The spark curve rises to 0.75 joules within about 20 nanoseconds "
       "and stays flat. The mains curve is a rising straight line that passes 0.75 joules at about 14 "
       "milliseconds and reaches 53 joules at 1 second.")


@figure("e1-04-mis-spark", size=(0.95 * FULL, 2.5), panels=2, share=False, alt=ALT)
def mis_spark(a, b):
    lt = (-9, 0)
    tticks = [-9, -6, -3, 0]
    tlabels = [r"1\,\mathrm{ns}", r"1\,\mu\mathrm{s}", r"1\,\mathrm{ms}", r"1\,\mathrm{s}"]

    f = ph.Frame(a, lt, (-3, 3), box=(0, 0, 2.8, 2.1))
    f.axes("t", "I", "", "A", xticks=tticks, xticklabels=tlabels, yticks=[-3, -2, -1, 0, 1, 2, 3],
           yticklabels=[rf"10^{{{k}}}" for k in (-3, -2, -1, 0, 1, 2, 3)], grid=True, xat=-3)
    t_end = TAU * math.log(I0 / 1e-3)                            # where the spark current falls to 1 mA
    ts = np.linspace(-9, math.log10(t_end), 200)
    a.path(f.pts(ts, [math.log10(i_dome(10 ** t)) for t in ts]), color="accent", width=style.CURVE)
    a.path(f.pts([-9, 0], [math.log10(I_MAINS)] * 2), color="ink", width=style.CURVE, dash="dashed")
    a.text(f(-6.8, 2.2), "spark from the dome", pos="right", color="accent", size="footnotesize", halo=True)
    a.text(f(-3.0, math.log10(I_MAINS)), "mains", pos="above", size="footnotesize", halo=True)
    a.caption = "the current"

    g = ph.Frame(b, lt, (-6, 2), box=(0, 0, 2.8, 2.1))
    g.axes("t", "W", "", "J", xticks=tticks, xticklabels=tlabels, yticks=[-6, -4, -2, 0, 2],
           yticklabels=[rf"10^{{{k}}}" for k in (-6, -4, -2, 0, 2)], grid=True, xat=-6)
    ts = np.linspace(-9, 0, 300)
    b.path(g.pts(ts, [math.log10(w_dome(10 ** t)) for t in ts]), color="accent", width=style.CURVE)
    t0 = math.log10(1e-6 / P_MAINS)                               # where the mains energy is 1 uJ
    b.path(g.pts([t0, 0], [-6, math.log10(P_MAINS)]), color="ink", width=style.CURVE, dash="dashed")
    tc = math.log10(U / P_MAINS)
    g.point(tc, math.log10(U), color="ink")
    b.label(g(tc, math.log10(U)), r"14\,\mathrm{ms}", pos="below right", size="footnotesize", halo=True)
    b.label(g(-8.8, math.log10(U)), r"0.75\,\mathrm{J}", pos="above right", size="footnotesize", color="accent",
            halo=True)
    b.label(g(0, math.log10(P_MAINS)), r"53\,\mathrm{J}", pos="below right", size="footnotesize", halo=True)
    b.caption = "the energy given to the body"
