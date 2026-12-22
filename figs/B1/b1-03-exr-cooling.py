"""B1, Chapter 3, fig:bnc-exr-cooling, exr:bnc-squash-cooling. The rise in temperature of a model squash ball in a
rally, Delta T = Delta T_s (1 - exp(-t/t_0)), against the time t from 0 to 900 s. The mean power of the losses is
P = (1/2)(1 - e^2) m v^2 times 30 hits a minute, with m = 24 g, v = 30 m/s and e = 0.45: P = 4.3065 W. The ball
gives heat to the air at the rate beta (T - T_air) with beta = 0.20 W/K, so the steady rise is
Delta T_s = P / beta = 21.53 K, the dashed line, and the time constant is t_0 = m c / beta = 225.6 s with
c = 1880 J/(kg K). The dotted lines mark the rise of 15 K, at t = -t_0 ln(1 - 15 K / Delta T_s) = 269.1 s."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

M, V, E, RATE, C, BETA = 0.024, 30.0, 0.45, 30 / 60, 1880.0, 0.20
P = 0.5 * (1 - E * E) * M * V * V * RATE
DTS = P / BETA
T0 = M * C / BETA
T15 = -T0 * math.log(1 - 15 / DTS)


def rise(t):
    return DTS * (1 - math.exp(-t / T0))


assert round(P, 4) == 4.3065 and round(DTS, 2) == 21.53 and round(T0, 1) == 225.6 and round(T15, 1) == 269.1
assert abs(rise(T15) - 15) < 1e-12 and rise(900) < DTS

ALT = ("A graph of the rise in temperature Delta T in kelvins, from 0 to 25, against the time t in seconds, from 0 to "
       "900. A curve starts at zero, rises fast at first and then more slowly, and comes close to a dashed horizontal "
       "line near 21.5 at the right. A dot on the curve at 15 kelvins has dotted lines across to the Delta T axis and "
       "down to the time axis; the line down is labelled 269 s.")


@figure("b1-03-exr-cooling", size=(3.8, 2.3), aspect="auto", alt=ALT)
def cooling(c):
    ph.plot_frame(c, 0, 900, 0, 25, x="t", xunit="s", y=r"\Delta T", yunit="K", xticks=[0, 300, 600, 900],
                  yticks=[0, 5, 10, 15, 20, 25])
    c.segment((0, DTS), (900, DTS), color="ink", width=0.6, dash="dashed")
    c.curve([(9 * k, rise(9 * k)) for k in range(101)], color="accent")
    c.segment((0, 15), (T15, 15), color="ink", width=0.6, dash="dotted")
    c.segment((T15, 15), (T15, 0), color="ink", width=0.6, dash="dotted")
    c.point((T15, 15), color="accent", r=2.0)
    c.label((T15, 4), r"269\ \mathrm{s}", pos="right")
