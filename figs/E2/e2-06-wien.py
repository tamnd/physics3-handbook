"""E2, Chapter 6, fig:fbk-wien. (a) The Wien bridge oscillator: a non-inverting amplifier of gain K = 1 + R_f/R_g = 3
(20 kohm and 10 kohm), whose + input is fed from its output by a Wien network of R = 10 kohm and C = 10 nF in series,
then R and C side by side to the reference. (b) The fraction fed back, eq:fbk-wien, beta_f = 1/(3 + i(x - 1/x)) with
x = f/f_0 and f_0 = 1/(2 pi R C) = 1.59 kHz (_e2_06.wien_beta): its size peaks at 1/3 at f_0, and its phase is +26.6
degrees at f_0/2, 0 at f_0 and -26.6 degrees at 2 f_0. Log scale from 0.1 f_0 to 10 f_0.
"""

import cmath
import math

from _e2_01 import ground, terminal
from _e2_02 import log_ticks
from _e2_05 import opamp
from _e2_06 import F_WIEN, wien_beta

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_F, R_G = 20e3, 10e3
assert abs(1 + R_F / R_G - 3) < 1e-12 and abs(F_WIEN - 1.59e3) < 0.005e3
assert abs(abs(wien_beta(0.5 * F_WIEN)) - 0.298) < 0.001
NAMES = {-1: "0.1", 0: "1", 1: "10"}


def beta(lg: float) -> complex:
    return wien_beta(F_WIEN * 10 ** lg)


ALT = ("Two drawings. The first is a circuit. An op-amp has its minus input joined to a point from which a resistor "
       "R g of 10 kilohms goes to the ground and a resistor R f of 20 kilohms goes to the output. From the output a "
       "wire rises and runs back to the left over the top through a resistor R and a capacitor C in series, to a "
       "point that feeds the plus input. From that point a resistor R and a capacitor C side by side go down to the "
       "ground. The second drawing has two graphs against the frequency in units of f 0, on a logarithmic scale from "
       "0.1 to 10. The upper one, the size of beta f, is a hump that peaks at one third at f 0. The lower one, the "
       "phase of beta f, falls from near plus 90 degrees through zero at f 0 to near minus 90 degrees, passing plus "
       "26.6 degrees at a half and minus 26.6 degrees at 2.")


@figure("e2-06-wien", size=(FULL, 2.6), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def wien(a, b):
    p = opamp(a, (1.6, 1.0), minus_top=False)
    xo = 2.65
    ph.wire(a, [p["out"], (2.95, 1.0)])
    ph.junction(a, (xo, 1.0))
    terminal(a, (2.95, 1.0), r"v_\mathrm{out}", pos="right")
    # the negative feedback: R_f to the output, R_g to the reference
    xn, yf = 1.3, 0.35
    ph.wire(a, [p["-"], (xn, p["-"][1]), (xn, yf)])
    ph.junction(a, (xn, yf))
    ph.wire(a, [(xn, yf), (1.55, yf)])
    ph.resistor(a, (1.55, yf), (2.35, yf), r"R_\mathrm{f}", size=0.5, side=-1)
    ph.wire(a, [(2.35, yf), (xo, yf), (xo, 1.0)])
    ph.resistor(a, (xn, yf), (xn, -0.35), r"R_\mathrm{g}", size=0.4, side=-1)
    ground(a, (xn, -0.35))
    a.label((2.0, 0.62), r"K = 3", pos="center", size="footnotesize")
    # the Wien network: R and C in series over the top, R and C side by side to the reference
    yt, xp = 2.0, 0.9
    ph.wire(a, [(xo, 1.0), (xo, yt), (2.45, yt)])
    ph.resistor(a, (2.45, yt), (1.85, yt), "R", size=0.45, side=-1)
    ph.wire(a, [(1.85, yt), (1.65, yt)])
    ph.capacitor(a, (1.65, yt), (1.3, yt), "C", side=-1)
    ph.wire(a, [(1.3, yt), (xp, yt), (xp, p["+"][1]), p["+"]])
    ph.junction(a, (xp, 1.6))
    xr, xc = 0.25, 0.52                        # the resistor and the capacitor side by side, labels outside
    ph.wire(a, [(xp, 1.6), (xr, 1.6)])
    ph.junction(a, (xc, 1.6))
    ph.resistor(a, (xr, 1.6), (xr, 0.75), "R", size=0.4, side=-1)
    ph.capacitor(a, (xc, 1.6), (xc, 0.75), "C", side=1, size=0.12, plate=0.16)
    ph.wire(a, [(xr, 0.75), (xc, 0.75)])
    ground(a, ((xr + xc) / 2, 0.75))
    a.label((xp + 0.05, 1.35), r"\beta_\mathrm{f}v_\mathrm{out}", pos="right", size="footnotesize", color="accent")
    a.caption = "the oscillator"
    # the size and the phase of beta_f
    f = ph.Frame(b, (-1, 1), (0, 0.4), box=(0, 1.5, 2.0, 2.35))
    f.axes("", r"|\beta_\mathrm{f}|", "", "", xticks=[], yticks=[0, 1 / 3], yticklabels=["0", "1/3"], xat=0)
    log_ticks(b, f, -1, 1, 0, {})
    f.curve(lambda lg: abs(beta(lg)), -1, 1, n=300, color="accent", width=style.CURVE)
    f.point(0, 1 / 3, r=1.5, color="accent")
    g = ph.Frame(b, (-1, 1), (-90, 90), box=(0, 0, 2.0, 0.95))
    g.axes("", r"\arg\beta_\mathrm{f}", "", "", xticks=[], yticks=[-90, 0, 90],
           yticklabels=[r"-90^\circ", r"0^\circ", r"90^\circ"], xat=-90)
    log_ticks(b, g, -1, 1, -90, NAMES)
    b.path([g(-1, 0), g(1, 0)], color="muted", dash="dashed", width=style.CTRL)
    g.curve(lambda lg: math.degrees(cmath.phase(beta(lg))), -1, 1, n=300, color="accent", width=style.CURVE)
    for lg in (-math.log10(2), math.log10(2)):
        d = math.degrees(cmath.phase(beta(lg)))
        g.point(lg, d, r=1.5, color="ink")
        # above right of the upper point and below left of the lower one, the sides away from the falling curve
        b.label(g(lg, d), rf"{d:+.1f}^\circ", pos="above right" if d > 0 else "below left", size="footnotesize", gap=4)
    g.point(0, 0, r=1.5, color="accent")
    b.label(g(1, 55), r"f/f_0", pos="left", size="footnotesize", gap=3)
    b.caption = "the fraction fed back"
