"""R1, Chapter 4, fig:lrt-fizeau-shift, ex:lrt-fizeau-lab and the moving figure lrt-fizeau. Fizeau's double shift
of the fringes against the speed of the water (eq:lrt-fizeau-shift; data/R1/fizeau-1851).

The shift grows in proportion to the speed w, so each prediction is a line through zero that ends at the value
of Fizeau's paper at 7.059 m/s: 0 for an ether at rest, 0.40 for the drag of Fresnel and of relativity, 0.92 for
the full drag. The observation, 0.46 at 7.059 m/s, is a small open dot with the bar 0.45 to 0.47 from the last
printed digit. The bar is only 2.7 pt long, so its caps are 8 pt wide and the dot is smaller than the bar.
"""

from _r1_04b import BAR, SHIFTS, W_FIZEAU

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the double shift of the fringes, from 0 to 1 fringe, against the speed of the water, from 0 "
       "to 8 metres per second. Three straight lines start at the origin. The line of the full drag reaches 0.92 "
       "fringe at 7.059 metres per second. The line of the drag of Fresnel and of relativity reaches 0.40. The "
       "line of an ether at rest stays at 0. Fizeau's observation, 0.46 fringe at 7.059 metres per second, is a "
       "small open dot between two wide caps at 0.45 and 0.47, a little above the line of Fresnel and far from "
       "the other two.")


@figure("r1-04-fizeau-shift", size=(FULL, 2.4), alt=ALT)
def fizeau_shift(c):
    f = ph.Frame(c, (0, 8), (0, 1), box=(0, 0, 3.6, 1.9))
    f.axes(r"w", r"\Delta N", xunit=r"m/s", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
    for key, color, dash in (("full", "ink", "dashed"), ("fresnel", "accent", None), ("rest", "ink", "dashed")):
        slope = SHIFTS[key] / W_FIZEAU
        f.curve(lambda w, s=slope: s * w, 0, 8, color=color, width=style.CURVE, dash=dash)
    f.errorbars([W_FIZEAU], [SHIFTS["observed"]], yerr=[(BAR[1] - BAR[0]) / 2], color="ink",
                r=0.9, hollow=True, cap=8.0)
    c.label(f(W_FIZEAU, SHIFTS["observed"]), "0.46", pos="above left", gap=4)
    c.label(f(W_FIZEAU, SHIFTS["full"]), "0.92", pos="above left", gap=3)
    c.label(f(W_FIZEAU, SHIFTS["fresnel"]), "0.40", pos="below right", color="accent", gap=3)
    c.text(f(4.0, 4.0 * SHIFTS["full"] / W_FIZEAU), "full drag", pos="above left", gap=4)
    c.text(f(4.0, 4.0 * SHIFTS["fresnel"] / W_FIZEAU), "Fresnel", pos="above left", color="accent", gap=4)
    c.text(f(4.0, 0.0), "ether at rest", pos="above", gap=4)
