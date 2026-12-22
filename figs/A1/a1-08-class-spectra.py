"""A1, Chapter 8, fig:hrd-class-spectra. A sketch of the visible spectra of seven main-sequence stars, one per class,
at the temperatures of Pecaut and Mamajek (2013) for O5 V, B2 V, A0 V, F5 V, G2 V, K5 V and M2 V. Each strip is the
rainbow from 380 to 700 nm with dark lines; the darkness of a line follows the model of fig:hrd-line-strength, the
fraction of the atoms in the lower level of the line, scaled to its peak over all temperatures. Five kinds of line
are drawn: the Balmer lines of hydrogen (656.3, 486.1, 434.0, 410.2 nm), He I (447.1, 402.6, 587.6 nm, from
data/A1/nist-lines), He II (468.6 nm), Ca II (393.4 and 396.8 nm, the K and H lines) and Ca I (422.7 nm).
A line weaker than a twentieth of its peak is left out.

Real spectra hold thousands of lines more, of iron and other metals, and the spectra of K and M stars hold broad
bands of molecules such as TiO, which the model leaves out. The brightness of the strip does not follow the
temperature: each strip is drawn at full colour.

The program checks the pattern of the text: the Balmer lines darkest at A0, He I present only at O and B, He II only
at O, and the K line of Ca II strong (above half its peak) at F, G and K.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_05 as s
import _a1_08 as t

STARS = ["O5V", "B2V", "A0V", "F5V", "G2V", "K5V", "M2V"]
HE_I = {round(w, 1) for w, _ in s.element_lines("He I")}
assert {447.1, 402.6, 587.6} <= HE_I
TEMPS = {k: t.dwarf(k)["teff"] for k in STARS}
assert max(STARS, key=lambda k: t.strength("H", TEMPS[k])) == "A0V"
assert [k for k in STARS if t.strength("He I", TEMPS[k]) > 0.05] in (["O5V", "B2V"], ["B2V"])
assert [k for k in STARS if t.strength("He II", TEMPS[k]) > 0.05] == ["O5V"]
assert all(t.strength("Ca II", TEMPS[k]) > 0.5 for k in ("F5V", "G2V", "K5V"))

ALT = ("Seven rainbow strips from violet at 380 nanometres on the left to red at 700 nanometres on the right, one "
       "above the other, labelled O5, B2, A0, F5, G2, K5 and M2 from top to bottom with their temperatures. Dark "
       "lines cross the strips. The four hydrogen lines at 410, 434, 486 and 656 nanometres are faint at O5, "
       "darker at B2, darkest at A0, and fade through F5 and G2 to nearly nothing at M2. Helium lines show only at "
       "O5 and B2. The two calcium lines near 395 nanometres are missing at O5 to A0, dark at F5, G2 and K5, and "
       "weaker at M2, where a dark line of neutral calcium at 423 nanometres is strongest.")


@figure("a1-08-class-spectra", size=(FULL, 3.3), aspect="auto", alt=ALT)
def class_spectra(c):
    f = ph.Frame(c, (380.0, 700.0), (0.0, 7.0), box=(1.6, 0.0, 8.6, 5.0))
    for k, key in enumerate(STARS):
        y0 = 7.0 - (k + 1) + 0.18
        y1 = y0 + 0.64
        s.colour_strip(c, f, y0, y1, lo=380.0, hi=700.0)
        lines = []
        for name, waves in t.DRAWN.items():
            v = t.strength(name, TEMPS[key])
            if v > 0.05:
                lines += [(w, v) for w in waves]
        s.dark_lines(c, f, y0, y1, lines, width=1.1)
        temp = TEMPS[key]
        c.label(f(380.0, (y0 + y1) / 2), rf"\mathrm{{{key[:-1]}}}\quad {temp:,}\ \mathrm{{K}}".replace(",", r"\,"),
                pos="left", gap=5, size="footnotesize")
    s.nm_axis(c, f, 0.0, [400, 450, 500, 550, 600, 650, 700], lo=380.0, hi=700.0)
    for w, name in ((393.4, "Ca II"), (434.0, "H"), (447.1, "He I"), (486.1, "H"), (656.3, "H")):
        c.label(f(w, 7.0), name, pos="above", gap=1.5, size="footnotesize", math=False)
