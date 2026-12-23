"""S14, Chapter 12, fig:spr-exr-zero (exr:spr-lab-zero). The extension of a nylon line against the load of the bags,
from the table of the problem (MADE UP, ZR_F and ZR_READ of _s14_12c.py), with error bars of 1 mm and no line. The
zero was read with no bucket, so the points lie on a line that meets the extension axis near 5 mm.
"""

from _s14_12c import ZR_F, ZR_READ

from phb.figlib import figure
from phb.figlib import physics as ph

assert ZR_READ == [5, 17, 30, 43, 55, 67]

ALT = ("A graph of the extension delta L in millimetres, from 0 to 70, against the load of the bags F in newtons, "
       "from 0 to 25, with a grid. Six dots with short error bars, at 0, 4.9, 9.8, 14.7, 19.6 and 24.5 N. They lie "
       "in a straight row that rises from 5 mm at zero load to 67 mm at 24.5 N. No line is drawn.")


@figure("s14-12-exr-zero", size=(4.2, 2.3), aspect="auto", alt=ALT)
def zero(c):
    f = ph.Frame(c, (0, 27), (0, 75))
    f.axes("F", "", "N", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 10, 20, 30, 40, 50, 60, 70],
           over=(1.1, 4.0))
    c.label(f(0, 75) + (0, 4.0), r"\Delta L\ (\mathrm{mm})", pos="right", gap=4)
    f.errorbars(ZR_F, ZR_READ, yerr=1.0, r=1.8, color="accent")
