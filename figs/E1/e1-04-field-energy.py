"""E1, Chapter 4, fig:pot-field-energy. Where the energy of a charged ball and of a charged shell sits in the field.

The ball of ex:gau-ball and ex:pot-ball, Q = 20 nC, R = 5.0 cm. (a) The energy per volume u_E = eps0 E^2/2 against r:
inside E = kQr/R^3, so u_E grows as r^2 to eps0 (kQ/R^2)^2/2 = 0.0229 J/m^3 at the surface, and outside it falls as
1/r^4. (b) The part of the whole energy that lies within the radius r, from the integral of u_E 4 pi r^2 dr. For the
shell (energy kQ^2/2R, all outside) it is 1 - R/r: half lies within r = 2R. For the ball (energy 3kQ^2/5R) it is
(r/R)^5/6 inside, one sixth at the surface, and 1 - (5/6)(R/r) outside: half lies within r = 5R/3.
"""

import math

from _e1_04 import EPS0, K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, R = 20e-9, 0.05


def e_ball(r):
    return K * Q * r / R**3 if r < R else K * Q / r**2


def u_ball(r):
    return EPS0 * e_ball(r) ** 2 / 2


def frac_ball(x):                      # x = r/R
    return x**5 / 6 if x < 1 else 1 - 5 / (6 * x)


def frac_shell(x):
    return 0.0 if x < 1 else 1 - 1 / x


# the integral of u_E over all space is 3kQ^2/(5R) for the ball and kQ^2/(2R) for the shell
n = 200000
dr = 40 * R / n
total = sum(u_ball((i + 0.5) * dr) * 4 * math.pi * ((i + 0.5) * dr) ** 2 * dr for i in range(n))
total += K * Q * Q / (2 * 40 * R)      # the tail beyond 40 R, where u_E is that of a point charge
assert abs(total / (0.6 * K * Q * Q / R) - 1) < 1e-4 and round(0.6 * K * Q * Q / R * 1e6, 1) == 43.1
assert round(u_ball(R), 4) == 0.0229 and abs(frac_ball(5 / 3) - 0.5) < 1e-12 and frac_shell(2) == 0.5

ALT = ("Two graphs. The first is the energy per volume of the field of a charged ball against the distance r from "
       "the centre: it rises from zero at the centre as r squared to 0.023 joules per cubic metre at the surface, "
       "then falls steeply outside. The second is the part of the whole energy that lies within the radius r, in "
       "units of R, from 0 to 8: the curve of the shell is zero inside and rises to one half at r = 2R; the curve of "
       "the ball starts at zero, reaches one sixth at the surface and one half at r = 5R/3, and both creep toward 1.")


@figure("e1-04-field-energy", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def field_energy(a, b):
    f = ph.Frame(a, (0, 15), (0, 0.025), box=(0, 0, 3.0, 2.4))
    f.axes("r", "u_E", "cm", "J/m^3", xticks=[0, 5, 10, 15], yticks=[0, 0.01, 0.02],
           yticklabels=["0", "0.01", "0.02"])
    a.path([f(5, 0), f(5, 0.025)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda x: u_ball(x / 100), 0, 15, color="accent", n=400)
    f.point(5, u_ball(R), color="accent")
    a.label(f(5, u_ball(R)), r"0.023\ \mathrm{J/m^3}", pos="right", color="accent", size="footnotesize")
    a.label(f(5, 0.002), "R", pos="right", size="footnotesize")
    a.caption = "the energy per volume, ball"
    g = ph.Frame(b, (0, 8), (0, 1.0), box=(0, 0, 3.0, 2.4))
    g.axes("r/R", "", xticks=[0, 1, 2, 4, 6, 8], yticks=[0, 0.5, 1.0], yticklabels=["0", "1/2", "1"])
    b.label(g(0, 1.0) + (0, 0.25), r"U(<r)/U", pos="right", gap=4)
    b.path([g(0, 0.5), g(8, 0.5)], color="muted", width=style.CONSTR, dash="dotted")
    g.curve(frac_shell, 1.0, 8, color="ink", dash="dashed", n=400)
    b.path([g(0, 0), g(1, 0)], color="ink", width=style.CURVE, dash="dashed")
    g.curve(frac_ball, 0, 8, color="accent", n=400)
    g.point(2, 0.5, color="ink")
    g.point(5 / 3, 0.5, color="accent")
    g.point(1, 1 / 6, color="accent")
    b.label(g(1, 1 / 6), r"1/6", pos="right", color="accent", size="footnotesize")
    b.text(g(5, frac_ball(5)), "ball", pos="above left", color="accent", size="footnotesize")
    b.text(g(5, frac_shell(5)), "shell", pos="below right", size="footnotesize")
    b.caption = "the energy within r"
