"""E2, Chapter 6, fig:fbk-tia-ring. The photodiode amplifier of Chapter 5, R_f = 1 Mohm with the MCP6002, and the
BPW34 with C_d = 70 pF [vishay2011bpw34], after the light current steps by 1.5 uA (_e2_06.tia_step, Euler with 2 ns).
(a) C_f = 0: the margin is 2.7 degrees, the output jumps to 2.89 V and rings at 47.7 kHz. (b) C_f = 2, 5 and 10 pF:
overshoots of 35 %, 2.9 % and none; 5 pF settles within 1 % in 23 us and 10 pF in 42 us.
"""

from _e2_06 import tia_step

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RUNS = {cf: tia_step(cf * 1e-12) for cf in (0, 2, 5, 10)}


def peak(pts):
    return max(v for _, v in pts)


def settle(pts, end: float = 1.5):
    return max(t for t, v in pts if abs(v - end) > 0.01 * end)


assert abs(peak(RUNS[0]) - 2.89) < 0.01 and abs(peak(RUNS[2]) / 1.5 - 1.35) < 0.005
assert abs(peak(RUNS[5]) / 1.5 - 1.029) < 0.002 and peak(RUNS[10]) <= 1.5 + 1e-6
assert abs(settle(RUNS[5]) - 23) < 0.5 and abs(settle(RUNS[10]) - 42) < 0.5
# the ringing of (a): the time between the first two peaks, one period at 47.7 kHz
_ups = [t for (t0, v0), (t, v), (t1, v1) in zip(RUNS[0], RUNS[0][1:], RUNS[0][2:]) if v > v0 and v >= v1 and v > 1.5]
assert abs(1e3 / (_ups[1] - _ups[0]) - 47.7) < 0.3

ALT = ("Two graphs of the output voltage against time. The first runs from 0 to 200 microseconds: with no capacitor "
       "across R f the output leaps from 0 to 2.89 volts, then swings about 1.5 volts with a period of about 21 "
       "microseconds, the swings shrinking slowly and still visible at the end. The second runs from 0 to 60 "
       "microseconds. A dashed curve for 2 picofarads overshoots to about 2.0 volts and rings a few times. A coloured "
       "curve for 5 picofarads rises fast, overshoots a little and settles at 1.5 volts. An ink curve for 10 "
       "picofarads rises more slowly to 1.5 volts with no overshoot.")


@figure("e2-06-tia-ring", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def tia_ring(a, b):
    f = ph.Frame(a, (0, 200), (0, 3.4), box=(0, 0, 2.1, 1.5))
    f.axes("t", r"v_\mathrm{out}", "µs", "V", xticks=[0, 50, 100, 150, 200],
           xticklabels=["0", "50", "100", "150", "200"], yticks=[0, 1, 1.5, 2, 3],
           yticklabels=["0", "1", "1.5", "2", "3"], grid=True)
    a.path([f(t, v) for t, v in RUNS[0] if t <= 200], color="accent", width=style.CURVE)
    # above right of the first peak, clear of the second one at 2.7 V
    a.label(f(10.5, 2.89), r"2.89\ \mathrm{V}", pos="above right", size="footnotesize", gap=2)
    a.label(f(150, 3.0), r"C_\mathrm{f} = 0", pos="center", size="footnotesize")
    a.caption = "no capacitor"
    g = ph.Frame(b, (0, 60), (0, 2.2), box=(0, 0, 2.1, 1.5))
    g.axes("t", r"v_\mathrm{out}", "µs", "V", xticks=[0, 20, 40, 60], xticklabels=["0", "20", "40", "60"],
           yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"], grid=True)
    for cf, color, dash in ((2, "ink", "dashed"), (10, "ink", "solid"), (5, "accent", "solid")):
        b.path([g(t, v) for t, v in RUNS[cf] if t <= 60], color=color, dash=dash,
               width=style.CTRL if dash == "dashed" else style.CURVE)
    b.label(g(13, 2.0), r"2\ \mathrm{pF}", pos="right", size="footnotesize", gap=3)
    b.label(g(25, 1.5), r"5\ \mathrm{pF}", pos="above", size="footnotesize", color="accent", gap=4)
    b.label(g(20, 1.25), r"10\ \mathrm{pF}", pos="below right", size="footnotesize", gap=2)
    b.caption = "with a capacitor"
