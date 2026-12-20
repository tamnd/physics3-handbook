"""M1, Chapter 7, fig:restitution-vs-speed. The leading term of the model of a viscoelastic sphere (refs/
brilliantov1996.yaml): 1 - e = C v^(1/5), with C chosen so that e = 0.80 at v = 1 m/s, from 0.01 to 100 m/s on a log
scale. Only the shape is the result of the model."""

import math

from _m1_07 import Frame

from phb.figlib import FULL, figure, style

C = 0.2


def e(v):
    return 1 - C * v ** 0.2


assert abs(e(1) - 0.8) < 1e-12 and abs(e(0.01) - 0.920) < 1e-3 and abs(e(100) - 0.498) < 1e-3

ALT = ("A graph of the coefficient of restitution against the impact speed in metres per second, on a log scale "
       "from 0.01 to 100. The curve starts near 0.92 at the left and falls slowly, then faster, to about 0.50 at the "
       "right. It passes 0.80 at 1 metre per second. A dashed line at e equal to 1 is labelled elastic.")


@figure("m1-07-restitution-vs-speed", size=(FULL, 2.3), alt=ALT)
def vs_speed(c):
    f = Frame(c, (-2, 2), (0.4, 1.0), (0, 0, 7.6, 3.4))
    f.axes(xlabel=r"v\ (\mathrm{m/s})", ylabel=r"e", xticks=(-2, -1, 0, 1, 2),
           xticklabels=["0.01", "0.1", "1", "10", "100"], yticks=(0.5, 0.6, 0.7, 0.8, 0.9, 1.0), xat=0.4, yat=-2,
           over=0.3)
    c.curve(f.fn(lambda u: e(10 ** u), -2, 2), color="accent")
    c.point(f(0, 0.8), r=2.2)
    c.segment(f(-2, 0.8), f(0, 0.8), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(0.9, e(10 ** 0.9)), r"1 - e \propto v^{1/5}", pos="above right", gap=4, halo=True)
    c.curve([f(-2, 1.0), f(2, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(-1.3, 0.97), "elastic", pos="center")
