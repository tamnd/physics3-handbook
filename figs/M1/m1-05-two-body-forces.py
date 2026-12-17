"""M1, Chapter 5, fig:two-body-forces. During a collision the two cars push on each other with forces that are
equal in size and opposite in direction at each instant."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import Frame, cart, ground, half_sine

ALT = ("Top: two cars in contact. The force of B on A points left and the force of A on B points right; the "
       "arrows have the same length. Bottom: the two forces against time. One curve is a pulse above the axis, "
       "the other is its mirror image below the axis, so the two areas are equal and opposite.")


@figure("m1-05-two-body-forces", size=(WIDE, 3.2), alt=ALT)
def two_body(c):
    ground(c, 1.0, 9.0, 5.0)
    cart(c, 2.6, 5.0, w=2.2, h=0.7, color="series1", label="A")
    cart(c, 4.8, 5.0, w=2.2, h=0.7, color="series2", label="B")
    y = 5.0 + 0.22 + 0.7 + 0.3
    c.segment((4.8, 5.22), (4.8, y + 0.15), color="muted", dash="dashed", width=0.4)
    c.arrow((4.8, y), (3.3, y), color="series1", width=1.2, label="\\mathbf{F}_{BA}", pos="above")
    c.arrow((4.8, y), (6.3, y), color="series2", width=1.2, label="\\mathbf{F}_{AB}", pos="above")
    F = half_sine(0.12, 0.010)
    f = Frame(c, (0, 14), (-20, 20), (1.0, 0.0, 9.0, 4.0))
    f.axes(xlabel="t\\,(\\mathrm{ms})", ylabel="F_x\\,(\\mathrm{N})", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[-20, -10, 0, 10, 20], grid=True)
    up = f.fn(lambda t: F(t / 1000), 0, 10)
    dn = f.fn(lambda t: -F(t / 1000), 0, 10)
    c.path(up + [f(0, 0)], color=None, closed=True, fill=tint("series2", 0.8))
    c.path(dn + [f(0, 0)], color=None, closed=True, fill=tint("series1", 0.8))
    c.curve(up, color="series2")
    c.curve(dn, color="series1", dash="dashed")
    c.label(f(8.2, 12), "F_{AB,x}", pos="right", color="series2")
    c.label(f(8.2, -12), "F_{BA,x}", pos="right", color="series1")
