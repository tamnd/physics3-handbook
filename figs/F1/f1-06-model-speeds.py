"""F1, Chapter 6, fig:smy-model-speeds. The speed of a model over the speed of the full-size body, v_m/v, against the
scale factor lambda, on log-log axes, in the same fluid. The same Froude number needs v_m/v = lambda^(-1/2); the same
Reynolds number needs v_m/v = lambda. The two lines meet only at lambda = 1. The dots are at lambda = 50.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_06 import LAM

XR, YR = (1, 100), (0.05, 200)
LS = [10 ** (2 * k / 100) for k in range(101)]

ALT = ("A graph on log axes of the ratio v m over v, from 0.05 to 200 up, against the scale factor lambda, from 1 to "
       "100 across. A line in the accent rises with slope 1 from the value 1 at lambda = 1 to 100 at lambda = 100, "
       "marked same Re. A black line falls with slope minus one half from 1 to 0.1, marked same Fr. A dot sits on "
       "each line at lambda = 50, near 50 and near 0.14.")


@figure("f1-06-model-speeds", size=(FULL, 2.6), alt=ALT)
def model_speeds(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$\lambda$", ylabel=r"$v_\text{m}/v$", xticks=[1, 10, 100], yticks=[0.1, 1, 10, 100],
           xticklabels=["1", "10", "100"], yticklabels=["0.1", "1", "10", "100"])
    c.path([f(x, x) for x in LS], color="accent", width=1.2)
    c.path([f(x, x**-0.5) for x in LS], color="ink", width=1.2)
    c.text(f(10, 10), r"same $\mathrm{Re}$", pos="above left", gap=4)
    c.text(f(10, 10**-0.5), r"same $\mathrm{Fr}$", pos="below left", gap=4)
    f.mark(LAM, LAM, color="ink", r=2.2)
    f.mark(LAM, LAM**-0.5, color="ink", r=2.2)
