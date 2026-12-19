"""M1, Chapter 8, fig:parallel-axis-proof (moving figure parallel-axis-proof). (a) A flat body seen along two parallel
axes: one through the centre of mass C and one through A, at the distance d. A piece dm is at r' from C and at r = r' - d
from A, where d is the vector from C to A. Then r^2 = r'^2 - 2 r'.d + d^2, and the middle term sums to zero because C
is the centre of mass. (b) The moment of inertia of a thin rod about an axis at right angles to it, as the axis moves a
distance d from the centre: I = M L^2 / 12 + M d^2, a parabola with its least value at the centre. On the site the
reader moves A and the point runs along the parabola."""

from _m1_08 import Frame, axis_dot

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A flat body of irregular shape with its centre of mass C and a second point A at the distance d from C; "
       "both are axes at right angles to the page. A small piece dm of the body is joined to C by the vector r prime "
       "and to A by the vector r. (b) A graph of the moment of inertia of a thin rod against the distance d of the "
       "axis from its centre: a parabola that starts at one twelfth M L squared at d = 0 and reaches one third M L "
       "squared at d = L over 2, at the end of the rod.")

SHAPE = [(-1.3, -0.7), (-0.2, -1.1), (1.1, -0.9), (1.7, -0.1), (1.4, 0.8), (0.3, 1.2), (-0.9, 1.0), (-1.6, 0.2)]


@figure("m1-08-parallel-axis-proof", size=(WIDE, 2.3), alt=ALT)
def proof(c):
    c.polygon(SHAPE, fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    C, A, P = (0.0, 0.0), (1.05, -0.45), (-0.55, 0.75)
    c.circle(P, 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.4))
    c.label(P, r"\mathrm{d}m", pos="above left", gap=4)
    c.arrow(C, P, color="ink", width=style.VECTOR, label=r"\mathbf{r}'", pos="left", at=0.55)
    c.arrow(A, P, color="accent", width=style.VECTOR, label=r"\mathbf{r}", pos="above right", at=0.5)
    c.arrow(C, A, color="ink", width=style.CTRL, label=r"\mathbf{d}", pos="below", at=0.55)
    axis_dot(c, C, label="C", pos="below left")
    axis_dot(c, A, color="accent", label="A", pos="below right")
    c.text((-1.7, 1.45), "(a)", pos="right")
    f = Frame(c, (0, 0.6), (0, 0.4), (2.9, -1.0, 5.9, 1.2))
    f.axes(xlabel="d", ylabel=r"I\ (ML^2)", xticks=(0.25, 0.5), xticklabels=(r"\tfrac{L}{4}", r"\tfrac{L}{2}"),
           yticks=(1 / 12, 1 / 3), yticklabels=(r"\tfrac1{12}", r"\tfrac13"), grid=False)
    c.curve(f.fn(lambda d: 1 / 12 + d * d, 0, 0.5), color="accent")
    for d in (0.0, 0.25, 0.5):
        c.point(f(d, 1 / 12 + d * d), color="accent")
    c.helper(f(0.5, 0), f(0.5, 1 / 3))
    c.helper(f(0, 1 / 3), f(0.5, 1 / 3))
    c.text((2.5, 1.45), "(b)", pos="right")
