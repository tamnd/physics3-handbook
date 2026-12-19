"""M1, Chapter 11, fig:potential-well-earth. The potential well of the Earth, U = -GMm/r for r >= R, in the unit
m g_s R. Three lines of the energy: E_1 = -0.4 meets the curve at r = 2.5 R, the farthest point of a bound body; E = 0
reaches infinity; E_2 = 0.25 reaches infinity with the kinetic energy E_2. The arrow is the kinetic energy at r = 1.6 R
for E_1, the gap between the line and the curve, 0.225."""

from _m1_11 import Frame

from phb.figlib import WIDE, figure, style

E1, E2, XK = -0.4, 0.25, 1.6
TURN = -1 / E1
assert abs(TURN - 2.5) < 1e-12 and abs(E1 + 1 / XK - 0.225) < 1e-12

ALT = ("A graph of the potential energy of a body and the Earth against the distance from the centre, from 1 to 8 "
       "Earth radii. The curve rises from minus 1 at the surface toward zero. A horizontal line of a negative energy "
       "E 1 meets the curve at 2.5 Earth radii, where the body must turn back. The line of zero energy and a line of "
       "a positive energy E 2 never meet the curve. A vertical arrow between the line E 1 and the curve shows the "
       "kinetic energy.")


@figure("m1-11-potential-well-earth", size=(WIDE, 2.3), alt=ALT)
def well(c):
    F = Frame(c, (0, 8), (-1.1, 0.45), (0, 0, 3.4, 1.9))
    F.axes(xlabel=r"r/R_\oplus", ylabel=r"U/(mg_\text{s}R_\oplus)", xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8],
           yticks=[-1, -0.5, 0], over=0.25)
    c.region(F.fn(lambda x: -1 / x, 1, 8) + [F(8, -1.1), F(1, -1.1)], color="muted", k=0.88)
    c.curve(F.fn(lambda x: -1 / x, 1, 8), color="accent")
    c.helper(F(1, -1.1), F(1, 0.45))
    c.path([F(1, E1), F(TURN, E1)], color="ink", width=style.VECTOR)
    c.point(F(TURN, E1), color="ink")
    c.label(F(TURN, E1), r"E_1 < 0", pos="below right", size="small", gap=4)
    c.path([F(1, 0), F(8, 0)], color="ink", width=style.VECTOR, dash="dashed")
    c.label(F(8, 0), r"E = 0", pos="above left", size="small")
    c.path([F(1, E2), F(8, E2)], color="ink", width=style.VECTOR)
    c.label(F(8, E2), r"E_2 > 0", pos="above left", size="small")
    c.arrow(F(XK, -1 / XK), F(XK, E1), color="ink", width=style.VECTOR, both=True)
    c.label(F(XK, (E1 - 1 / XK) / 2), "K", pos="left", size="small", gap=4)
    c.label(F(5.5, -1 / 5.5), r"U(r)", pos="below", color="accent", size="small", gap=5)
