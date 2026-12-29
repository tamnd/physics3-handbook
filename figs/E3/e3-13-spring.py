"""E3, Chapter 13, fig:lim-spring. The Lorentz model of an electron on a spring, and Thomson's atom that sizes it.

Two sketches, not to scale, in the units of the drawing.
(a) The nucleus, a large shaded ball at the left (fixed), holds a small electron (label -e) by a spring (label k_s)
along x. A dashed upright line marks the place of rest of the electron; an arrow x from it to the electron gives its
displacement. Above, a long arrow E along x is the field of the light at the electron. An x axis runs under it all.
(b) Thomson's atom: a disc of radius a = 1, tinted, for the uniform sphere of positive charge +e, with its radius a
drawn from the centre. The electron sits at x = 0.45 from the centre; a dashed circle of radius x about the centre
holds the charge that pulls it back. The arrow x runs from the centre to the electron.
"""

from _e3_13 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two sketches. (a) A large shaded ball, the nucleus, at the left holds a small electron, marked minus e, by a "
       "spring of constant k s along the x axis. A dashed upright line marks where the electron rests, and an arrow "
       "x from it to the electron shows how far it is moved. Above, an arrow E along x stands for the field of the "
       "light. (b) Thomson's atom: a tinted disc, a sphere of positive charge plus e and radius a. The electron sits "
       "a distance x from the centre, and a dashed circle of radius x about the centre marks the charge that pulls "
       "it back.")

R_NUC = 0.32
REST = 1.9
X_E = 2.25
R_E = 0.12


@figure("e3-13-spring", size=(W(0.9), 1.6), panels=2, share=False, ratios=(1.4, 1.0), alt=ALT)
def spring(a, b):
    # (a) the Lorentz model
    ph.ball(a, (0.0, 0.0), R_NUC, fill="muted", k=0.55)
    a.label((0.0, 0.0), "+", pos="center", gap=0)
    ph.spring(a, (R_NUC, 0.0), (X_E - R_E, 0.0), coils=8, width=0.2, label=r"k_\mathrm{s}")
    ph.ball(a, (X_E, 0.0), R_E, fill="accent", k=0.4)
    a.label((X_E, R_E), "-e", pos="above right", gap=1)
    a.segment((REST, -0.42), (REST, 0.3), color="muted", width=style.CTRL, dash="dashed")
    a.arrow((REST, -0.34), (X_E, -0.34), color="ink", width=style.CTRL, label="x", pos="below", at=0.5)
    a.arrow((0.6, 0.72), (2.4, 0.72), color="accent", width=style.VECTOR, label="E", pos="above", at=0.9)
    a.arrow((-0.45, -0.62), (2.9, -0.62), color="ink", width=style.AXIS, label="x", pos="right")
    a.text((0.0, -R_NUC), "nucleus", pos="below", gap=2)
    # (b) Thomson's atom
    b.circle((0.0, 0.0), 1.0, color="ink", width=style.VECTOR, fill="accent!20")
    b.circle((0.0, 0.0), 0.45, color="ink", width=style.CTRL, dash="dashed")
    b.point((0.0, 0.0), r=1.5)
    b.arrow((0.0, 0.0), (0.0, 1.0), color="ink", width=style.CTRL, label="a", pos="left", at=0.7)
    b.arrow((0.0, 0.0), (0.45, 0.0), color="ink", width=style.CTRL, label="x", pos="below", at=0.5)
    ph.ball(b, (0.45, 0.0), 0.09, fill="accent", k=0.4)
    b.label((0.45, 0.09), "-e", pos="above right", gap=1)
    b.label((-0.62, -0.55), "+e", pos="center", gap=0)
