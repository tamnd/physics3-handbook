"""F2, Chapter 11, fig:mcp-exr-sphere. The volume of a ball from a coarse diameter (exr:mcp-sphere).

The histogram of the 10^4 simulated volumes pi D^3 / 6 of sphere(), D normal about SPH_D with u = SPH_UD, drawn as a
density in cells 40 mm^3 wide from 0 to 1200 mm^3, with the normal density of the law (SPH_V, SPH_U) as a curve and
two bars under it for the symmetric and the shortest 95 percent intervals of the simulation. The asserts check the
numbers of the caption and of the exercise.
"""

import math

from _f2_11 import (SPH_D, SPH_M, SPH_SEED, SPH_U, SPH_UD, SPH_V, gauss_pdf, hist, ibar, law_curve, normals,
                   sphere, steps)

from phb.figlib import figure
from phb.figlib import physics as ph

V = math.pi * (SPH_D + SPH_UD * normals(SPH_SEED, SPH_M)) ** 3 / 6
S = sphere()
DENS = hist(V, 0, 1200, 30)
TOP = 0.0035
assert SPH_M == 10 ** 4 and S["M"] == SPH_M and abs(float(V.mean()) - S["mean"]) < 1e-9
assert (f"{SPH_V:.1f}", f"{SPH_U:.1f}") == ("523.6", "157.1")
assert (f"{S['mean']:.1f}", f"{S['median']:.1f}", f"{S['sd']:.1f}") == ("539.3", "523.0", "161.2")
assert (f"{S['sym'][0]:.1f}", f"{S['sym'][1]:.1f}") == ("271.3", "896.7")
assert (f"{S['short'][0]:.1f}", f"{S['short'][1]:.1f}") == ("252.2", "864.3")
assert max(DENS) < 0.92 * TOP and gauss_pdf(SPH_V, SPH_V, SPH_U) < 0.92 * TOP
assert 100 < V.min() < 150 and (V >= 1200).sum() < 20 and DENS[27] > 0 and DENS.index(max(DENS)) == 11
assert DENS[25] > 2 * gauss_pdf(1020, SPH_V, SPH_U)                  # the tail at 1000 to 1040 mm^3

ALT = ("A histogram of the volume V in cubic millimetres, from 0 to 1200, drawn as a density from 0 to 0.0035. The "
       "bars rise from near 140 to a peak of about 0.0026 between 440 and 480 and fall in a long tail to the right "
       "that reaches past 1100. A bell curve over them peaks at 523.6 and lies below the bars in the tail. Under the "
       "plot, two horizontal bars: symmetric, from 271.3 to 896.7, and shortest, from 252.2 to 864.3.")


@figure("f2-11-exr-sphere", size=(4.25, 2.6), alt=ALT)
def sphere_fig(c):
    f = ph.Frame(c, (0, 1200), (0, TOP), box=(0, 0, 3.2, 1.8))
    f.axes("V", "p(V)", "mm^3", "mm^{-3}", xticks=(0, 300, 600, 900, 1200), yticks=(0, 0.001, 0.002, 0.003),
           grid=False, over=0.1)
    steps(c, f, DENS, 0, 40)
    law_curve(f, SPH_V, SPH_U, 0, 1200)
    ibar(c, f, *S["sym"], 0, r"\text{symmetric}")
    ibar(c, f, *S["short"], 1, r"\text{shortest}")
