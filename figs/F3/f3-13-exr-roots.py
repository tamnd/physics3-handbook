"""F3, Chapter 13, fig:sod-exr-roots. The roots of three characteristic equations, for exr:sod-roots-read.

The complex plane on a grid of 1, real part from -4 to 1 and imaginary part from -4.5 to 4.5: oscillator a with the
roots -1 +- 4i, b with the double root -3 (a dot inside a ring) and c with the roots -0.5 and -2, each dot labelled
with its letter. The lines Re s = 0 and Im s = 0 are drawn in ink, the axes are at the left and the bottom.
"""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ROOTS = {"a": [(-1, 4), (-1, -4)], "b": [(-3, 0)], "c": [(-0.5, 0), (-2, 0)]}

ALT = ("The complex plane with a grid of squares of side 1, the real axis from minus 4 to 1 and the imaginary axis "
       "from minus 4 to 4. Two dots marked a sit at minus 1 plus and minus 4 i. A dot with a ring round it, marked "
       "b, sits on the real axis at minus 3. Two dots marked c sit on the real axis at minus 0.5 and minus 2.")


@figure("f3-13-exr-roots", size=(HALF, 2.6), alt=ALT)
def exr_roots(c):
    f = ph.Frame(c, (-4, 1), (-4.5, 4.5), box=(0, 0, 1.25, 2.25))
    f.axes("\\mathrm{Re}\\,s", "\\mathrm{Im}\\,s", xticks=[-4, -3, -2, -1, 0, 1],
           xticklabels=["-4", "-3", "-2", "-1", "0", "1"], yticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4],
           yticklabels=["-4", "", "-2", "", "0", "", "2", "", "4"], over=0.12)
    c.segment(f(-4, 0), f(1, 0), color="ink", width=style.CTRL)
    c.segment(f(0, -4.5), f(0, 4.5), color="ink", width=style.CTRL)
    pos = {"a": "left", "b": "above left", "c": "below"}
    for name, pts in ROOTS.items():
        for x, y in pts:
            f.point(x, y, name, pos=pos[name], r=2.0)
    c.circle(f(-3, 0), 0.09, color="ink", width=0.8)
