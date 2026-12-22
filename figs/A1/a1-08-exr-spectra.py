"""A1, Chapter 8, exercises. Four spectra of main-sequence stars, numbered 1 to 4, for the reader to put in order of
temperature and to give a class. They are drawn as fig:hrd-class-spectra is, with the same model of the line
strengths, at the temperatures of Pecaut and Mamajek (2013) for K0 V (star 1), A2 V (star 2), O7 V (star 3) and
M4 V (star 4).

The program checks what the solution reads from the strips: star 3 alone shows He II, star 2 has the darkest Balmer
lines, star 1 has the K line of Ca II above half its peak with the Balmer lines below half theirs, and star 4 has
Ca I stronger than Ca II.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_05 as s
import _a1_08 as t

STARS = ["K0V", "A2V", "O7V", "M4V"]
TEMPS = {k: t.dwarf(k)["teff"] for k in STARS}
S = {k: {n: t.strength(n, TEMPS[k]) for n in t.DRAWN} for k in STARS}
assert [k for k in STARS if S[k]["He II"] > 0.05] == ["O7V"]
assert max(STARS, key=lambda k: S[k]["H"]) == "A2V"
assert S["K0V"]["Ca II"] > 0.5 and S["K0V"]["H"] < 0.5
assert S["M4V"]["Ca I"] > S["M4V"]["Ca II"]

ALT = ("Four rainbow strips from violet at 380 nanometres to red at 700 nanometres, numbered 1 to 4 from top to "
       "bottom, with dark lines and no names. Strip 1 has two dark calcium lines near 395 nanometres and weak "
       "hydrogen lines. Strip 2 has four dark hydrogen lines at 410, 434, 486 and 656 nanometres. Strip 3 has weak "
       "hydrogen lines and helium lines near 447 and 469 nanometres. Strip 4 has a dark line at 423 nanometres, "
       "weaker calcium lines near 395 nanometres and almost no hydrogen.")


@figure("a1-08-exr-spectra", size=(FULL, 2.2), aspect="auto", alt=ALT)
def exr_spectra(c):
    f = ph.Frame(c, (380.0, 700.0), (0.0, 4.0), box=(0.8, 0.0, 9.4, 3.2))
    for k, key in enumerate(STARS):
        y0 = 4.0 - (k + 1) + 0.18
        y1 = y0 + 0.64
        s.colour_strip(c, f, y0, y1, lo=380.0, hi=700.0)
        lines = []
        for name, waves in t.DRAWN.items():
            v = S[key][name]
            if v > 0.05:
                lines += [(w, v) for w in waves]
        s.dark_lines(c, f, y0, y1, lines, width=1.1)
        c.text(f(380.0, (y0 + y1) / 2), str(k + 1), pos="left", gap=5)
    s.nm_axis(c, f, 0.0, [400, 450, 500, 550, 600, 650, 700], lo=380.0, hi=700.0)
