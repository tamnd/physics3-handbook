"""E2, Chapter 2, fig:sig-two-pictures. The RC low-pass of Example ex:sig-corner, 10 kohm and 10 nF, in time and in
frequency.

(a) The step response 1 - exp(-t/RC) with RC = 100 us, over 0.6 ms: it passes 10 percent at RC ln(10/9) = 10.5 us and
90 percent at RC ln 10 = 230 us, so t_r = RC ln 9 = 220 us. (b) The gain in dB from 10 Hz to 1 MHz, -3.01 dB at
f_c = 1.59 kHz. The product t_r f_c = ln 9 / (2 pi) = 0.350, Eq. eq:sig-rise-time.
"""

import math

from _e2_02 import C_LP, FC, R_LP, db, log_ticks, lp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RC = R_LP * C_LP * 1e3                       # ms, 0.1
T10, T90 = RC * math.log(10 / 9), RC * math.log(10)
TR = T90 - T10
LC = math.log10(FC)
assert abs(TR - 0.2197) < 1e-4 and abs(TR * 1e-3 * FC - 0.350) < 0.0005
NAMES = {1: r"10\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"}

ALT = ("Two graphs of the same filter. The first is the output voltage against time, in milliseconds from 0 to 0.6, "
       "after the input steps from 0 to 1 volt at time 0. The curve rises at once and bends over toward 1 volt. "
       "Dotted lines at 0.1 and 0.9 volt cross it at about 0.01 and 0.23 millisecond, and a bar between the two "
       "crossings is marked t r equals 220 microseconds. The second is the gain in decibels against the frequency on "
       "a logarithmic axis from 10 hertz to 1 megahertz: flat at 0 decibels at low frequency, 3 decibels down at the "
       "corner, marked f c equals 1.59 kilohertz, and falling by 20 decibels for each factor of ten above it.")


@figure("e2-02-two-pictures", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def two_pictures(a, b):
    f = ph.Frame(a, (0, 0.6), (0, 1.2), box=(0, 0, 2.1, 1.4))
    f.axes("t", r"V_\mathrm{out}", "ms", "V", xticks=[0, 0.2, 0.4, 0.6], xticklabels=["0", "0.2", "0.4", "0.6"],
           yticks=[0, 0.1, 0.5, 0.9, 1], yticklabels=["0", "0.1", "0.5", "0.9", "1"])
    for y in (0.1, 0.9):
        a.path([f(0, y), f(0.6, y)], color="light", width=style.GRID)
    a.path([f(0, 1), f(0.6, 1)], color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda t: 1 - math.exp(-t / RC), 0, 0.6, n=400)
    f.point(T10, 0.1, r=1.5)
    f.point(T90, 0.9, r=1.5)
    a.path([f(T10, 0.1), f(T10, 0.62)], color="accent", width=style.CONSTR)
    a.path([f(T90, 0.9), f(T90, 0.62)], color="accent", width=style.CONSTR)
    a.path([f(T10, 0.6), f(T90, 0.6)], color="accent", width=style.CTRL, arrow="<->")
    a.label(f((T10 + T90) / 2, 0.6), r"t_\mathrm{r} = 220\ \mu\mathrm{s}", pos="below", size="footnotesize",
            color="accent")
    a.caption = "the step response"
    g = ph.Frame(b, (1, 6), (-60, 5), box=(0, 0, 2.1, 1.4))
    g.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-60, -40, -20, 0],
           yticklabels=["-60", "-40", "-20", "0"], xat=-60)
    log_ticks(b, g, 1, 6, -60, NAMES)
    for lg in range(1, 7):
        b.path([g(lg, -60), g(lg, 5)], color="light", width=style.GRID)
    g.curve(lambda lg: db(lp(10 ** (lg - LC))), 1, 6)
    g.point(LC, db(lp(1.0)), r=1.5, color="accent")
    b.path([g(LC, -3), g(LC, -60)], color="accent", width=style.CONSTR)
    b.label(g(LC, -3), r"-3\ \mathrm{dB}", pos="below left", size="footnotesize")
    b.label(g(LC, -45), r"f_\mathrm{c} = 1.59\ \mathrm{kHz}", pos="right", size="footnotesize", color="accent")
    b.caption = "the frequency response"
