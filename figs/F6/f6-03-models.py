"""F6, Chapter 3, fig:nlf-models. Three models that are not linear in their parameters.

(a) The decay A exp(-t/tau) with A = 1 for tau = 0.8 s (solid) and for 0.4 and 1.6 s (dashed and dotted). (b) The
resonance curve H / (1 + (2(f - f0)/Gamma)^2) with H = 1, f0 = 880 Hz for Gamma = 4 Hz (solid) and 2 and 8 Hz.
(c) The damped sine A exp(-t/tau) cos(omega t) with A = 1, tau = 1 s, for frequencies 2 Hz (solid) and 2.25 Hz
(dashed): after two periods the two are out of step. Changing tau, Gamma or omega changes the shape of the curve, not
only its size, and that is what makes a model nonlinear.
"""
import math

from _f6_03 import damped, decay, lorentz

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three small graphs. (a) Three falling curves that start at 1 at time zero: the solid one halves in about "
       "half a second, a dashed one falls twice as fast and a dotted one twice as slowly. (b) Three peaks centred "
       "at 880 Hz, all of height 1: a solid one of middle width, a narrow dashed one and a wide dotted one. (c) "
       "Two waves inside the same shrinking envelope, from 0 to 2 s: they start together and drift apart until "
       "one is high where the other is low.")


@figure("f6-03-models", size=(FULL, 1.85), panels=3, share=False, alt=ALT)
def models(a, b, c):
    f = ph.Frame(a, (0, 3), (0, 1.1), box=(0, 0, 1.45, 1.2))
    f.axes("t", "y", "s", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, over=0.1)
    for tau, dash, color in ((0.4, "dashed", "ink"), (1.6, "dotted", "ink"), (0.8, "solid", "accent")):
        f.curve(lambda t, tau=tau: decay(t, [1, tau]), color=color, dash=dash,
                width=style.CURVE if color == "accent" else style.VECTOR)
    a.caption = "decay"
    g = ph.Frame(b, (860, 900), (0, 1.1), box=(0, 0, 1.45, 1.2))
    g.axes("f", "y", "Hz", "", xticks=[860, 880, 900], yticks=[0, 0.5, 1], grid=False, over=0.1)
    for gam, dash, color in ((2, "dashed", "ink"), (8, "dotted", "ink"), (4, "solid", "accent")):
        g.curve(lambda f, gam=gam: lorentz(f, [1, 880, gam]), color=color, dash=dash, n=400,
                width=style.CURVE if color == "accent" else style.VECTOR)
    b.caption = "resonance"
    h = ph.Frame(c, (0, 2), (-1.05, 1.1), box=(0, 0, 1.45, 1.2))
    h.axes("t", "y", "s", "", xticks=[0, 1, 2], yticks=[-1, 0, 1], grid=False, over=0.1)
    c.segment(h(0, 0), h(2, 0), color="light", width=style.GRID)
    h.curve(lambda t: damped(t, [1, 1, 2 * math.pi * 2.25, 0]), color="ink", dash="dashed", width=style.VECTOR,
            n=400)
    h.curve(lambda t: damped(t, [1, 1, 2 * math.pi * 2, 0]), color="accent", n=400)
    c.caption = "damped sine"
