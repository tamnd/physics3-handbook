"""E1, Chapter 2, fig:efl-predict. The question of the Predict box: charges +q and -q 10 cm apart, the midpoint M
and a point P on the perpendicular bisector, 5 cm above M. The figure gives no field: the reader predicts it."""

from _e1_02 import charge

from phb.figlib import WIDE, figure

ALT = ("A charge +q on the left and a charge -q on the right, 10 cm apart on a horizontal line. A point M is midway "
       "between them, and a point P is 5 cm above M.")


@figure("e1-02-predict", size=(WIDE, 1.7), alt=ALT)
def predict(c):
    c.view(-7.5, 7.5, -3.2, 6.3)
    c.segment((-5, 0), (5, 0), color="muted", width=0.4, dash="dashed")
    c.segment((0, -1.2), (0, 5.8), color="muted", width=0.4, dash="dashed")
    charge(c, (-5, 0), 1, r=0.45, label="+q", pos="left")
    charge(c, (5, 0), -1, r=0.45, label="-q", pos="right")
    c.point((0, 0), label="M", pos="above right")
    c.point((0, 5), label="P", pos="right")
    c.brace((5, -1.0), (-5, -1.0), label=r"10\ \mathrm{cm}")
    c.brace((-0.5, 0.1), (-0.5, 4.9), label=r"5\ \mathrm{cm}")
