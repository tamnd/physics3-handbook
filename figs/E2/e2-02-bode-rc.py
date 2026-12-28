"""E2, Chapter 2, fig:sig-bode-rc. The Bode plot of the RC low-pass of Example ex:sig-corner, f_c = 1.59 kHz.

(a) The gain in dB against log10 f from 10 Hz to 1 MHz: the true curve -10 log10(1 + (f/f_c)^2) and the sketch,
0 dB up to f_c and -20 log10(f/f_c) above. They differ most at the corner, by 3.01 dB. (b) The phase, -arctan(f/f_c),
and its sketch: 0 below f_c/10, -90 deg above 10 f_c, and a line through -45 deg at f_c between; it is off by at most
5.7 deg, at f_c/10 and 10 f_c.
"""

import math

from _e2_02 import FC, db, log_ticks, lp, phase

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LC = math.log10(FC)
assert abs(db(lp(1.0)) + 3.01) < 0.005 and abs(phase(lp(0.1)) + 5.71) < 0.005

NAMES = {1: r"10\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"}

ALT = ("Two graphs against the frequency on a logarithmic axis from 10 hertz to 1 megahertz. The first is the gain "
       "in decibels, from minus 60 to plus 5. The dashed sketch is flat at 0 decibels up to the corner at 1.59 "
       "kilohertz, then falls in a straight line by 20 decibels for each factor of ten. The solid true curve follows "
       "it far from the corner and passes 3 decibels below it at the corner. The second is the phase, from 0 to "
       "minus 90 degrees: the solid curve falls through minus 45 degrees at the corner, and the dashed sketch is "
       "three straight pieces, 0 up to a tenth of the corner, a slope through minus 45 degrees, and minus 90 from ten "
       "times the corner.")


@figure("e2-02-bode-rc", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def bode_rc(a, b):
    f = ph.Frame(a, (1, 6), (-60, 5), box=(0, 0, 2.1, 1.4))
    f.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-60, -40, -20, 0],
           yticklabels=["-60", "-40", "-20", "0"], xat=-60)
    log_ticks(a, f, 1, 6, -60, NAMES)
    for lg in range(1, 7):
        a.path([f(lg, -60), f(lg, 5)], color="light", width=style.GRID)
    f.curve(lambda lg: db(lp(10 ** (lg - LC))), 1, 6)
    f.curve(([1, LC, 6], [0, 0, -20 * (6 - LC)]), color="ink", dash="dashed", width=style.VECTOR)
    f.point(LC, db(lp(1.0)), r=1.5)
    a.label(f(LC, db(lp(1.0))), r"-3\ \mathrm{dB}", pos="below left", size="footnotesize")
    a.label(f(4.6, -20 * (4.6 - LC)), r"-20\ \mathrm{dB/decade}", pos="above right", size="footnotesize")
    a.caption = "gain"
    g = ph.Frame(b, (1, 6), (-100, 10), box=(0, 0, 2.1, 1.4))
    g.axes("", r"\arg H", "", "", xticks=[], yticks=[-90, -45, 0],
           yticklabels=[r"-90^\circ", r"-45^\circ", r"0^\circ"], xat=-100)
    log_ticks(b, g, 1, 6, -100, NAMES)
    for lg in range(1, 7):
        b.path([g(lg, -100), g(lg, 10)], color="light", width=style.GRID)
    g.curve(lambda lg: phase(lp(10 ** (lg - LC))), 1, 6)
    g.curve(([1, LC - 1, LC + 1, 6], [0, 0, -90, -90]), color="ink", dash="dashed", width=style.VECTOR)
    g.point(LC, -45, r=1.5)
    b.caption = "phase"
