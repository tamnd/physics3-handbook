"""Q1, Chapter 12, fig:wpk-sigma-time. The width sigma(t) = sigma0 sqrt(1 + (t/tau)^2) of eq:wpk-spreading, on
logarithmic axes (log10 of t in s and of sigma in m), for an electron with sigma0 = 1e-10 m (tau = 2 m_e sigma0^2/
hbar = 1.73e-16 s) and for a grain of 1e-15 kg with sigma0 = 1e-6 m (tau = 1.90e7 s). The dots mark the times to
double, sqrt(3) tau = 3.0e-16 s and 3.3e7 s, eq:wpk-doubling. The electron curve leaves the top of the graph,
sigma = 1e-2 m, near t = 1.7e-8 s. The program checks tau, the times to double and that exit.
"""

import math

from _q1_01 import H, M_E

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic axes of the width of a packet in metres, from 10 to the minus 12 to 10 to the minus 2, "
       "against the time in seconds, from 10 to the minus 18 to 10 to the 10. Two curves. The electron curve is flat "
       "at 10 to the minus 10 until about 10 to the minus 16 seconds and then rises as a straight line of slope 1, "
       "leaving the top of the graph near 10 to the minus 8 seconds. The dust curve is flat at 10 to the minus 6 "
       "until about 10 to the 7 seconds and then rises in the same way. A dot on each curve marks the time to double.")

HBAR = H / (2 * math.pi)
CASES = (("electron", M_E, 1e-10, "accent"), ("dust grain", 1e-15, 1e-6, "ink"))


def tau(m, s0):
    return 2 * m * s0 * s0 / HBAR


def logsig(lt, m, s0):
    return math.log10(s0 * math.sqrt(1 + (10 ** lt / tau(m, s0)) ** 2))


assert round(tau(M_E, 1e-10) / 1e-16, 2) == 1.73 and round(tau(1e-15, 1e-6) / 1e7, 2) == 1.90
assert round(math.sqrt(3) * tau(M_E, 1e-10) / 1e-16, 1) == 3.0 and round(math.sqrt(3) * tau(1e-15, 1e-6) / 1e7) == 3
assert abs(math.log10(1e-2 / 1e-10 * tau(M_E, 1e-10)) - math.log10(1.73e-8)) < 0.01
assert logsig(10, 1e-15, 1e-6) < -2


@figure("q1-12-sigma-time", size=(FULL, 2.6), alt=ALT)
def sigma_time(c):
    g = ph.Frame(c, (-18, 10), (-12, -2), box=(0, 0, 4.4, 2.3))
    xt = (-18, -14, -10, -6, -2, 2, 6, 10)
    yt = (-12, -10, -8, -6, -4, -2)
    g.axes("t", r"\sigma", "s", "m", xticks=xt, yticks=yt, xticklabels=[f"10^{{{k}}}" for k in xt],
           yticklabels=[f"10^{{{k}}}" for k in yt], grid=False)
    for name, m, s0, col in CASES:
        t_end = min(10.0, math.log10(tau(m, s0) * math.sqrt((1e-2 / s0) ** 2 - 1)))
        g.curve(lambda lt, m=m, s0=s0: logsig(lt, m, s0), -18, t_end, color=col, width=style.CURVE, n=600)
        lt2 = math.log10(math.sqrt(3) * tau(m, s0))
        g.point(lt2, logsig(lt2, m, s0), color=col, r=2.4)
        c.text(g(-17.6, math.log10(s0)), name, pos="below right" if m < 1e-20 else "above right", size="footnotesize",
               gap=3)
