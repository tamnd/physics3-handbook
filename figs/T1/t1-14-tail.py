"""T1, Chapter 14, fig:stt-tail. Who can leave the Moon, and the fraction of the molecules above a speed.

(a) eq:stt-maxwell-boltzmann for hydrogen and nitrogen at 390 K [@williams2017moon] with the escape speed 2.38 km/s.
(b) eq:stt-tail. The dots: hydrogen and nitrogen on the Moon, and atoms of hydrogen at 1000 K with 11.2 km/s, the escape
speed of the Earth. Asserted: the ratios 1.33, 4.95 and 2.76 and their fractions.
"""

import math

from _t1_14 import faster, mb, vp

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H2, N2 = vp(390, 2.016), vp(390, 28.0134)
U = {"H2": 2380 / H2, "N2": 2380 / N2, "H": 11200 / vp(1000, 1.008)}
assert [round(u, 2) for u in U.values()] == [1.33, 4.95, 2.76]
assert round(faster(U["H2"]), 2) == 0.32 and round(faster(U["H"]), 4) == 0.0016 and 1.3e-10 < faster(U["N2"]) < 1.4e-10

ALT = ("(a) The distributions of the speeds of nitrogen and hydrogen at 390 kelvins, from 0 to 5 kilometres per "
       "second. Nitrogen has a tall narrow hill near 0.5. Hydrogen has a low wide hill near 1.8. A dashed line at "
       "2.38 marks the escape speed of the Moon, and about a third of the area of hydrogen, shaded, lies to its "
       "right. (b) The fraction of the molecules above a speed, on a scale of powers of ten from 1 to ten to the "
       "minus 11, against the speed in units of the most likely speed from 0 to 5. The curve falls ever more "
       "steeply. Dots mark hydrogen on the Moon at 1.33, atoms of hydrogen above the Earth at 2.76 and nitrogen on "
       "the Moon at 4.95.")


@figure("t1-14-tail", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def tail(a, b):
    f = ph.Frame(a, (0, 5), (0, 1.9), box=(0, 0, 2.1, 2.0))
    f.axes("v", "f", "km/s", "s/km", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1, 1.5], over=0.12)

    def d(v, p):
        return 1000 * mb(1000 * v / p) / p
    vs = [2.38 + 2.62 * k / 60 for k in range(61)]
    a.path([f(2.38, 0)] + [f(v, d(v, H2)) for v in vs] + [f(5, 0)], color=None, fill=tint("series2", 0.6), closed=True)
    f.curve(lambda v: d(v, N2), 0, 5, color="series1")
    f.curve(lambda v: d(v, H2), 0, 5, color="series2")
    a.path([f(2.38, 0), f(2.38, 1.5)], color="ink", width=style.CTRL, dash="dashed")
    a.text(f(2.38, 1.5), "escape speed", pos="above right", gap=1)
    a.label(f(0.62, 1.6), r"\mathrm{N_2}", pos="right", gap=4, color="series1")
    a.label(f(2.75, d(2.75, H2)), r"\mathrm{H_2}", pos="above right", gap=2, color="series2")
    a.caption = "at noon on the Moon"
    g = ph.Frame(b, (0, 5.2), (-11, 0.4), box=(0, 0, 2.1, 2.0))
    g.axes(r"v/v_\mathrm{p}", "F", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.12)
    g.curve(lambda u: math.log10(faster(u)), 0, 5.12, color="ink")
    for key, lab, col, pos in (("H2", r"\mathrm{H_2}", "series2", "above right"),
                               ("H", r"\mathrm{H}", "series4", "above right"),
                               ("N2", r"\mathrm{N_2}", "series1", "left")):
        b.point(g(U[key], math.log10(faster(U[key]))), color=col, r=2.3)
        b.label(g(U[key], math.log10(faster(U[key]))), lab, pos=pos, gap=4, color=col)
    b.caption = "the fraction above a speed"
