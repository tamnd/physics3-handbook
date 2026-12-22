"""Q1, Chapter 1, fig:cri-spectra. The visible lines of hydrogen and mercury from the NIST ASD (data/Q1/nist-h-lines,
data/Q1/nist-hg-lines), wavelengths in air, 380 nm to 700 nm.

The height of a line is log10 of the relative intensity of the database, from 10^2 (no height) to the strongest
line of the strip. The program checks the lines that the alt text names.
"""

import math

from _q1_01 import intensity, rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H = [(float(r["obs_wl_nm"]), intensity(r["intensity"])) for r in rows("nist-h-lines", "h-lines")
     if r["series"] == "Balmer" and 380 <= float(r["obs_wl_nm"]) <= 700]
HG = [(float(r["obs_wl_air_nm"]), intensity(r["intensity"])) for r in rows("nist-hg-lines", "hg-lines")
      if 380 <= float(r["obs_wl_air_nm"]) <= 700]
assert [round(w) for w, _ in H][:4] == [656, 486, 434, 410] and len(H) == 7
assert {405, 408, 436, 546, 577, 579} <= {round(w) for w, _ in HG}

ALT = ("Two horizontal strips of line spectra against the wavelength from 380 nm to 700 nm. The upper strip, "
       "hydrogen, has lines at 656, 486, 434 and 410 nm and more lines crowding together towards 380 nm. The "
       "lower strip, mercury, has lines at 405, 408, 436, 546, 577 and 579 nm and a few weaker lines. The height"
       " of each line shows its relative intensity on a log scale.")


def strip(c, g, y0, lines, name):
    top = math.log10(max(i for _, i in lines))
    c.region([g(380, y0), g(700, y0), g(700, y0 + 1), g(380, y0 + 1)], color="ink", k=0.92)
    for w, i in lines:
        h = max(0.08, (math.log10(i) - 2) / (top - 2))
        c.segment(g(w, y0), g(w, y0 + h), color=wl_rgb(w), width=1.6)
    c.text(g(380, y0 + 0.5), name, pos="left")


@figure("q1-01-spectra", size=(FULL, 2.0), alt=ALT)
def spectra(c):
    g = ph.Frame(c, (380, 700), (0, 2.5), box=(0, 0, 10.0, 3.0))
    strip(c, g, 1.4, H, "hydrogen")
    strip(c, g, 0.2, HG, "mercury")
    c.path([g(380, 0), g(700, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for w in (400, 450, 500, 550, 600, 650, 700):
        c.tick(g(w, 0), (0, 1))
        c.label(g(w, 0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(700, 0) + (0.3, 0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
