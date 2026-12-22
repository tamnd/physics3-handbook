"""A1, Chapter 8, fig:hrd-class-spectra. A sketch of the visible spectra of seven main-sequence stars, one per class,
at the temperatures of Pecaut and Mamajek (2013) for O5 V, B2 V, A0 V, F5 V, G2 V, K5 V and M2 V. Each strip is the
rainbow from 380 to 700 nm with dark lines. The lines follow the model of fig:hrd-line-strength, the fraction of the
atoms in the lower level of the line, scaled to its peak over all temperatures; the width of a stroke grows with the
logarithm of that fraction (darkness of _a1_08: 1 at the peak, 0.5 at a hundredth of it), and a line below a
darkness of 0.15 is left out. Five kinds of line are drawn: the Balmer lines of hydrogen (656.3, 486.1, 434.0,
410.2 nm), He I (447.1, 402.6, 587.6 nm, from data/A1/nist-lines), He II (468.6 nm), Ca II (393.4 and 396.8 nm, the
K and H lines) and Ca I (422.7 nm).

Real spectra hold thousands of lines more, of iron and other metals, and the spectra of K and M stars hold broad
bands of molecules such as TiO, which the model leaves out. The brightness of the strip does not follow the
temperature: each strip is drawn at full colour.

The program checks the pattern of the text: the Balmer lines darkest at A0 and absent at K5 and M2, He I drawn only
at B2, He II only at O5, the K line of Ca II dark (above 0.9) at F5, G2 and K5, and Ca I darkest at M2.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_05 as s
import _a1_08 as t

STARS = ["O5V", "B2V", "A0V", "F5V", "G2V", "K5V", "M2V"]
HE_I = {round(w, 1) for w, _ in s.element_lines("He I")}
assert {447.1, 402.6, 587.6} <= HE_I
TEMPS = {k: t.dwarf(k)["teff"] for k in STARS}
D = {k: {n: t.darkness(n, TEMPS[k]) for n in t.DRAWN} for k in STARS}
FLOOR = 0.15
assert max(STARS, key=lambda k: D[k]["H"]) == "A0V"
assert [k for k in STARS if D[k]["H"] > FLOOR] == ["O5V", "B2V", "A0V", "F5V", "G2V"]
assert [k for k in STARS if D[k]["He I"] > FLOOR] == ["B2V"]
assert [k for k in STARS if D[k]["He II"] > FLOOR] == ["O5V"]
assert all(D[k]["Ca II"] > 0.9 for k in ("F5V", "G2V", "K5V"))
assert max(STARS, key=lambda k: D[k]["Ca I"]) == "M2V"

ALT = ("Seven rainbow strips from violet at 380 nanometres on the left to red at 700 nanometres on the right, one "
       "above the other, labelled O5, B2, A0, F5, G2, K5 and M2 from top to bottom with their temperatures. Dark "
       "lines cross the strips, wider for a stronger line. The four hydrogen lines at 410, 434, 486 and 656 "
       "nanometres are thin at O5, wider at B2, widest at A0, thinner at F5 and G2, and absent at K5 and M2. A "
       "line of ionized helium at 469 nanometres shows only at O5, and three lines of neutral helium only at B2. "
       "The two calcium lines near 395 nanometres are thin at A0, wide at F5, G2 and K5, and thinner at M2. A "
       "line of neutral calcium at 423 nanometres appears at F5 and is widest at M2.")

LOW = ((395.1, "Ca II"), (434.0, "H"), (468.6, "He II"), (587.6, "He I"), (656.3, "H"))
HIGH = ((422.7, "Ca I"), (447.1, "He I"), (486.1, "H"))


@figure("a1-08-class-spectra", size=(FULL, 3.4), aspect="auto", alt=ALT)
def class_spectra(c):
    f = ph.Frame(c, (380.0, 700.0), (0.0, 7.4), box=(1.6, 0.0, 8.6, 5.2))
    for k, key in enumerate(STARS):
        y0 = 7.0 - (k + 1) + 0.18
        y1 = y0 + 0.64
        s.colour_strip(c, f, y0, y1, lo=380.0, hi=700.0)
        t.spectrum_lines(c, f, y0, y1, TEMPS[key], floor=FLOOR)
        temp = TEMPS[key]
        c.label(f(380.0, (y0 + y1) / 2), rf"\mathrm{{{key[:-1]}}}\quad {temp:,}\ \mathrm{{K}}".replace(",", r"\,"),
                pos="left", gap=5, size="footnotesize")
    s.nm_axis(c, f, 0.0, [400, 450, 500, 550, 600, 650, 700], lo=380.0, hi=700.0)
    for row, y in ((LOW, 6.86), (HIGH, 7.28)):
        for w, name in row:
            c.label(f(w, y), name, pos="above", gap=1.0, size="footnotesize", math=False)
