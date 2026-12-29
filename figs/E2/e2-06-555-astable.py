"""E2, Chapter 6, fig:fbk-555-astable. The oscillator of ex:fbk-555, R_A = 1.0 kohm, R_B = 6.8 kohm, C = 100 nF, on
9.0 V (_e2_06.vc_555, eq:fbk-555 with ln 2). (a) The voltage on C between 3.0 V and 6.0 V: t_H = 0.541 ms, t_L =
0.471 ms. (b) The output, high during t_H and low during t_L, drawn between 0.1 V and 7.3 V, a volt or two below the
supply as the text says; 986 Hz by the 1.44 of the data sheet, high for 53 % of each period.
"""

from _e2_06 import C_EX, RA_EX, RB_EX, VCC_EX, astable, vc_555

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_H, T_L = astable(RA_EX, RB_EX, C_EX)
assert abs(T_H - 0.541e-3) < 0.5e-6 and abs(T_L - 0.471e-3) < 0.5e-6
V_OH, V_OL = VCC_EX - 1.7, 0.1
T_END = 2.6e-3
N = 1300
PTS = [(T_END * i / N, *vc_555(T_END * i / N, RA_EX, RB_EX, C_EX)) for i in range(N + 1)]

ALT = ("Two graphs against time from 0 to 2.6 milliseconds, both with a voltage axis from 0 to 9 volts. In the first, "
       "the voltage on the capacitor rises along a curve that bends over from 3 to 6 volts in 0.541 milliseconds, then "
       "falls along a curve from 6 back to 3 volts in 0.471 milliseconds, and repeats; dashed lines mark 3 and 6 "
       "volts. In the second, the output is a square wave, high at about 7.3 volts for 0.541 milliseconds and low near "
       "0 for 0.471 milliseconds.")


def times(c, f, y):
    th, tl = T_H * 1e3, T_L * 1e3
    ph.dimension(c, f(0, y), f(th, y), r"t_\mathrm{H}")
    ph.dimension(c, f(th, y), f(th + tl, y), r"t_\mathrm{L}")


@figure("e2-06-555-astable", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def astable_fig(a, b):
    f = ph.Frame(a, (0, 2.6), (0, 9), box=(0, 0, 2.1, 1.5))
    f.axes("t", r"v_C", "ms", "V", xticks=[0, 0.5, 1, 1.5, 2, 2.5], xticklabels=["0", "", "1", "", "2", ""],
           yticks=[0, 3, 6, 9], grid=False)
    for v in (3, 6):
        a.path([f(0, v), f(2.6, v)], color="muted", dash="dashed", width=style.CTRL)
    a.path([f(t * 1e3, v) for t, v, _ in PTS], color="accent", width=style.CURVE)
    times(a, f, 7.6)
    a.caption = "the capacitor"
    g = ph.Frame(b, (0, 2.6), (0, 9), box=(0, 0, 2.1, 1.5))
    g.axes("t", r"v_\mathrm{out}", "ms", "V", xticks=[0, 0.5, 1, 1.5, 2, 2.5], xticklabels=["0", "", "1", "", "2", ""],
           yticks=[0, 3, 6, 9], grid=False)
    out, prev = [], None
    for t, _, hi in PTS:
        v = V_OH if hi else V_OL
        if prev is not None and v != prev:
            out.append(g(t * 1e3, prev))
        out.append(g(t * 1e3, v))
        prev = v
    b.path(out, color="ink", width=style.CURVE)
    times(b, g, 8.4)
    b.caption = "the output"
