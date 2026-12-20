"""M2, Chapter 8, fig:stw-exr-loop-count. The readings of exr:stw-lab-loop-count (_m2_08_lab): a student missed the
mode with one loop and numbered the modes from the first one seen, so the points (n, f) are 1 to 5 against 154 to
463 Hz. Points only, no line: the axes run down to n = 0 and f = 0 so that the reader can carry the points on and
find the intercept, one slope (77.3 Hz) above zero."""

from _m2_08_lab import F_WRONG, FIT_WRONG, N_WRONG

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert 76 < FIT_WRONG.intercept < 78

ALT = ("A graph of the frequency in hertz, from 0 to 500, against the number that a student gave each mode, from "
       "0 to 6. Five dots, at 154, 231, 309, 386 and 463 hertz for the numbers 1 to 5, lie on a straight line, but "
       "the line they suggest does not pass through the origin.")


@figure("m2-08-exr-loop-count", size=(0.6 * FULL, 2.3), alt=ALT)
def exr_loop_count(c):
    f = ph.Frame(c, (0, 6.6), (0, 500), box=(0, 0, 2.6, 2.0))
    f.axes("n", "f", "", "Hz", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 100, 200, 300, 400, 500])
    for n, x in zip(N_WRONG, F_WRONG, strict=True):
        f.point(n, x, color="ink", r=1.9)
