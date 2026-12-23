"""F2, Chapter 11, fig:mcp-lab-pendulum. The phone pendulum of Chapter 5 by simulation (sec:mcp-milestone-lab).

(a) The histogram of the 10^6 simulated values of g of pendulum(), drawn as a density in cells 0.002 m/s^2 wide from
9.72 to 9.90 m/s^2, with the normal density of the law (PN_G, PN_UC) and two bars under it for the 95 percent
intervals of the law and of the simulation. (b) The two ends of the symmetric interval for M = 10^4, 10^5 and 10^6
(the first M trials of the same streams), as differences from the ends of the law's interval, with bands of +-delta
for one and for two significant digits. The asserts check the numbers of the caption and of the text.
"""

import math

from _f2_11 import K95, PN_G, PN_UC, hist, ibar, law_curve, pendulum, pendulum_values, steps, tolerance

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = pendulum()
LAW = (PN_G - K95 * PN_UC, PN_G + K95 * PN_UC)
assert (f"{PN_G:.4f}", f"{PN_UC:.4f}", f"{LAW[0]:.4f}", f"{LAW[1]:.4f}") == ("9.8085", "0.0193", "9.7707", "9.8463")
assert (f"{S['mean']:.6f}", f"{S['sd']:.6f}") == ("9.808528", "0.019332")
assert (f"{S['sym'][0]:.6f}", f"{S['sym'][1]:.6f}") == ("9.771571", "9.845477")
assert (f"{S['sym'][0]:.4f}", f"{S['sym'][1]:.4f}") == ("9.7716", "9.8455")
assert max(abs(a - b) for a, b in zip(S["sym"], S["short"])) < 1e-5
D1, D2 = tolerance(PN_UC, 1), tolerance(PN_UC, 2)
assert (D1, D2) == (0.005, 0.0005)
ENDS = {}
for k in (4, 5, 6):
    s = pendulum(10 ** k)
    ENDS[k] = (s["sym"][0] - LAW[0], s["sym"][1] - LAW[1])
    assert all(abs(v) < D1 for v in ENDS[k])
assert all(abs(v) > D2 for k in (5, 6) for v in ENDS[k]) and abs(ENDS[4][0]) < D2 < abs(ENDS[4][1])


G = pendulum_values()
assert abs(float(G.mean()) - S["mean"]) < 1e-12
DENS = hist(G, 9.72, 9.90, 90)
TOP = 24.0
assert max(DENS) < 0.92 * TOP and 1 / (PN_UC * math.sqrt(2 * math.pi)) < 0.92 * TOP
assert ((G < 9.72) | (G >= 9.90)).sum() < 50

ALT = ("Two panels. (a) A histogram of g in m/s^2, from 9.72 to 9.90, drawn as a density from 0 to 24: a bell centred "
       "near 9.81 with a peak of about 21, and a bell curve over it that follows it closely. Under the plot, two "
       "horizontal bars of nearly the same length: law, from 9.7707 to 9.8463, and simulation, from 9.7716 to 9.8455. "
       "(b) The difference from the law's ends, from -0.006 to 0.006 m/s^2, against M = 10^4, 10^5 and 10^6, with a "
       "wide light band from -0.005 to 0.005 and a narrow darker band from -0.0005 to 0.0005. At each M a dot marks "
       "the lower end and a hollow dot the upper end: the lower ends lie at +0.0002, +0.0008 and +0.0009, the upper "
       "ends at -0.0006, -0.0007 and -0.0008. All lie inside the wide band; only the lower end at 10^4 lies inside the"
       " narrow one.")


@figure("f2-11-lab-pendulum", size=(FULL, 2.5), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def lab_pendulum(a, b):
    f = ph.Frame(a, (9.72, 9.90), (0, TOP), box=(0, 0, 2.3, 1.7))
    f.axes("g", "p(g)", "m/s^2", "s^2/m", xticks=(9.72, 9.78, 9.84, 9.90), yticks=(0, 10, 20), grid=False,
           over=0.1)
    steps(a, f, DENS, 9.72, 0.002)
    law_curve(f, PN_G, PN_UC, 9.72, 9.90)
    ibar(a, f, *LAW, 0, r"\text{law}")
    ibar(a, f, *S["sym"], 1, r"\text{simulation}")

    g = ph.Frame(b, (3.5, 6.5), (-0.006, 0.006), box=(0, 0, 1.6, 1.7))
    g.axes("M", r"\Delta", "", "m/s^2", xticks=(4, 5, 6), xticklabels=("10^4", "10^5", "10^6"),
           yticks=(-0.005, 0, 0.005), grid=False, over=0.1)
    for dl, k in ((D1, 0.85), (D2, 0.6)):
        b.polygon([g(3.5, -dl), g(6.5, -dl), g(6.5, dl), g(3.5, dl)], color="muted", width=style.CONSTR,
                  fill=tint("muted", k))
    b.segment(g(3.5, 0), g(6.5, 0), color="muted", width=style.CONSTR)
    for k, (lo, hi) in ENDS.items():
        g.point(k, lo, color="accent", r=2.0)
        g.point(k, hi, color="accent", r=2.0, hollow=True)
