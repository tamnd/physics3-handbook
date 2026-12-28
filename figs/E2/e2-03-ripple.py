"""E2, Chapter 3, fig:dio-ripple. A bridge rectifier from 9.0 V rms with 1000 uF and a steady load of 100 mA.

Computed step by step (_e2_03.smoothed, 1 us steps, the fixed drop V_F = 1.0 V, a source with no resistance of its
own). (a) The voltage of the capacitor, thick, over the bumps |v| - 2 V_F, thin: it charges to 10.73 V at each peak
and falls by 0.877 V before the next (the formula I/(f_r C) gives 1.0 V). (b) The current through the diodes: a pulse
of 1.19 ms before each peak, up to 1.56 A, and nothing between pulses.
"""

from _e2_03 import I_PEAK, RIPPLE, T_ON, smoothed

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(RIPPLE - 0.877) < 0.005 and abs(T_ON - 1.19e-3) < 0.02e-3 and abs(I_PEAK - 1.56) < 0.03
TS, BUMPS, VC, ID = smoothed(t_end=0.07, dt=2e-6)
# draw 30 ms after the first 40 ms, when the start no longer shows, from 5 ms before a peak
K0 = round(0.035 / 2e-6)
ALL = range(K0, K0 + round(0.030 / 2e-6) + 1)
VMIN, VMAX = min(VC[k] for k in ALL), max(VC[k] for k in ALL)
assert abs(VMAX - VMIN - RIPPLE) < 0.01
# every 50 us is enough to draw and keeps the paths short, but each pulse keeps its top and its end
EDGES = {k for k in ALL[1:-1] if ID[k - 1] < ID[k] >= ID[k + 1] or (ID[k] > 0) != (ID[k - 1] > 0)}
KEEP = sorted(set(ALL[::25]) | EDGES | {k - 1 for k in EDGES})
assert len(KEEP) < 700 and abs(max(ID[k] for k in KEEP) - I_PEAK) < 0.01
T_MS = [1e3 * (TS[k] - TS[K0]) for k in KEEP]

ALT = ("Two graphs against time over 30 milliseconds. The first shows thin bumps of the rectified source, each "
       "peaking at 10.7 volts, and over them a thick line, the voltage of the capacitor. The thick line follows each "
       "bump up to its peak, then falls in a nearly straight line by 0.88 volts until the next bump catches it. The "
       "second shows the current through the diodes: zero most of the time, with a narrow pulse of about 1.2 "
       "milliseconds just before each peak of the bumps, rising to 1.6 amperes.")


@figure("e2-03-ripple", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def ripple(a, b):
    f = ph.Frame(a, (0, 30), (0, 12), box=(0, 0, 2.1, 1.5))
    f.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30], yticks=[0, 4, 8, 12], grid=False)
    f.curve((T_MS, [BUMPS[k] for k in KEEP]), color="ink", width=style.CTRL)
    f.curve((T_MS, [VC[k] for k in KEEP]))
    a.path([f(0, VMIN), f(30, VMIN)], color="muted", width=style.CONSTR, dash="dotted")
    a.path([f(31, VMIN), f(31, VMAX)], color="accent", width=style.CTRL, arrow="<->")
    a.label(f(31, (VMIN + VMAX) / 2), r"0.88\ \mathrm{V}", pos="right", size="footnotesize", color="accent")
    a.caption = "the capacitor"
    g = ph.Frame(b, (0, 30), (0, 2.0), box=(0, 0, 2.1, 1.5))
    g.axes("t", r"i_\mathrm{D}", "ms", "A", xticks=[0, 10, 20, 30], yticks=[0, 0.5, 1.0, 1.5, 2.0], grid=False)
    g.curve((T_MS, [ID[k] for k in KEEP]))
    b.caption = "the diodes"
