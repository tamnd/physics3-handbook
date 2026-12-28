"""B1, Chapter 12, fig:saf-power, Section 5 (speed and risk). The power model of eq:saf-power, N2 / N1 = (v2 / v1)^k,
for the number of people killed, with the exponents of Elvik (2009, Table S1): k = 4.3 for all roads, with the range
3.7 to 4.9 of 95 percent confidence as a band, and k = 3.0 for urban and residential roads (range -0.5 to 6.5, wider
than the plot). The dot is the cut of the mean speed by 10 percent of the text, 0.9^4.3 = 0.64."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

K_ALL, K_LO, K_HI = 4.3, 3.7, 4.9
K_URBAN = 3.0
CUT = 0.9
assert round(CUT ** K_ALL, 2) == 0.64 and round(CUT ** K_HI, 2) == 0.60 and round(CUT ** K_LO, 2) == 0.68

ALT = ("A graph of the ratio of the deaths after and before, 0 to 2.5, against the ratio of the mean speeds after and "
       "before, 0.8 to 1.2. A solid curve labelled k = 4.3 rises through 1 at a ratio of 1, steeper to the right, from "
       "about 0.38 at 0.8 to 2.2 at 1.2, inside a shaded band that is narrow near 1 and widens at both ends. A dashed "
       "curve labelled k = 3.0 is flatter, from about 0.51 to 1.7. A dot on the solid curve at 0.9 is labelled 0.64, "
       "with dotted lines from it to both axes.")


@figure("b1-12-power", size=(4.0, 2.4), aspect="auto", alt=ALT)
def power(c):
    ph.plot_frame(c, 0.8, 1.2, 0, 2.5, x="v_2/v_1", y="N_2/N_1", xticks=[0.8, 0.9, 1.0, 1.1, 1.2],
                  yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5], grid=False)
    r = np.linspace(0.8, 1.2, 161)
    lo, hi = np.minimum(r ** K_LO, r ** K_HI), np.maximum(r ** K_LO, r ** K_HI)
    c.region(list(zip(r, lo)) + list(zip(r[::-1], hi[::-1])), color="accent", k=0.8)
    c.curve(np.stack([r, r ** K_ALL], axis=1), color="accent")
    c.curve(np.stack([r, r ** K_URBAN], axis=1), color="ink", dash="dashed")
    y = CUT ** K_ALL
    c.segment((CUT, 0), (CUT, y), color="muted", width=0.5, dash="dotted")
    c.segment((0.8, y), (CUT, y), color="muted", width=0.5, dash="dotted")
    c.point((CUT, y), r=1.8)
    c.label((CUT, y), "0.64", pos="below right")
    c.label((1.07, 1.07 ** K_HI), "k = 4.3", pos="above left")
    c.label((1.17, 1.17 ** K_URBAN), "k = 3.0", pos="below right")
