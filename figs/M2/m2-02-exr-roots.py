"""M2, Chapter 2, fig:dmp-exr-roots. The roots of three damped oscillators (exr:dmp-roots).

The roots s of s^2 + gamma s + omega0^2 = 0, in 1/s: A, the pair -1.0 +- 6.0i; B, the double root -4.0;
C, the two real roots -1.0 and -16.0.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

A = [(-1.0, 6.0), (-1.0, -6.0)]
B = [(-4.0, 0.0)]
C = [(-1.0, 0.0), (-16.0, 0.0)]

ALT = ("The complex plane of the root s in units of one per second, real part from minus 18 to 2 and imaginary "
       "part from minus 8 to 8. Two points A sit at minus 1 plus and minus 6 i. One point B, marked as a double "
       "root, sits at minus 4 on the real axis. Two points C sit on the real axis at minus 1 and minus 16.")


@figure("m2-02-exr-roots", size=(FULL, 2.2), alt=ALT)
def exr_roots(c):
    f = ph.Frame(c, (-18, 2), (-8, 8), box=(0, 0, 8.0, 3.2))
    f.axes(r"\mathrm{Re}\,s", r"\mathrm{Im}\,s", "1/s", "1/s", xticks=[-16, -12, -8, -4, 0], yticks=[-6, 6],
           xat=0, yat=0, grid=False, over=0.2)
    for x, y in A:
        f.point(x, y, color="accent", r=2.2)
        c.label(f(x, y), "A", pos="left", color="accent")
    for x, y in B:
        f.point(x, y, color="accent", r=2.2)
        c.label(f(x, y), r"B\ (\text{double})", pos="above", color="accent", gap=4)
    for x, y in C:
        f.point(x, y, color="accent", r=2.2)
        c.label(f(x, y), "C", pos="above", color="accent", gap=4)
