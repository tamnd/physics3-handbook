"""M1, Chapter 13, fig:inertial-force-vector. The position of a body in an inertial frame S and in a frame S' whose
origin moves with the acceleration A and whose axes keep their directions."""

from phb.figlib import WIDE, figure, style

ALT = ("Two sets of axes. The axes of S have their origin O at the lower left. The axes of S' are parallel to them, "
       "with the origin O' up and to the right. An arrow R goes from O to O', an arrow r from O to a body P, and an "
       "arrow r' from O' to P, so that r is R plus r'. An arrow A at O' shows the acceleration of the frame S'.")


@figure("m1-13-inertial-force-vector", size=(WIDE, 2.3), alt=ALT)
def vectors(c):
    O, Op, P = (0.0, 0.0), (3.2, 1.0), (2.2, 2.6)
    for o, name in ((O, "S"), (Op, "S'")):
        c.arrow(o, (o[0] + 1.3, o[1]), color="muted", width=style.AXIS)
        c.arrow(o, (o[0], o[1] + 1.3), color="muted", width=style.AXIS)
        c.label((o[0] - 0.3, o[1] + 1.1), name, pos="center")
    c.point(O, "O", pos="below left")
    c.point(Op, "O'", pos="below")
    c.point(P, "P", pos="above")
    c.arrow(O, Op, color="ink", label="\\mathbf{R}", pos="below right", at=0.55)
    c.arrow(O, P, color="ink", label="\\mathbf{r}", pos="above left", at=0.5)
    c.arrow(Op, P, color="accent", width=1.2, label="\\mathbf{r}'", pos="right", at=0.5)
    c.arrow(Op, (Op[0] + 1.2, Op[1] - 0.5), color="accent", label="\\mathbf{A}", pos="right")
