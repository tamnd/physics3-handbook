"""E1, Chapter 12, fig:mxw-squares. The rule of eq:mxw-c-uncertainty as a right triangle: the two legs are half the
relative uncertainties of eps0 and mu0, and the hypotenuse is the relative uncertainty of c, all in percent and drawn
to one scale. (a) Two inputs of 4 percent each (the sentence after the rule): legs 2.0 and 2.0, hypotenuse 2.83.
(b) The foil and the coil of ex:mxw-c-lab, 4.0 and 1.6 percent: legs 2.0 and 0.8, hypotenuse 2.15. The longer leg
sets most of the hypotenuse."""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two right triangles drawn to one scale, all lengths in percent. (a) Two equal legs of 2.0, half of the "
       "relative uncertainty of epsilon nought and half of that of mu nought, and a hypotenuse of 2.83, the "
       "relative uncertainty of c. (b) A horizontal leg of 2.0 for epsilon nought and a short vertical leg of 0.8 "
       "for mu nought from the coil; the hypotenuse is 2.15, only a little longer than the long leg.")

S = 0.55   # canvas units per percent


def triangle(c, ue, um):
    he, hm = ue / 2, um / 2
    p0, p1, p2 = (0, 0), (S * he, 0), (S * he, S * hm)
    c.view(-1.0, 2.6, -0.5, 1.4)
    c.segment(p0, p1, color="ink", width=style.CURVE)
    c.segment(p1, p2, color="ink", width=style.CURVE)
    c.segment(p0, p2, color="accent", width=style.CURVE)
    c.right_angle(p1, p0, p2)
    c.label(((p0[0] + p1[0]) / 2, 0), rf"u_\varepsilon/2 = {he:.1f}", pos="below")
    c.label((p1[0], p2[1] / 2), rf"u_\mu/2 = {hm:.1f}", pos="right")
    c.label((p2[0] / 2, p2[1] / 2), rf"\delta c/c = {math.hypot(he, hm):.2f}", pos="above left", color="accent")


@figure("e1-12-squares", size=(FULL, 1.9), panels=2, cols=2, alt=ALT)
def squares(a, b):
    triangle(a, 4.0, 4.0)
    a.caption = "4 and 4 percent"
    triangle(b, 4.0, 1.6)
    b.caption = "4.0 and 1.6 percent"
