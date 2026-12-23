"""F3, Chapter 12, fig:fod-drag. The fall of the coffee filter of ex:fod-filter from rest.

The terminal speed is vt = 1.20 m/s, g = 9.81 m/s^2 (_f3_12). (a) The speed against the time from 0 to 0.6 s: free fall
v = g t (muted, dashed) up to vt; linear drag with the same terminal speed, v = vt (1 - exp(-g t/vt)) (ink); quadratic
drag, v = vt tanh(g t/vt) of eq:fod-tanh (accent); the level vt (muted, dashed). Dots at 95 percent of vt: 0.224 s
for the quadratic drag and 0.366 s for the linear (asserted). (b) The distance fallen with quadratic drag,
z = (vt^2/g) ln cosh(g t/vt), from 0 to 0.6 s (accent), and its line at long times, vt t - (vt^2/g) ln 2 (ink,
dashed), which lies 0.102 m behind the line vt t of a body that had vt from the start (muted, dotted; asserted);
the gap is marked at 0.5 s.
"""

import math

from _f3_12 import G, VT, v_lin, v_quad, z_quad

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T95Q = math.atanh(0.95) * VT / G
T95L = math.log(20) * VT / G
LAG = VT * VT / G * math.log(2)
assert round(T95Q, 3) == 0.224 and round(T95L, 3) == 0.366 and round(LAG, 3) == 0.102

ALT = ("(a) A graph of the speed of the filter against the time from 0 to 0.6 seconds. A dashed straight line from "
       "the origin is free fall. Two curves start along it and bend over toward a dashed level at 1.2 metres per "
       "second: the curve of quadratic drag stays close to free fall longer and reaches the level sooner, with a dot "
       "at 95 percent near 0.22 seconds; the curve of linear drag bends at once and gets there later, with its dot "
       "near 0.37 seconds. (b) The distance fallen against the time from 0 to 0.6 seconds: a curve that starts flat "
       "and turns into a straight line. A dashed straight line follows it at long times; a dotted line through the "
       "origin with the same slope lies above it, by about 0.1 metre, marked at 0.5 seconds.")


@figure("f3-12-drag", size=(FULL, 2.15), panels=2, share=False, alt=ALT)
def drag(a, b):
    f = ph.Frame(a, (0, 0.6), (0, 1.5), box=(0, 0, 2.35, 1.65))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.5, 1.0, 1.5], grid=False)
    a.segment(f(0, VT), f(0.6, VT), color="muted", width=style.CTRL, dash="dashed")
    a.segment(f(0, 0), f(VT / G, VT), color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda t: float(v_lin(t)), 0, 0.6, color="ink", width=style.VECTOR)
    f.curve(lambda t: float(v_quad(t)), 0, 0.6, color="accent")
    f.point(T95L, 0.95 * VT, r=1.9, color="ink")
    f.point(T95Q, 0.95 * VT, r=1.9, color="accent")
    a.label(f(0.6, VT), "v_\\mathrm{t}", pos="above left", gap=2)
    a.caption = "the speed"

    g = ph.Frame(b, (0, 0.6), (0, 0.75), box=(0, 0, 2.35, 1.65))
    g.axes("t", "z", "s", "m", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.25, 0.5, 0.75], grid=False)
    b.segment(g(0, 0), g(0.6, 0.6 * VT), color="muted", width=style.CTRL, dash="dotted")
    b.segment(g(LAG / VT, 0), g(0.6, 0.6 * VT - LAG), color="ink", width=style.VECTOR, dash="dashed")
    g.curve(lambda t: float(z_quad(t)), 0, 0.6, color="accent")
    t = 0.5
    b.segment(g(t, t * VT - LAG), g(t, t * VT), color="ink", width=style.CTRL)
    b.label(g(t, t * VT - LAG / 2), "(v_\\mathrm{t}^2/g)\\ln 2", pos="right", gap=3)
    b.caption = "the distance fallen"
