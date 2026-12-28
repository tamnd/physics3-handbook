"""R1, Chapter 6, fig:twn-proper-area and ex:twn-probe. The rate of the clock of a probe that speeds up.

The speed of the probe rises at a steady rate in the frame of the Earth, from 0 to 0.8c in T = 5 years (T_PROBE of
_r1_06), so the rate of its clock is d tau/dt = sqrt(1 - (0.8 t/T)^2), from 1 down to 0.6. The shaded area under the
curve is the proper time, 4.40 years (TAU_PROBE). The four dashed steps are the rates in the middle of each quarter,
0.995, 0.954, 0.866 and 0.714, whose area is 4.41 years.
"""

from _r1_06 import STEPS, T_PROBE, TAU_PROBE, probe_rate

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N = 80
assert [f"{r:.3f}" for r in STEPS] == ["0.995", "0.954", "0.866", "0.714"]
assert f"{TAU_PROBE:.2f}" == "4.40"

ALT = ("A graph of the rate of the clock of the probe, from 0 to 1.2, against the time of the Earth in years, from 0 "
       "to 5. The curve starts at 1 and bends down to 0.6 at 5 years. The area under it is shaded and labelled "
       "tau = 4.40. Four dashed steps, each a quarter of the time wide, sit at the heights 0.995, 0.954, 0.866 and "
       "0.714, close to the curve.")


@figure("r1-06-proper-area", size=(WIDE, 2.4), alt=ALT)
def proper_area(c):
    f = ph.Frame(c, (0, 5), (0, 1.2), box=(0, 0, 3.2, 1.9))
    ts = [T_PROBE * i / N for i in range(N + 1)]
    c.region([f(0, 0)] + [f(t, probe_rate(t)) for t in ts] + [f(T_PROBE, 0)], color="accent")
    f.axes("t", r"d\tau/dt", "years", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
    pts = []
    for i, r in enumerate(STEPS):
        t0, t1 = T_PROBE * i / 4, T_PROBE * (i + 1) / 4
        pts += [f(t0, r), f(t1, r)]
    c.path(pts, color="ink", width=style.CTRL, dash="dashed")
    f.curve(probe_rate, 0, T_PROBE, color="accent", n=N)
    c.label(f(2.5, 0.5), r"\tau = 4.40", pos="center")
