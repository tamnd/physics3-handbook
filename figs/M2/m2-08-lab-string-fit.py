"""M2, Chapter 8, fig:stw-lab-string-fit. The simulated readings of part one of lab:stw-string-tube (_m2_08_lab):
f_n against n for n = 1 to 6, and the unweighted straight line, slope 77.14(51) Hz and intercept -0.3(20) Hz. The
line is drawn from n = 0, where it meets the axis f_n close to zero (hollow dot). Not a measurement."""

from _m2_08_lab import F_N, FIT_STRING, N

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Simulated readings. A graph of the frequency in hertz, from 0 to 500, against the number of loops n, from 0 "
       "to 6. Six dots, at 79, 151, 232, 308, 384 and 464 hertz, lie on a straight line that starts at the origin. "
       "The slope of the line is the frequency of one loop, 77 hertz.")


@figure("m2-08-lab-string-fit", size=(0.6 * FULL, 2.3), alt=ALT)
def lab_string_fit(c):
    f = ph.Frame(c, (0, 6.6), (0, 500), box=(0, 0, 2.6, 2.0))
    f.axes("n", "f_n", "", "Hz", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 100, 200, 300, 400, 500])
    f.fit_line(FIT_STRING, 0, 6.4, color="accent")
    for n, x in zip(N, F_N, strict=True):
        f.point(n, x, color="ink", r=1.9)
    f.point(0, FIT_STRING.intercept, color="accent", hollow=True, r=2.0)
    c.label(f(2.0, FIT_STRING(2.0)), r"\text{slope } f_1", pos="above left", color="accent")
