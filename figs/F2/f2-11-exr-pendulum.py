"""F2, Chapter 11, fig:mcp-exr-pendulum. A short pendulum timed once (exr:mcp-short-pendulum).

The histogram of the 10^6 simulated values g = 4 pi^2 L / T^2 of short_pendulum(), L and T normal, drawn as a density
in cells 0.2 m/s^2 wide from 6 to 16 m/s^2, with the normal density of the law (SPN_G, SPN_U) as a curve and two bars
under it for the law's 95 percent interval and the symmetric interval of the simulation. The asserts check the
numbers of the caption and of the exercise, and that more of the histogram than of the curve lies above g + 2u.
"""

import math

import numpy as np

from _f2_11 import (K95, SPN_G, SPN_L, SPN_T, SPN_U, SPN_UL, SPN_UT, gauss_pdf, hist, ibar, law_curve, normals,
                    short_pendulum, steps)

from phb.figlib import figure
from phb.figlib import physics as ph

Z = normals(1181, 2 * 10 ** 6)
G = 4 * math.pi ** 2 * (SPN_L + SPN_UL * Z[0::2]) / (SPN_T + SPN_UT * Z[1::2]) ** 2
S = short_pendulum()
LAW = (SPN_G - K95 * SPN_U, SPN_G + K95 * SPN_U)
DENS = hist(G, 6, 16, 50)
TOP = 0.5
assert S["M"] == 10 ** 6 and abs(float(G.mean()) - S["mean"]) < 1e-9
assert (f"{SPN_G:.3f}", f"{SPN_U:.3f}") == ("9.870", "0.990")
assert (f"{LAW[0]:.3f}", f"{LAW[1]:.3f}") == ("7.929", "11.810")
assert (f"{S['mean']:.3f}", f"{S['median']:.3f}", f"{S['sd']:.3f}") == ("9.946", "9.870", "1.011")
assert (f"{S['sym'][0]:.3f}", f"{S['sym'][1]:.3f}") == ("8.184", "12.145")
assert (f"{S['short'][0]:.3f}", f"{S['short'][1]:.3f}") == ("8.042", "11.957")
assert max(DENS) < 0.92 * TOP and gauss_pdf(SPN_G, SPN_G, SPN_U) < 0.92 * TOP and G.min() > 6
assert (G >= 16).sum() < 20 and float(np.mean(G > SPN_G + 2 * SPN_U)) > 1.3 * 0.5 * math.erfc(math.sqrt(2))
assert float(np.mean(G < SPN_G - 2 * SPN_U)) < 0.8 * 0.5 * math.erfc(math.sqrt(2))

ALT = ("A histogram of g in m/s^2, from 6 to 16, drawn as a density from 0 to 0.5. The bars form a bell that peaks at "
       "about 0.41 between 9.6 and 9.8 and has a longer tail to the right than to the left. A bell curve over them "
       "peaks at 9.87; the bars fall below it on the far left and stay above it in the right tail. Under the plot, two"
       " horizontal bars: law, from 7.929 to 11.810, and simulation, from 8.184 to 12.145, shifted to the right.")


@figure("f2-11-exr-pendulum", size=(4.25, 2.6), alt=ALT)
def short_pendulum_fig(c):
    f = ph.Frame(c, (6, 16), (0, TOP), box=(0, 0, 3.2, 1.8))
    f.axes("g", "p(g)", "m/s^2", "s^2/m", xticks=(6, 8, 10, 12, 14, 16), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           grid=False, over=0.1)
    steps(c, f, DENS, 6, 0.2)
    law_curve(f, SPN_G, SPN_U, 6, 16)
    ibar(c, f, *LAW, 0, r"\text{law}")
    ibar(c, f, *S["sym"], 1, r"\text{simulation}")
