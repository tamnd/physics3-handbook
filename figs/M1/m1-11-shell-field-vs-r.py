"""M1, Chapter 11, fig:shell-field-vs-r. The field of a thin uniform shell against the distance r from its centre, in
units of GM/R^2. The curve is the shell theorem: zero inside, GM/r^2 outside. The dots are the sum of the fields of
2000 rings at nine distances, computed without the theorem (ring_field in _m1_11.py)."""

from _m1_11 import Frame, ring_field

from phb.figlib import WIDE, figure, style

XS = [0.2, 0.5, 0.8, 0.95, 1.05, 1.25, 1.6, 2.0, 2.6]
SUMS = [ring_field(x) for x in XS]
for x, g in zip(XS, SUMS):
    exact = 0.0 if x < 1 else 1.0 / x ** 2
    assert abs(g - exact) < 2e-3, (x, g)

ALT = ("A graph of the field of a thin shell against the distance from its centre, in units of the radius R. Inside "
       "the shell, for r less than R, the field is zero. At r equal to R it jumps to GM over R squared, and outside "
       "it falls as one over r squared. Nine dots from a numerical sum over 2000 rings lie on the curve.")


@figure("m1-11-shell-field-vs-r", size=(WIDE, 2.3), alt=ALT)
def shell(c):
    F = Frame(c, (0, 3.0), (0, 1.15), (0, 0, 3.6, 2.0))
    F.axes(xlabel=r"r/R", ylabel=r"g \,/\, (GM/R^2)", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.25, 0.5, 0.75, 1])
    c.curve([F(0, 0), F(1, 0)], color="accent")
    c.curve(F.fn(lambda x: 1 / x ** 2, 1.0, 3.0), color="accent")
    c.helper(F(1, 0), F(1, 1))
    for x, g in zip(XS, SUMS):
        c.point(F(x, g), color="ink", r=2.2)
    c.text(F(0.5, 0.1), "inside: zero", pos="above", size="small")
    c.label(F(1.9, 1 / 1.9 ** 2 + 0.08), r"GM/r^2", pos="above right")
    c.text(F(2.2, 0.75), "dots: sum over 2000 rings", pos="center", size="small", color="mutedtext")
