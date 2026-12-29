"""E2, Chapter 6, fig:fbk-growth. The Wien bridge oscillator of fig:fbk-wien on 5.0 V with K = 3.2, started from an
output of 1 uV. The model: the series R and C carry i = (v_out - q - v)/R, with q on the series capacitor and v on the
parallel one, C dq/dt = i and C dv/dt = i - v/R; the op-amp gives v_out = K v about V_ref, stopped 25 mV from each
supply (_e2_05.clip). Runge-Kutta of order four with 1 us, for 20 ms. The sine grows as e^(sigma t) with sigma =
(K - 3)/(2RC) = 1000/s and reaches 1 V at 13.6 ms (the text rounds ln(10^6)/sigma to 14 ms).
"""

import math

from _e2_05 import V_REF, clip
from _e2_06 import C_OSC, R_OSC

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K, V0, DT, T_END = 3.2, 1e-6, 1e-6, 20e-3


def out(v: float) -> float:
    return clip(V_REF + K * v) - V_REF


def slope(s):
    q, v = s
    i = (out(v) - q - v) / R_OSC
    return (i / C_OSC, (i - v / R_OSC) / C_OSC)


def run():
    """The output (t in ms, v_out - V_ref in V)."""
    s, pts = (0.0, V0 / K), [(0.0, V0)]
    for k in range(1, int(round(T_END / DT)) + 1):
        k1 = slope(s)
        k2 = slope((s[0] + DT / 2 * k1[0], s[1] + DT / 2 * k1[1]))
        k3 = slope((s[0] + DT / 2 * k2[0], s[1] + DT / 2 * k2[1]))
        k4 = slope((s[0] + DT * k3[0], s[1] + DT * k3[1]))
        s = tuple(s[j] + DT / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) for j in (0, 1))
        pts.append((k * DT * 1e3, out(s[1])))
    return pts


OUT = run()
PEAKS = [(t, v) for (_, v0), (t, v), (_, v2) in zip(OUT, OUT[1:], OUT[2:]) if abs(v) > abs(v0) and abs(v) >= abs(v2)]
T1 = next(t for t, v in OUT if abs(v) >= 1.0)
_g = [(t, v) for t, v in PEAKS if v > 0][1:7]
assert abs((K - 3) / (2 * R_OSC * C_OSC) - 1000) < 1e-9
assert abs(math.log(_g[-1][1] / _g[0][1]) / (_g[-1][0] - _g[0][0]) - 1.0) < 0.005     # e each millisecond
assert abs(T1 - 13.6) < 0.05 and abs(math.log(1e6) / 1000 - 13.8e-3) < 0.05e-3

ALT = ("Two graphs against time. The first gives the size of the output on a logarithmic scale from 1 microvolt to "
       "10 volts over 20 milliseconds. It rises as a straight line, reaches 1 volt at 13.6 milliseconds and then "
       "stops at 2.5 volts. The second gives the output itself from 12 to 16 milliseconds: a sine that grows from "
       "about a tenth of a volt to 2.5 volts and then has flat tops and bottoms.")


@figure("e2-06-growth", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def growth(a, b):
    f = ph.Frame(a, (0, 20), (-6, 1), box=(0, 0, 2.1, 1.5))
    f.axes("t", r"|v_\mathrm{out} - V_\mathrm{ref}|", "ms", "V", xticks=[0, 5, 10, 15, 20],
           xticklabels=["0", "5", "10", "15", "20"], yticks=[-6, -4, -2, 0],
           yticklabels=[r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"], grid=True)
    a.path([f(t, math.log10(abs(v))) for t, v in PEAKS], color="accent", width=style.CURVE)
    f.point(T1, 0, r=1.5, color="accent")
    a.label(f(T1, 0), r"13.6\ \mathrm{ms}", pos="above left", size="footnotesize", gap=3)
    a.caption = "size"
    g = ph.Frame(b, (12, 16), (-2.8, 2.8), box=(0, 0, 2.1, 1.5))
    g.axes("t", r"v_\mathrm{out} - V_\mathrm{ref}", "ms", "V", xticks=[12, 13, 14, 15, 16],
           xticklabels=["12", "13", "14", "15", "16"], yticks=[-2.5, 0, 2.5], yticklabels=["-2.5", "0", "2.5"],
           grid=True)
    b.path([g(t, v) for t, v in OUT if 12 <= t <= 16][::2], color="accent", width=style.CURVE)
    b.caption = "output"
