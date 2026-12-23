"""F2, Chapter 11, fig:mcp-exr-square. The square of a normal input of estimate zero (exr:mcp-square).

The histogram of the 10^6 simulated values Y = X^2 of square(), X standard normal, drawn as a density in cells 0.1
wide from 0 to 8. The law of propagation gives y = 0 with u(y) = 0, a point mass, drawn as an arrow at 0. Two bars
under the plot mark the symmetric and the shortest 95 percent intervals of the simulation. The asserts check the
numbers of the caption and of the exercise.
"""

from _f2_11 import hist, ibar, normals, square, steps

from phb.figlib import figure, style
from phb.figlib import physics as ph

Y = normals(1182, 10 ** 6) ** 2
S = square()
DENS = hist(Y, 0, 8, 80)
TOP = 3.0
assert S["M"] == 10 ** 6 and abs(float(Y.mean()) - S["mean"]) < 1e-9
assert (f"{S['mean']:.3f}", f"{S['sd']:.3f}", f"{S['median']:.3f}") == ("0.998", "1.411", "0.454")
assert (f"{S['sym'][0]:.5f}", f"{S['sym'][1]:.3f}") == ("0.00098", "5.019")
assert S["short"][0] < 1e-6 and f"{S['short'][1]:.3f}" == "3.833"
assert DENS.index(max(DENS)) == 0 and max(DENS) < 0.9 * TOP and all(a > b for a, b in zip(DENS[:20], DENS[1:21]))
assert (Y >= 8).sum() < 0.005 * len(Y)

ALT = ("A histogram of Y, from 0 to 8, drawn as a density from 0 to 3. The first bar, at the left edge, is the tallest"
       " at about 2.5; the bars fall steeply after it and then slowly toward zero by 8. An arrow at Y = 0 points up to"
       " the top of the plot, labelled law. Under the plot, two horizontal bars: symmetric, from 0.00098 to 5.019, and"
       " shortest, from 0 to 3.833.")


@figure("f2-11-exr-square", size=(4.25, 2.6), alt=ALT)
def square_fig(c):
    f = ph.Frame(c, (-0.5, 8), (0, TOP), box=(0, 0, 3.2, 1.8))
    f.axes("Y", "p(Y)", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 1, 2, 3), grid=False, over=0.1)
    steps(c, f, DENS, 0, 0.1)
    c.arrow(f(0, 0), f(0, TOP), color="ink", width=style.CURVE)
    c.label(f(0, 0.8 * TOP), r"\text{law}", pos="right", gap=6)
    ibar(c, f, *S["sym"], 0, r"\text{symmetric}")
    ibar(c, f, *S["short"], 1, r"\text{shortest}")
