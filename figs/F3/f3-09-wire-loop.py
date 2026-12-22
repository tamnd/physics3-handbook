"""F3, Chapter 9, fig:crv-wire-loop. The field and the current of the wire of ex:crv-wire-current.

(a) The cross-section, in mm: the wire of radius a = 2.0 mm shaded, with the current out of the page marked at the
centre. On the ray phi = 0 the field B_phi is drawn along phi-hat at s = 1, 2, 3, 4 and 6 mm, at 1.6 mm per mT: from
B0 (s/a)^2 inside and B0 a/s outside, 0.25, 1, 0.667, 0.5 and 0.333 mT (asserted). A small loop with the sides ds
(from 0.9 to 1.3 mm) and s d phi (from 120 to 145 degrees) sits inside the wire. (b) B_phi/B0 (ink) and J_z/J(a)
(accent) against s from 0 to 6 mm, with J = 3 B0 s/(mu0 a^2) inside and zero outside; the surface is dotted.
"""

import numpy as np
from _f3_09 import phat, polar

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A = 2.0
B = lambda s: (s / A) ** 2 if s <= A else A / s
SS = (1.0, 2.0, 3.0, 4.0, 6.0)
assert [round(B(s), 3) for s in SS] == [0.25, 1.0, 0.667, 0.5, 0.333]
K = 1.6
S1, S2, P1, P2 = 0.9, 1.3, 120.0, 145.0

ALT = ("(a) The round cross-section of a wire, shaded, with a dot in a circle at its centre: the current comes out "
       "of the page. Along a line from the centre to the right, arrows point up, at right angles to the line: the "
       "field. Inside the wire they grow from short to long; the longest is at the surface, and outside they get "
       "shorter again. A small piece of the wire bounded by two arcs and two short radial sides, d s and s d phi, is "
       "shaded darker in the upper left. (b) A graph against the distance from the axis: the field rises as a "
       "parabola to 1 at the surface and then falls; the current density rises in a straight line to 1 at the "
       "surface and drops to zero outside.")


@figure("f3-09-wire-loop", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.05), alt=ALT)
def wire_loop(a, b):
    a.view(-2.4, 6.6, -2.3, 2.3)
    a.circle((0, 0), A, color="ink", width=style.VECTOR, fill=tint("accent", 0.85))
    a.circle((0, 0), 0.22, color="ink", width=style.CTRL, fill="white")
    a.point((0, 0), r=1.2)
    a.segment((0, 0), (6.5, 0), color="muted", width=style.CONSTR, dash="dashed")
    for s in SS:
        a.arrow((s, 0), (s, K * B(s)), color="accent", width=style.CURVE)
        a.point((s, 0), r=1.2)
    a.label((A, K * B(A)), "B_\\varphi", pos="above", color="accent", gap=2)
    a.label((A, 0), "a", pos="below right", gap=2)
    t = np.linspace(P1, P2, 20)
    loop = [polar(S1, x) for x in t] + [polar(S2, x) for x in t[::-1]]
    a.polygon(loop, color="ink", width=style.CTRL, fill=tint("accent", 0.55))
    a.label(polar(S2, P2) + 0.0 * phat(P2), "\\mathrm{d}s", pos="above left", gap=2)
    a.label(polar(S2 + 0.05, (P1 + P2) / 2), "s\\,\\mathrm{d}\\varphi", pos="above right", gap=2)
    a.caption = "the cross-section"

    f = ph.Frame(b, (0, 6.5), (0, 1.25), box=(0, 0, 2.6, 1.6))
    f.axes("s", "", "mm", "", xticks=[0, 2, 4, 6], yticks=[0, 0.5, 1.0], grid=False)
    b.segment(f(A, 0), f(A, 1.25), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(B, 0, 6.5, color="ink", n=300)
    f.curve(lambda s: s / A, 0, A, color="accent")
    b.path([f(A, 1.0), f(A, 0.0), f(6.5, 0.0)], color="accent", width=style.CURVE)
    b.label(f(4.6, 0.72), "B_\\varphi/B_0", pos="center")
    b.label(f(0.95, 1.17), "J_z/J(a)", pos="center", color="accent")
    b.caption = "the field and the current"
