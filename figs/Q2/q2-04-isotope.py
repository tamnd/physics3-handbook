"""Q2, Chapter 4, fig:qho-isotope. The bands of carbon monoxide with carbon 12 and carbon 13 at 300 K, by
_q2_04b.band.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04b import RHO, band  # noqa: E402

LIGHT, HEAVY = band(1.0), band(RHO)
assert (f"{LIGHT[0]:.1f}", f"{HEAVY[0]:.1f}") == ("2143.3", "2096.1")
ALT = ("Two panels with the absorption against the wave number from 1980 to 2260 per centimetre. Each shows a comb of "
       "thin upright lines that forms two hills with a gap between them. In panel a the gap lies at 2143, in panel b "
       "the whole comb lies farther to the left, with the gap at 2096. An arrow points into each gap.")


@figure("q2-04-isotope", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def isotope(a, b):
    for c, (first, lines), n in ((a, LIGHT, 12), (b, HEAVY, 13)):
        g = ph.Frame(c, (1980, 2260), (0, 1.35), box=(0, 0, 4.4, 3.2))
        g.axes(r"1/\lambda", "", r"\mathrm{cm}^{-1}", "", xticks=[2000, 2100, 2200], yticks=[], over=(0.12, 0.0))
        for nu, s in lines:
            c.segment(g(nu, 0), g(nu, s), color="accent", width=style.CTRL)
        c.arrow(g(first, 1.12), g(first, 0.04), color="ink", width=style.VECTOR)
        c.text(g(first, 1.12), rf"${first:.0f}\,\mathrm{{cm}}^{{-1}}$", pos="above", size="footnotesize")
        c.caption = rf"$^{{{n}}}\mathrm{{CO}}$"
