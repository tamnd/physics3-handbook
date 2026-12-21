"""E1, Chapter 4, fig:pot-sphere-potential. The potential and the field of a charged shell and of a uniform ball.

Both carry Q = 20 nC with R = 5.0 cm, the ball of ex:gau-ball and ex:pot-ball. With r in cm, V in kV and E in kV/m:
kQ = 0.17975 kV m = 17.975 kV cm, so kQ/R = 3.595 kV and kQ/R^2 = 71.9 kV/m. Outside, both are a point charge:
V = kQ/r, E = kQ/r^2. Inside the shell V = kQ/R and E = 0 (eq:pot-shell); inside the ball
V = kQ(3R^2 - r^2)/(2R^3), 5.39 kV at the centre, and E = kQr/R^3 (eq:pot-ball, eq:gau-ball-inside). The field of
the ball is minus the slope of its potential, which an assertion tests.
"""

from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, R = 20e-9, 5.0
KQ = K * Q * 100 / 1000              # kV cm


def v_shell(r):
    return KQ / max(r, R)


def v_ball(r):
    return KQ * (3 * R * R - r * r) / (2 * R**3) if r < R else KQ / r


def e_shell(r):
    return 0.0 if r < R else KQ / r**2 * 100


def e_ball(r):
    return KQ * r / R**3 * 100 if r < R else KQ / r**2 * 100


assert round(v_shell(0), 2) == 3.60 and round(v_ball(0), 2) == 5.39 and round(e_ball(R), 1) == 71.9
assert round(e_ball(2.0), 1) == 28.8                   # 2.88e4 N/C at 2 cm (ex:gau-ball)
for r in (1.0, 3.0, 4.9, 6.0, 12.0):                   # E = -dV/dr
    h = 1e-5
    assert abs(-(v_ball(r + h) - v_ball(r - h)) / (2 * h) * 100 - e_ball(r)) < 1e-4

ALT = ("Two graphs against the distance r from the centre, from 0 to 20 centimetres, for a shell and for a ball of "
       "the same charge and radius 5 centimetres. The first is the potential: the shell is flat at 3.60 kilovolts "
       "inside, the ball is a hump of 5.39 kilovolts at the centre, and both join at the surface and fall as one over "
       "r outside. The second is the field: zero inside the shell with a jump at the surface, a straight rise inside "
       "the ball, and the same fall as one over r squared outside, from 71.9 kilovolts per metre at the surface.")


@figure("e1-04-sphere-potential", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def sphere_potential(a, b):
    f = ph.Frame(a, (0, 20), (0, 6), box=(0, 0, 3.0, 2.4))
    f.axes("r", "V", "cm", "kV", xticks=[0, 5, 10, 15, 20], yticks=[0, 2, 4, 6])
    a.path([f(R, 0), f(R, 5.5)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve(v_shell, 0, 20, color="ink", dash="dashed", n=400)
    f.curve(v_ball, 0, 20, color="accent", n=400)
    f.point(0, v_ball(0), color="accent")
    a.label(f(0, v_ball(0)), r"5.39\ \mathrm{kV}", pos="above right", color="accent", size="footnotesize")
    a.text(f(2.5, v_shell(0)), "shell", pos="below", size="footnotesize")
    a.text(f(6.5, v_ball(6.5)), "ball", pos="above right", color="accent", size="footnotesize")
    a.label(f(R, 1.0), "R", pos="left", size="footnotesize")
    a.caption = "the potential"
    g = ph.Frame(b, (0, 20), (0, 80), box=(0, 0, 3.0, 2.4))
    g.axes("r", "E", "cm", "kV/m", xticks=[0, 5, 10, 15, 20], yticks=[0, 20, 40, 60, 80])
    b.path([g(R, 0), g(R, 75)], color="muted", width=style.CONSTR, dash="dotted")
    g.curve(e_shell, 0, R - 1e-9, color="ink", dash="dashed")
    g.curve(e_shell, R, 20, color="ink", dash="dashed")
    g.curve(e_ball, 0, R, color="accent")
    g.curve(e_ball, R, 20, color="accent")
    g.point(R, e_ball(R), color="accent")
    b.label(g(R, e_ball(R)), r"71.9\ \mathrm{kV/m}", pos="right", color="accent", size="footnotesize")
    b.text(g(6.5, e_ball(6.5)), "ball", pos="above right", color="accent", size="footnotesize")
    b.text(g(R, 0), "shell", pos="above right", size="footnotesize")
    b.label(g(R, 34), "R", pos="right", size="footnotesize")
    b.caption = "the field"
