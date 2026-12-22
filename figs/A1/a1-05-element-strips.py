"""A1, Chapter 5, fig:spc-element-strips. The visible lines of four elements from the NIST ASD, wavelengths in air,
380 nm to 700 nm: hydrogen (data/Q1/nist-h-lines, the Balmer lines), helium, sodium (data/A1/nist-lines) and mercury
(data/Q1/nist-hg-lines). The strips of helium and sodium hold the lines that the data set keeps, the strongest ones.

The height of a line is a log scale of the relative intensity of NIST within its own strip: the strongest line of a
strip fills it, a line 100 times weaker fills a third of it, and no line is shorter than that. The intensities of
two strips cannot be compared.
"""

import math

from _a1_05 import element_lines, h_lines, hg_lines, strength
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STRIPS = [("hydrogen", [(r["obs_wl_nm"], strength(r["intensity"])) for r in h_lines("Balmer")
                        if 380 <= r["obs_wl_nm"] <= 700]),
          ("helium", element_lines("He I")),
          ("sodium", element_lines("Na I")),
          ("mercury", hg_lines())]
NAMES = [n for n, _ in STRIPS]
assert [round(w) for w, _ in STRIPS[0][1]][:4] == [656, 486, 434, 410]
assert [round(w, 1) for w, _ in STRIPS[1][1]] == [388.9, 402.6, 447.1, 501.6, 587.6, 667.8]
assert [round(w, 1) for w, _ in STRIPS[2][1]] == [589.0, 589.6]
assert {405, 408, 436, 546, 577, 579} <= {round(w) for w, _ in STRIPS[3][1]}

ALT = ("Four horizontal strips of bright lines against the wavelength from 380 nm to 700 nm, one for each element. "
       "Hydrogen: lines at 656, 486, 434 and 410 nm and a few more near 390 nm. Helium: lines at 389, 403, 447, "
       "502, 588 and 668 nm. Sodium: a pair of lines close together at 589 nm. Mercury: lines at 405, 408, 436, 546, "
       "577 and 579 nm and a few weaker ones. No two strips have the same pattern.")


def height(i: float, top: float) -> float:
    return max(1 / 3, 1 - (math.log10(top) - math.log10(i)) / 3)


@figure("a1-05-element-strips", size=(FULL, 2.4), alt=ALT)
def element_strips(c):
    g = ph.Frame(c, (380, 700), (0, 1), box=(1.5, 0, 9.8, 1))
    for k, (name, lines) in enumerate(STRIPS):
        y0 = 0.35 + 1.1 * (len(STRIPS) - 1 - k)
        c.region([g(380, 0) + (0, y0), g(700, 0) + (0, y0), g(700, 0) + (0, y0 + 0.8), g(380, 0) + (0, y0 + 0.8)],
                 color="ink", k=0.92)
        top = max(i for _, i in lines)
        for w, i in lines:
            c.segment(g(w, 0) + (0, y0), g(w, 0) + (0, y0 + 0.8 * height(i, top)), color=wl_colour(w), width=1.6)
        c.text(g(380, 0) + (0, y0 + 0.4), name, pos="left", gap=4)
    c.path([g(380, 0), g(700, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in (400, 450, 500, 550, 600, 650, 700):
        c.tick(g(w, 0), (0, 1))
        c.label(g(w, 0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(700, 0) + (0.25, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
