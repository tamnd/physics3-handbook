"""F2, Chapter 11, fig:mcp-validation. The validation test of JCGM 101, 8, for the cases of the chapter
(sec:mcp-validation).

(a) The histogram of the 10^6 simulated sums of four rectangles, the fourth ten times wider (additive(True)), drawn as
a density in cells 1 wide from -30 to 30, with the normal density of the law (standard deviation sqrt(103)) and two
bars under it for the 95 percent intervals of the law and of the simulation. (b) For seven cases, the larger of
d_low and d_high of validate() in units of the tolerance delta for two significant digits, on a logarithmic scale,
with a dashed line at 1. The asserts check the numbers of the caption.
"""

import math

from _f2_11 import (K95, PN_G, PN_UC, RS_U, additive, hist, ibar, law_curve, logticks, pendulum, resistors, steps,
                    tower, tower_law, uniforms, validate)

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = additive(True)
UW = math.sqrt(103)
X = math.sqrt(3) * (2 * uniforms(1162, 4 * 10 ** 6).reshape(10 ** 6, 4) - 1)
X[:, 3] *= 10
Y = X.sum(axis=1)
assert abs(float(Y.mean()) - W["mean"]) < 1e-9 and f"{K95 * UW:.2f}" == "19.89"
assert (f"{W['sym'][0]:.2f}", f"{W['sym'][1]:.2f}") == ("-17.00", "17.03")
DENS = hist(Y, -30, 30, 60)
TOP = 0.045
assert max(DENS) < 0.92 * TOP and 1 / math.sqrt(2 * math.pi * 103) < 0.92 * TOP and float(abs(Y).max()) < 30
assert max(DENS[20:40]) - min(DENS[20:40]) < 0.002 and DENS[5] < 0.3 * max(DENS)       # flat middle, sloping flanks


def ratio(v):
    return max(v["dlow"], v["dhigh"]) / v["delta"]


CASES = (
    (r"\text{two resistors}", validate(200, RS_U, *resistors()[0]["sym"]), "9.7"),
    (r"\text{four equal rectangles}", validate(0, 2.0, *additive(False)["sym"]), "0.93"),
    (r"\text{one wide rectangle}", validate(0, UW, *W["sym"]), "5.8"),
    (r"\text{tower, } 30^\circ", validate(tower_law(30)["h"], tower_law(30)["u"], *tower(30)["sym"]), "1.9"),
    (r"\text{tower, } 60^\circ", validate(tower_law(60)["h"], tower_law(60)["u"], *tower(60)["sym"]), "16"),
    (r"\text{tower, } 80^\circ", validate(tower_law(80)["h"], tower_law(80)["u"], *tower(80)["sym"]), "54"),
    (r"\text{pendulum}", validate(PN_G, PN_UC, *pendulum()["sym"]), "1.8"),
)
for _, v, text in CASES:
    assert f"{ratio(v):.2g}" == text and v["ok"] == (ratio(v) <= 1)
assert [v["ok"] for _, v, _ in CASES] == [False, True, False, False, False, False, False]
LO, HI = 0.1, 100

ALT = ("Two panels. (a) A histogram of y from -30 to 30, drawn as a density from 0 to 0.045: flat at about 0.029 from "
       "about -12 to 12, with sloping flanks down to zero near -22 and 22. A bell curve over it peaks higher, at "
       "0.039, and reaches out further. Under the plot, two horizontal bars: law, from -19.89 to 19.89, and "
       "simulation, from -17.00 to 17.03. (b) Seven rows of dots on a logarithmic scale from 0.1 to 100, with a dashed"
       " vertical line at 1, each dot with its value: two resistors 9.7; four equal rectangles 0.93, the only dot left"
       " of the line; one wide rectangle 5.8; tower, 30 degrees 1.9; tower, 60 degrees 16; tower, 80 degrees 54; "
       "pendulum 1.8.")


@figure("f2-11-validation", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def validation(a, b):
    f = ph.Frame(a, (-30, 30), (0, TOP), box=(0, 0, 1.9, 1.7))
    f.axes("y", "p(y)", "", "", xticks=(-30, -15, 0, 15, 30), yticks=(0, 0.02, 0.04), grid=False, over=0.1, yat=-30)
    steps(a, f, DENS, -30, 1.0)
    law_curve(f, 0, UW, -30, 30)
    ibar(a, f, -K95 * UW, K95 * UW, 0, r"\text{law}")
    ibar(a, f, *W["sym"], 1, r"\text{simulation}")

    n = len(CASES)
    g = ph.Frame(b, (math.log10(LO), math.log10(HI)), (-0.5, n - 0.5), box=(0, 0, 1.7, 1.7))
    b.segment(g(math.log10(LO), -0.5), g(math.log10(HI), -0.5), color="ink", width=style.AXIS)
    logticks(b, g, (0.1, 1, 10, 100), "x")
    b.label(g(math.log10(HI), -0.5), r"d/\delta", pos="right", gap=4)
    b.segment(g(0, -0.5), g(0, n - 0.5), color="muted", width=style.CTRL, dash="dashed")
    for i, (name, v, text) in enumerate(CASES):
        y = n - 1 - i
        b.segment(g(math.log10(LO), y), g(math.log10(ratio(v)), y), color="light", width=style.GRID)
        g.point(math.log10(ratio(v)), y, color="accent", r=2.0)
        b.label(g(math.log10(ratio(v)), y), text, pos="right", gap=4)
        b.label(g(math.log10(LO), y), name, pos="left", gap=4)
