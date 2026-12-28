"""E2, Chapter 5, fig:opa-active-filters. Two active filters on one supply.

(a) The band-pass of eq:opa-bandpass: the inverting amplifier with C_in in series with R_in at the input and C_f
across R_f in the feedback, the non-inverting input at V_ref. With the parts of ex:opa-band, R_in = 10 kohm,
C_in = 100 nF, R_f = 100 kohm and C_f = 470 pF, the corners are 159 Hz and 3.39 kHz and the gain between them is
near 10.

(b) The Sallen-Key low-pass of eq:opa-sallen-key with a gain of 1: R_1 and R_2 in series, C_1 from their middle
node to the output, C_2 from the non-inverting input to the ground, and the op-amp as a voltage follower. With the
parts of ex:opa-sallen-key, R = 10 kohm, C_1 = 22 nF and C_2 = 10 nF, f_0 = 1.07 kHz and Q = 0.742.
"""

import math

from _e2_01 import ground, terminal
from _e2_05 import opamp

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

R_IN, C_IN, R_F, C_F = 10e3, 100e-9, 100e3, 470e-12
R, C1, C2 = 10e3, 22e-9, 10e-9
assert abs(1 / (2 * math.pi * R_IN * C_IN) - 159.15) < 0.01 and abs(1 / (2 * math.pi * R_F * C_F) - 3386) < 1
assert abs(1 / (2 * math.pi * R * math.sqrt(C1 * C2)) - 1073.0) < 0.1 and abs(0.5 * math.sqrt(C1 / C2) - 0.7416) < 1e-4

ALT = ("Two circuits. (a) An input terminal v in feeds a capacitor C in and a resistor R in, in series, into the minus "
       "input of an op-amp. From that node a resistor R f runs over the top of the op-amp to its output, v out, and "
       "above it a capacitor C f runs the same way. The plus input goes down to a terminal marked V ref. (b) An "
       "input terminal v in feeds two resistors, R 1 and R 2, in series into the plus input of an op-amp. A "
       "capacitor C 1 runs from the node between the resistors over the top of the op-amp to its output, v out. A "
       "capacitor C 2 runs from the plus input down to the ground. A wire below the op-amp joins its output to its "
       "minus input, so the op-amp is a voltage follower.")


@figure("e2-05-active-filters", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.0), alt=ALT)
def active_filters(a, b):
    # (a) the band-pass of the first order with gain
    p = opamp(a, (1.75, 0.75))
    ym, yp = p["-"][1], p["+"][1]
    terminal(a, (0.0, ym))
    a.label((0.0, ym), r"v_\mathrm{in}", pos="above", size="footnotesize", gap=4)
    ph.wire(a, [(0.0, ym), (0.1, ym)])
    ph.capacitor(a, (0.1, ym), (0.4, ym), r"C_\mathrm{in}", side=1)
    ph.wire(a, [(0.4, ym), (0.5, ym)])
    ph.resistor(a, (0.5, ym), (1.05, ym), r"R_\mathrm{in}", size=0.42, side=1)
    xn, xo = 1.3, 2.7
    ph.wire(a, [(1.05, ym), p["-"]])
    ph.junction(a, (xn, ym))
    yr, yc = 1.4, 2.0
    ph.wire(a, [(xn, ym), (xn, yr), (1.6, yr)])
    ph.resistor(a, (1.6, yr), (2.4, yr), r"R_\mathrm{f}", size=0.5, side=1)
    ph.wire(a, [(2.4, yr), (xo, yr), (xo, 0.75)])
    ph.junction(a, (xn, yr))
    ph.junction(a, (xo, yr))
    ph.wire(a, [(xn, yr), (xn, yc), (1.85, yc)])
    ph.capacitor(a, (1.85, yc), (2.15, yc), r"C_\mathrm{f}", side=1)
    ph.wire(a, [(2.15, yc), (xo, yc), (xo, yr)])
    ph.wire(a, [p["out"], (3.0, 0.75)])
    ph.junction(a, (xo, 0.75))
    terminal(a, (3.0, 0.75))
    a.label((3.0, 0.75), r"v_\mathrm{out}", pos="above", size="footnotesize", gap=4)
    ph.wire(a, [p["+"], (1.45, yp), (1.45, 0.1)])
    terminal(a, (1.45, 0.1))
    a.label((1.45, 0.1), r"V_\mathrm{ref}", pos="right", size="footnotesize", gap=4)
    a.caption = "the band-pass"
    # (b) the Sallen-Key low-pass: + on top, the follower's feedback below
    q = opamp(b, (1.75, 0.75), minus_top=False)
    yp, ym = q["+"][1], q["-"][1]
    terminal(b, (0.0, yp))
    b.label((0.0, yp), r"v_\mathrm{in}", pos="above", size="footnotesize", gap=4)
    ph.wire(b, [(0.0, yp), (0.1, yp)])
    ph.resistor(b, (0.1, yp), (0.6, yp), r"R_1", size=0.4, side=-1)
    xm, xp, xo = 0.75, 1.16, 2.75
    ph.wire(b, [(0.6, yp), (0.85, yp)])
    ph.junction(b, (xm, yp))
    ph.resistor(b, (0.85, yp), (1.08, yp), r"R_2", size=0.23, side=-1)
    ph.wire(b, [(1.08, yp), q["+"]])
    ph.junction(b, (xp, yp))
    # C_1 over the top, from the middle node to the output
    yc = 1.55
    ph.wire(b, [(xm, yp), (xm, yc), (1.6, yc)])
    ph.capacitor(b, (1.6, yc), (1.9, yc), r"C_1", side=1)
    ph.wire(b, [(1.9, yc), (xo, yc), (xo, 0.75)])
    # C_2 down to the ground, on the left of the follower's wire
    ph.wire(b, [(xp, yp), (xp, 0.62)])
    ph.capacitor(b, (xp, 0.62), (xp, 0.32), r"C_2", side=-1)
    ground(b, (xp, 0.32))
    # the follower: the output back to the minus input, below the op-amp
    xf, yf = 1.56, 0.12
    ph.wire(b, [q["-"], (xf, ym), (xf, yf), (xo, yf), (xo, 0.75)])
    ph.wire(b, [q["out"], (3.0, 0.75)])
    ph.junction(b, (xo, 0.75))
    terminal(b, (3.0, 0.75))
    b.label((3.0, 0.75), r"v_\mathrm{out}", pos="above", size="footnotesize", gap=4)
    b.caption = "the Sallen-Key low-pass"
