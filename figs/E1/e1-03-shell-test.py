"""E1, Chapter 3, fig:gau-shell-test. The field on the axis inside a uniform spherical shell of radius R and charge Q
for a force law 1/r^(2 + eps), from the sum over 20000 rings of the shell (_e1_03.shell_inside), as a fraction of
kQ/R^2. For eps = 0 the field is zero everywhere inside (assert); for eps = +0.05 or -0.05 it is not, and it points
toward or away from the centre. A null measurement inside a closed conductor tests the inverse square law."""

import numpy as np
from _e1_03 import Frame, shell_inside

from phb.figlib import WIDE, figure, style

ZS = np.linspace(-0.9, 0.9, 61)
ZERO = [shell_inside(z, 0.0) for z in ZS]
PLUS = [shell_inside(z, 0.05) for z in ZS]
MINUS = [shell_inside(z, -0.05) for z in ZS]
assert max(abs(v) for v in ZERO) < 1e-4
assert PLUS[-1] < 0 < MINUS[-1]

ALT = ("A graph of the field inside a charged shell against the position along a diameter, from minus 0.9 to 0.9 "
       "of the radius. For an exact inverse square law the field is zero everywhere. For an exponent a little "
       "above 2 the field inside points toward the centre, and for an exponent a little below 2 it points away "
       "from the centre; both grow toward the shell.")


@figure("e1-03-shell-test", size=(WIDE, 2.3), alt=ALT)
def shell(c):
    top = 0.046                       # a margin above the ticks at 0.04, so the end labels clear the axis
    f = Frame(c, (-1, 1), (-top, top), (0, 0, 4.6, 2.5))
    f.axes(r"z/R", r"E_z/(kQ/R^2)", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(-0.04, -0.02, 0, 0.02, 0.04), nd=2)
    f.curve(ZS, ZERO, color="ink", width=style.VECTOR)
    f.curve(ZS, PLUS, color="accent")
    f.curve(ZS, MINUS, color="accent", dash="dashed")
    c.label(f(0.9, PLUS[-1]), r"\epsilon = +0.05", pos="left", color="accent", halo=True)
    c.label(f(0.9, MINUS[-1]), r"\epsilon = -0.05", pos="left", color="accent", halo=True)
    c.label(f(-0.55, 0), r"\epsilon = 0", pos="above", halo=True)
    f.vline(-1, color="muted", width=style.CTRL, dash="dashed")
    f.vline(1, color="muted", width=style.CTRL, dash="dashed")
    c.text(f(1, top), "shell", pos="above", color="mutedtext")
