"""A1, Chapter 8, exercises. Four spectra of main-sequence stars, numbered 1 to 4, for the reader to put in order of
temperature and to give a class. They are drawn as fig:hrd-class-spectra is, with the same model of the line
strengths and the same width of the strokes, at the temperatures of Pecaut and Mamajek (2013) for K0 V (star 1),
A2 V (star 2), O7 V (star 3) and M4 V (star 4).

The program checks what the solution reads from the strips: star 3 alone shows He II (and He I), star 2 has the
widest Balmer lines, star 1 has wide Ca II lines and no Balmer lines, and star 4 has Ca I wider than Ca II and no
Balmer lines.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_05 as s
import _a1_08 as t

STARS = ["K0V", "A2V", "O7V", "M4V"]
TEMPS = {k: t.dwarf(k)["teff"] for k in STARS}
D = {k: {n: t.darkness(n, TEMPS[k]) for n in t.DRAWN} for k in STARS}
FLOOR = 0.15
assert [k for k in STARS if D[k]["He II"] > FLOOR] == ["O7V"]
assert [k for k in STARS if D[k]["He I"] > FLOOR] == ["O7V"]
assert max(STARS, key=lambda k: D[k]["H"]) == "A2V" and D["A2V"]["H"] > 0.9
assert D["K0V"]["Ca II"] > 0.9 and D["K0V"]["H"] < FLOOR and D["K0V"]["Ca I"] > 0.5
assert D["M4V"]["Ca I"] > D["M4V"]["Ca II"] > FLOOR and D["M4V"]["H"] < FLOOR
assert 0.25 < D["O7V"]["H"] < 0.5 and D["A2V"]["Ca II"] > 0.8

ALT = ("Four rainbow strips from violet at 380 nanometres to red at 700 nanometres, numbered 1 to 4 from top to "
       "bottom, with dark lines and no names. Strip 1 has two wide calcium lines near 395 nanometres, a "
       "line at 423 nanometres and no hydrogen lines. Strip 2 has four wide hydrogen lines at 410, 434, 486 and 656 "
       "nanometres and the two calcium lines near 395 nanometres. Strip 3 has thin hydrogen and helium lines and a "
       "wide helium line at 469 nanometres. Strip 4 has a wide line at 423 nanometres, thin calcium lines near 395 "
       "nanometres and no hydrogen lines.")


@figure("a1-08-exr-spectra", size=(FULL, 2.2), aspect="auto", alt=ALT)
def exr_spectra(c):
    f = ph.Frame(c, (380.0, 700.0), (0.0, 4.0), box=(0.8, 0.0, 9.4, 3.2))
    for k, key in enumerate(STARS):
        y0 = 4.0 - (k + 1) + 0.18
        y1 = y0 + 0.64
        s.colour_strip(c, f, y0, y1, lo=380.0, hi=700.0)
        t.spectrum_lines(c, f, y0, y1, TEMPS[key], floor=FLOOR)
        c.text(f(380.0, (y0 + y1) / 2), str(k + 1), pos="left", gap=5)
    s.nm_axis(c, f, 0.0, [400, 450, 500, 550, 600, 650, 700], lo=380.0, hi=700.0)
