"""S15, Chapter 6, fig:imp-pulse, the still of the moving figure imp-pulse (ex:imp-person). Two force-time graphs of
the net force on the person of 70 kg, forward positive, so both forces are negative. Each is the shape
pulse() of _s15_06b.py, F = -2 F_avg sin^2(pi t / Delta t), with the area F_avg Delta t = -1110.08 N s:
in 0.010 s (no belt, F_avg = -111.0 kN, the deep pulse, accent) and in 0.10 s (the belt, F_avg = -11.1 kN, the
shallow pulse, ink). The dashed lines mark F_avg over each Delta t. Time in ms and force in kN.
"""

from _s15_06b import PDT1, PDT2, PF1, PF2, PP, pulse

from phb.figlib import figure, style
from phb.figlib import physics as ph

N = 200
assert round(PF1) == -11101 and round(PF2) == -111008 and round(PP) == 1110


def shape(fav, dt):
    """The points (t in ms, F in kN) of one pulse with the mean force fav (N, negative) over dt (s)."""
    ts = [dt * k / N for k in range(N + 1)]
    return [1000 * t for t in ts], [-pulse(-fav, dt, t) / 1000 for t in ts]


ALT = ("A graph of the net force F in kilonewtons, from minus 240 to 20, against the time t in milliseconds, from 0 "
       "to 120. A narrow, deep pulse, shaded, falls from zero to about minus 222 and comes back to zero by 10 "
       "milliseconds, marked no belt. A dashed line across it at about minus 111 is marked mean. A long, shallow "
       "pulse, shaded grey, falls to about minus 22 at 50 milliseconds and comes back to zero at 100 "
       "milliseconds, marked belt, with a dashed line across it at about minus 11.")


@figure("s15-06-pulse", size=(4.4, 2.0), alt=ALT)
def pulse_fig(c):
    f = ph.Frame(c, (0, 120), (-240, 20), box=(0.0, 0.0, 3.6, 1.5))
    f.axes("t", r"F_\text{net}", "ms", "kN", xticks=range(0, 121, 20), yticks=[-200, -100, 0], grid=False,
           over=(0.3, 0.1))
    c.path([f(0, 0), f(120, 0)], color="muted", width=style.CONSTR)
    tl, fl = shape(PF1, PDT1)
    c.region([tuple(x) for x in f.pts(tl, fl)], color="muted")
    c.path([tuple(x) for x in f.pts(tl, fl)], color="ink", width=style.CURVE)
    c.path([f(0, PF1 / 1000), f(1000 * PDT1, PF1 / 1000)], color="ink", width=style.CTRL, dash="dashed")
    ts, fs = shape(PF2, PDT2)
    c.region([tuple(x) for x in f.pts(ts, fs)], color="accent")
    c.path([tuple(x) for x in f.pts(ts, fs)], color="accent", width=style.CURVE)
    c.path([f(0, PF2 / 1000), f(1000 * PDT2, PF2 / 1000)], color="ink", width=style.CTRL, dash="dashed")
    c.text(f(8, -200), "no belt", pos="right")
    c.text(f(13, PF2 / 1000), "mean", pos="right")
    c.text(f(62, -28), "belt", pos="below right")
