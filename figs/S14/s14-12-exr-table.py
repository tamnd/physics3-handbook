"""S14, Chapter 12, fig:spr-exr-table (exr:spr-table). The force on a spring against its extension, from the readings
of the table of the problem (MADE UP, TB_F and TB_LEN of _s14_12c.py): eight dots for zero to seven loads of 100 g,
with no line. The first six dots lie on a line of slope 30 N/m; the last two lie to the right of it.
"""

from _s14_12c import TB_F, TB_X

from phb.figlib import figure
from phb.figlib import physics as ph

assert TB_X == [0.0, 3.3, 6.5, 9.8, 13.1, 16.4, 20.4, 26.4]

ALT = ("A graph of the force F in newtons, from 0 to 7, against the extension x in centimetres, from 0 to 30, with a "
       "grid. Eight dots, for zero to seven loads. The first six dots, up to about 16 cm and 4.9 N, lie in a straight "
       "row from the origin. The dot at about 20 cm and 5.9 N lies a little to the right of this row, and the dot at "
       "about 26 cm and 6.9 N lies far to the right of it. No line is drawn.")


@figure("s14-12-exr-table", size=(4.2, 2.3), aspect="auto", alt=ALT)
def table(c):
    f = ph.Frame(c, (0, 30), (0, 7.5))
    f.axes("x", "F", "cm", "N", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 1, 2, 3, 4, 5, 6, 7], over=(1.2, 0.4))
    for x, F in zip(TB_X, TB_F):
        f.point(x, F, color="accent", r=2.0)
