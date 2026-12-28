"""R1, Chapter 9, fig:cld-compton. The share E'/E of its energy that a photon keeps after Compton scattering on a free
electron at rest, against the angle theta, by eq:cld-compton-energy:

    E'/E = 1 / (1 + (E / m c^2) (1 - cos theta)),   m c^2 = 510.999 keV [navas2024].

Three energies: molybdenum K-alpha X-rays of 17.4 keV (E'/E = 0.936 at 180 degrees), gamma rays of caesium 137 of
661.657 keV (0.279 at 180 degrees) and photons of 10 MeV (0.0249 at 180 degrees). The dotted vertical line marks 90
degrees, where 661.657 keV becomes 288.33 keV (ex:cld-compton-90).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ME = 510.99895                    # keV [navas2024]


def share(e, deg):
    return 1.0 / (1.0 + e / ME * (1.0 - math.cos(math.radians(deg))))


CURVES = [(17.4, "17.4 keV", "ink"), (661.657, "662 keV", "accent"), (10000.0, "10 MeV", "ink")]
assert round(661.657 * share(661.657, 90), 2) == 288.33
assert round(share(17.4, 180), 3) == 0.936 and round(share(661.657, 180), 3) == 0.279
assert round(share(10000.0, 180), 4) == 0.0249

ALT = ("A graph with the scattering angle across, from 0 to 180 degrees, and the share of its energy that the photon "
       "keeps up, from 0 to 1. Three curves start together at 1 for an angle of 0. The curve for 17.4 keV stays near "
       "the top and ends at 0.94 at 180 degrees. The curve for 662 keV falls to 0.44 at 90 degrees, marked by a dotted "
       "vertical line, and ends at 0.28. The curve for 10 MeV falls steeply, below 0.2 by 40 degrees, and ends near "
       "0.02.")


@figure("r1-09-compton", size=(FULL, 2.7), aspect="auto", alt=ALT)
def compton(c):
    f = ph.Frame(c, (0.0, 180.0), (0.0, 1.0), box=(0.0, 0.0, 4.2, 2.1))
    f.axes(r"\theta", r"E'/E", xunit=r"^\circ", xticks=[0, 30, 60, 90, 120, 150, 180],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], grid=False)
    c.path([f(90.0, 0.0), f(90.0, 1.0)], color="ink", width=style.CONSTR, dash="dotted")
    n = 180
    for e, name, col in CURVES:
        xs = [180.0 * i / n for i in range(n + 1)]
        f.curve((xs, [share(e, x) for x in xs]), color=col, dash="dashed" if e > 1000 else "solid")
        if e > 1000:                 # above the flat end, clear of the name of the axis
            c.text(f(165.0, share(e, 165.0)), name, pos="above", gap=4, color=col)
        else:
            c.text(f(180.0, share(e, 180.0)), name, pos="right", gap=4, color=col)
