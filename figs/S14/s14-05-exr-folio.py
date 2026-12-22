"""S14, Chapter 5, fig:tdm-exr-folio (exr:tdm-folio-root). Galileo's folio 116v as read by Drake 1973
(data/M1/galileo-folio-116v, through _s14_05b): the landing distance d in punti against the square root of the start
height h in punti, for the five rows (h = 300, 600, 800, 828, 1000; d = 800, 1172, 1328, 1340, 1500). No line: the
reader draws the line through the origin.
"""

import math

from _s14_05b import FOLIO_D, FOLIO_H

from phb.figlib import figure
from phb.figlib import physics as ph

ROOTS = [math.sqrt(h) for h in FOLIO_H]
assert [f"{r:.1f}" for r in ROOTS] == ["17.3", "24.5", "28.3", "28.8", "31.6"], ROOTS

ALT = ("A graph of the landing distance d in punti, from 0 to 1600, against the square root of h, from 0 to 35, "
       "with a grid. Five points at the square root of h = 17.3, 24.5, 28.3, 28.8 and 31.6 and d = 800, 1172, "
       "1328, 1340 and 1500. The two points near 28 nearly touch. No line is drawn.")


@figure("s14-05-exr-folio", size=(4.4, 2.5), aspect="auto", alt=ALT)
def exr_folio(c):
    f = ph.Frame(c, (0, 35), (0, 1600))
    f.axes(r"\sqrt{h}", "d", r"\sqrt{\text{punti}}", r"\text{punti}", xticks=[5 * k for k in range(8)],
           yticks=[200 * k for k in range(9)], yticklabels=[f"{200 * k}" if k % 2 == 0 else "" for k in range(9)],
           over=(1.5, 70))
    f.errorbars(ROOTS, FOLIO_D, r=2.2)
