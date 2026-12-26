"""F5, Chapter 2, fig:flt-scales. Two models in reduced units: the period of a pendulum and the Lennard-Jones potential.

(a) The period T of a pendulum of length L in units of sqrt(L/g) against the amplitude θ0, 2π/M(1, cos(θ0/2)) with M
the arithmetic-geometric mean (Period of examples/F5/floats, period of _f5_02); the dashed line is the small-swing
value 2π, the dot the value 7.416 at 90°. (b) The Lennard-Jones potential U/ε = 4((r/σ)^-12 - (r/σ)^-6) (LJ, lj)
against r/σ; the dot is its minimum, -1 at r/σ = 2^(1/6). One curve serves every pendulum and, in (b), every gas
that the model fits, argon with ε/k = 120 K and σ = 0.34 nm among them (rahman1964).
"""

import math

from _f5_02 import lj, period

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RMIN = 2 ** (1 / 6)
assert f"{period(math.pi / 2):.3f}" == "7.416" and abs(lj(RMIN) + 1) < 1e-15

ALT = ("Two graphs. (a) The period in units of the square root of L over g, from 6 to 16, against the amplitude theta "
       "zero in degrees, from 0 to 170. A dashed horizontal line at 2 pi is labelled 2 pi. The curve starts on it at "
       "0 degrees, rises slowly to a dot labelled 7.42 at 90 degrees and then steeply to about 15.3 at 170 degrees. "
       "(b) U over epsilon, from -1.2 to 1.5, against r over sigma, from about 0.9 to 3. The curve falls steeply from 1.5 "
       "near r over sigma = 0.96, crosses 0 at 1, reaches a dot at -1 at 2 to the one sixth, labelled minimum, and "
       "rises slowly toward 0.")


@figure("f5-02-scales", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def scales(a, b):
    f = ph.Frame(a, (-5, 178), (5.5, 16.5), box=(0, 0, 2.3, 1.7))
    f.axes("\\theta_0", "T/\\sqrt{L/g}", "{}^\\circ", "", xticks=[0, 30, 60, 90, 120, 150],
           yticks=[6, 8, 10, 12, 14, 16], grid=False, xat=5.5)
    a.segment(f(-5, 2 * math.pi), f(178, 2 * math.pi), color="ink", width=style.CONSTR, dash="dashed")
    a.label(f(172, 2 * math.pi), "2\\pi", pos="above left")
    f.curve(lambda d: period(math.radians(d)), 0.5, 170, color="accent", width=style.VECTOR)
    f.point(90, period(math.pi / 2), r=1.8)
    a.label(f(90, period(math.pi / 2)), "7.42", pos="above left")
    a.caption = "pendulum"
    g = ph.Frame(b, (0.85, 3.1), (-1.25, 1.6), box=(0, 0, 2.3, 1.7))
    g.axes("r/\\sigma", "U/\\varepsilon", "", "", xticks=[1, 1.5, 2, 2.5, 3], xticklabels=["1", "1.5", "2", "2.5", "3"],
           yticks=[-1, 0, 1], grid=False, xat=-1.25, yat=0.85)
    b.segment(g(0.85, 0), g(3.1, 0), color="ink", width=style.AXIS)
    r0 = ((1 + math.sqrt(2.5)) / 2) ** (-1 / 6)   # lj(r0) = 1.5
    g.curve(lambda r: lj(r), r0, 3.05, color="accent", width=style.VECTOR)
    g.point(RMIN, -1, r=1.8)
    b.text(g(RMIN, -1), "minimum", pos="right")
    b.caption = "Lennard-Jones"
