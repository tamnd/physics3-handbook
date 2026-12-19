"""M1, Chapter 11, fig:u-of-r. The potential energy U = -GMm/r of a body and the Earth against r/R, for r >= R, in
the unit m g_s R. The straight line is the tangent at the surface, U = -1 + (r/R - 1): its slope is m g_s, so along it
U grows as m g_s h. At h = R the line gives 1 and the curve gives 1/2: the line is twice the true change."""

from _m1_11 import Frame

from phb.figlib import WIDE, figure, style

assert abs((-1 / 2) - (-1) - 0.5) < 1e-12        # the true change from R to 2R is m g_s R / 2

ALT = ("A graph of the potential energy of a body and the Earth against the distance from the centre, in Earth "
       "radii from 1 to 5, in units of m g s R. The curve starts at minus 1 at the surface and rises toward zero, "
       "slower and slower. A straight line touches the curve at the surface and rises with the slope m g s. At 2 "
       "Earth radii the line has risen by 1, twice the true rise of one half.")


@figure("m1-11-u-of-r", size=(WIDE, 2.3), alt=ALT)
def u_of_r(c):
    F = Frame(c, (0, 5), (-1.1, 0.4), (0, 0, 3.4, 1.9))
    F.axes(xlabel=r"r/R_\oplus", ylabel=r"U/(mg_\text{s}R_\oplus)", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[-1, -0.5, 0], over=0.25)
    c.curve(F.fn(lambda x: -1 / x, 1, 5), color="accent")
    c.path(F.fn(lambda x: x - 2, 1, 2.35), color="ink", width=style.VECTOR, dash="dashed")
    c.point(F(1, -1), color="accent")
    c.text(F(1, -1), "surface", pos="above left", size="small", color="mutedtext", gap=4)
    c.helper(F(2, -1), F(2, 0))
    c.helper(F(1, -1), F(2, -1))
    c.point(F(2, -0.5), color="accent")
    c.point(F(2, 0), color="ink")
    c.brace(F(2.05, -0.5), F(2.05, -1), r"\tfrac12", size="small")
    c.text(F(2.4, 0.15), r"tangent: $mg_\text{s}h$", pos="right", size="small")
    c.label(F(4.0, -0.25), r"-\frac{GMm}{r}", pos="below", color="accent", size="small")
