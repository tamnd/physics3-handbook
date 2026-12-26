"""R1, Chapter 3, fig:tdl-ring-decay. The fraction of muons left in the ring of CERN against time, on a log scale,
from the decay law (eq:tdl-decay-moving).

Solid: the mean life 64.4 us measured in the ring [bailey1977]. Dashed: the mean life 2.197 us at rest, which reaches
1e-4 after 20 us (_r1_03). The vertical axis is log10 of N/N0 from -4 to 0.
"""

import math

from _r1_03 import TAU_MU, TAU_RING

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T_END = 600.0                     # us
YMIN = -4.0
T_REST = -YMIN * math.log(10) * TAU_MU * 1e6     # us, where the dashed line leaves the graph
T_SOLID = min(T_END, -YMIN * math.log(10) * TAU_RING * 1e6)   # us, where the solid line leaves it, 593 us
assert round(T_REST) == 20 and round(T_SOLID) == 593


def lg(t: float, tau: float) -> float:
    return -t / (tau * 1e6) / math.log(10)


ALT = ("A graph on a log scale of the fraction of muons left in the ring, from 1 down to 10 to the minus 4, against "
       "the time from 0 to 600 microseconds. The solid line, for the measured mean life of 64.4 microseconds, falls "
       "straight and slowly and reaches about 10 to the minus 4 at 600 microseconds. The dashed line, for the mean "
       "life of 2.2 microseconds at rest, drops almost vertically and leaves the graph at about 20 microseconds.")


@figure("r1-03-ring-decay", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def ring_decay(c):
    f = ph.Frame(c, (0, T_END), (YMIN, 0.0), box=(0, 0, 3.0, 1.8))
    f.axes(r"t\;(\mu\mathrm{s})", r"N/N_0", xunit="", xticks=[0, 100, 200, 300, 400, 500, 600], yticks=[-4, -3, -2, -1, 0],
           yticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"])
    f.curve(lambda t: lg(t, TAU_RING), 0, T_SOLID, color="accent", n=2)
    f.curve(lambda t: lg(t, TAU_MU), 0, T_REST, color="ink", width=style.VECTOR, dash="dashed", n=2)
    c.label(f(300, lg(300, TAU_RING)), r"\gamma\tau_\mu = 64.4\ \mu\mathrm{s}", pos="above right", color="accent")
    c.label(f(T_REST, YMIN + 0.6), r"\tau_\mu = 2.2\ \mu\mathrm{s}", pos="right", gap=4)
