"""F2, Chapter 11, fig:mcp-ratio. The speed of the ball of Chapter 6 from a short time (sec:mcp-nonlinear).

The histogram of the 10^6 simulated speeds v = s/t of speed_values(), t normal about SP_T with u = SP_UT, drawn as a
density in cells 1 m/s wide from 0 to 60 m/s, with the normal density of the law (mean SP_V, standard deviation SP_U)
as a curve, and two bars under it for the 95 percent intervals of the law and of the simulation. The peak of the
exact density, f(1/v) / v^2 with f the normal density of t, is found on a grid of 0.001 m/s. The asserts check the
numbers of the caption.
"""

from _f2_11 import K95, SP_S, SP_T, SP_U, SP_UT, SP_V, gauss_pdf, hist, ibar, law_curve, speed, speed_values, steps

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

V = speed_values()
S = speed()
LAW = (SP_V - K95 * SP_U, SP_V + K95 * SP_U)
DENS = hist(V, 0, 60, 60)
TOP = 0.12
MODE = max((gauss_pdf(SP_S / v, SP_T, SP_UT) / v ** 2, v) for v in (k / 1000 for k in range(10000, 30000)))[1]
assert len(V) == 10 ** 6 and S["M"] == 10 ** 6 and f"{MODE:.1f}" == "18.6" and DENS.index(max(DENS)) == 18
assert (f"{SP_V:.1f}", f"{SP_U:.1f}") == ("20.0", "4.0")
assert (f"{LAW[0]:.1f}", f"{LAW[1]:.1f}") == ("12.2", "27.8")
assert (f"{S['sym'][0]:.2f}", f"{S['sym'][1]:.2f}") == ("14.37", "32.87")
assert max(DENS) < 0.92 * TOP and gauss_pdf(SP_V, SP_V, SP_U) < 0.92 * TOP and DENS[50] > 0
assert DENS[12] < gauss_pdf(12.5, SP_V, SP_U) and DENS[35] > 10 * gauss_pdf(35.5, SP_V, SP_U)
assert V.min() > 0 and (V >= 60).sum() < 0.001 * len(V)

ALT = ("A histogram of the speed v in m/s, from 0 to 60, drawn as a density from 0 to 0.12. The bars rise from about "
       "10 m/s to a peak of about 0.107 between 18 and 19 m/s and fall in a long tail to the right that reaches past "
       "50 m/s. A bell curve over them peaks at 20 m/s, below the bars at the peak, and lies above them on the left "
       "and below them in the tail. Under the plot, two horizontal bars: law, from 12.2 to 27.8, and simulation, from "
       "14.37 to 32.87.")


@figure("f2-11-ratio", size=(FULL, 2.6), alt=ALT)
def ratio(c):
    f = ph.Frame(c, (0, 60), (0, TOP), box=(0, 0, 4.0, 1.8))
    f.axes("v", "p(v)", "m/s", "s/m", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 0.04, 0.08, 0.12),
           grid=False, over=0.1)
    steps(c, f, DENS, 0, 1.0)
    law_curve(f, SP_V, SP_U, 0, 60)
    ibar(c, f, *LAW, 0, r"\text{law}")
    ibar(c, f, *S["sym"], 1, r"\text{simulation}")
