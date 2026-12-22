"""A1, Chapter 4, fig:tel-passbands. The transmission of the U, B, V, R and I bands of Bessell (1990) and of the G band
of Gaia DR3 (Riello et al. 2021) against the wavelength, from data/A1/passbands (the SVO Filter Profile Service).

Each Bessell curve is scaled by the SVO to a peak of 1; the G curve is the response of Gaia, with a peak of 0.72. The
program checks the numbers of the text: V is about 510 to 580 nm at half its peak, with its pivot at 548 nm, and G is
about 400 to 860 nm at half its peak.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

PB = t.passbands()
BD = t.bands()
COL = {"U": "series1", "B": "series2", "V": "series3", "R": "series4", "I": "series5"}


def half_width(band):
    w, tr = PB[band]
    top = max(tr)
    inside = [x for x, y in zip(w, tr) if y >= 0.5 * top]
    return min(inside), max(inside)


assert set(PB) == {"U", "B", "V", "R", "I", "G"}
assert half_width("V") == (510.0, 580.0) and round(BD["V"]["pivot_nm"]) == 548
lo, hi = half_width("G")
assert abs(lo - 400) < 5 and abs(hi - 860) < 5 and round(max(PB["G"][1]), 2) == 0.72

ALT = ("A graph of the transmission, from 0 to 1, against the wavelength from 300 to 1100 nanometres. Five narrow "
       "humps, each with a peak of 1, follow from left to right: U near 360 nanometres, B near 440, V near 550, R "
       "near 650 and I near 800; neighbouring humps overlap a little. A dashed curve, G, is much wider, from about "
       "400 to 860 nanometres at half its peak of 0.72.")


@figure("a1-04-passbands", size=(FULL, 2.5), aspect="auto", alt=ALT)
def passbands(c):
    f = ph.Frame(c, (300, 1100), (0, 1.1))
    f.axes(r"\lambda", "T", "nm", "", xticks=[300, 400, 500, 600, 700, 800, 900, 1000, 1100],
           yticks=[0, 0.5, 1.0])
    w, tr = PB["G"]
    c.curve(f.pts(w, tr), color="ink", width=style.VECTOR, dash="dashed")
    for b, col in COL.items():
        w, tr = PB[b]
        c.curve(f.pts(w, tr), color=col)
        top = max(range(len(tr)), key=lambda i: tr[i])
        c.label(f(w[top], tr[top]), rf"\mathrm{{{b}}}", pos="above", gap=2, color=col)
    c.label(f(960, 0.43), r"\mathrm{G}", pos="above right", gap=2)
