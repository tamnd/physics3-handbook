"""F6, Chapter 2, fig:lik-three-times. The likelihood of a lifetime from three decay times, one factor at a time and
as a product.

The first three times of the worked example, 3.11, 3.79 and 0.79 microseconds. (a) Each time on its own gives the curve
exp(-t/tau)/tau, largest at tau = t. (b) The product of the three is largest at the mean, 2.56 microseconds, and its
top is 0.0030.
"""
import math

from _f6_02 import TIMES

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T3 = TIMES[:3]
MEAN = sum(T3) / 3


def one(t, tau):
    return math.exp(-t / tau) / tau


def prod(tau):
    return math.prod(one(t, tau) for t in T3)


assert round(MEAN, 2) == 2.56 and round(prod(MEAN), 4) == 0.0030
assert all(prod(MEAN) > prod(MEAN + d) for d in (-0.01, 0.01))
assert round(one(0.79, 0.79), 3) == 0.466

ALT = ("Two graphs against the lifetime tau, from 0 to 10 microseconds. (a) Three curves, each rising from zero to "
       "a top and then falling slowly. The tallest has its top of about 0.47 at 0.79; the two lower ones have tops "
       "near 0.1 at 3.11 and 3.79. (b) One curve, the product of the three, with its top of 0.0030 at 2.56, "
       "marked by a dot.")


@figure("f6-02-three-times", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def three(a, b):
    f = ph.Frame(a, (0, 10), (0, 0.56), box=(0, 0, 2.3, 1.7))
    f.axes("\\tau", "f(t_i \\mid \\tau)", r"\text{µs}", r"\text{µs}^{-1}", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[0, 0.2, 0.4], grid=False, over=0.1)
    for t, d in zip(T3, ("solid", "dashed", "dotted")):
        f.curve(lambda tau, t=t: one(t, tau), 0.05, 10, color="ink", width=style.CTRL, dash=d)
    for i, t in enumerate(T3):
        a.label(f(t, one(t, t)), f"t_{i + 1}", pos="above right" if i == 1 else "above")
    a.caption = "one time each"
    g = ph.Frame(b, (0, 10), (0, 0.0035), box=(0, 0, 2.3, 1.7))
    g.axes("\\tau", "L(\\tau)", r"\text{µs}", r"\text{µs}^{-3}", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[0, 0.001, 0.002, 0.003],
           grid=False, over=0.1)
    g.curve(prod, 0.05, 10, color="accent")
    g.point(MEAN, prod(MEAN), r=2.1, color="accent")
    b.caption = "the product of the three"
