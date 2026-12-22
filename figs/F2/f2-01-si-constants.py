"""F2, Chapter 1, fig:msr-si-constants. The seven defining constants of the SI and the seven base units.

An arrow from a constant to a unit means that the definition of the unit uses the constant, as in the SI Brochure
(BIPM 2019, section 2.3.1): the second uses Delta nu_Cs; the metre c and Delta nu_Cs; the kilogram h, c and Delta nu_Cs;
the ampere e and Delta nu_Cs; the kelvin k_B, h and Delta nu_Cs; the mole N_A; the candela K_cd, h and Delta nu_Cs.
The arrow from the constant that fixes the unit (the last column of the table of section 3) is in the accent, the
others in grey. The program checks that each unit has its fixing constant, and the three cases of the caption.
"""

from phb.figlib import FULL, figure, style

CONSTANTS = [("dnu", r"\Delta\nu_\mathrm{Cs}"), ("c", "c"), ("h", "h"), ("e", "e"), ("k", r"k_\mathrm{B}"),
             ("NA", r"N_\mathrm{A}"), ("Kcd", r"K_\mathrm{cd}")]
UNITS = [("s", "second", "dnu", ["dnu"]), ("m", "metre", "c", ["c", "dnu"]), ("kg", "kilogram", "h", ["h", "c", "dnu"]),
         ("A", "ampere", "e", ["e", "dnu"]), ("K", "kelvin", "k", ["k", "h", "dnu"]), ("mol", "mole", "NA", ["NA"]),
         ("cd", "candela", "Kcd", ["Kcd", "h", "dnu"])]
USES = {u: set(deps) for u, _, _, deps in UNITS}
assert all(fix in deps for _, _, fix, deps in UNITS)
assert USES["s"] == {"dnu"} and USES["m"] == {"c", "dnu"} and USES["kg"] == {"h", "c", "dnu"}

DX, YT, YB, BW, BH = 0.72, 1.45, 0.0, 0.56, 0.3

ALT = ("Two rows of seven boxes joined by arrows. The top row holds the constants Delta nu Cs, c, h, e, k B, N A and "
       "K cd; the bottom row the units s, m, kg, A, K, mol and cd, with their names second, metre, kilogram, ampere, "
       "kelvin, mole and candela below. Arrows run from Delta nu Cs to every unit but the mole; from c to the metre "
       "and the kilogram; from h to the kilogram, the kelvin and the candela; from e to the ampere; from k B to the "
       "kelvin; from N A to the mole; and from K cd to the candela. The arrow from the constant that fixes each unit "
       "is in colour, the others are grey.")


def box(c, x, y, text, names):
    c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.06, color="ink", width=style.VECTOR)
    c.label((x, y), text, pos="center")


@figure("f2-01-si-constants", size=(FULL, 2.2), alt=ALT)
def si_constants(c):
    xc = {key: i * DX for i, (key, _) in enumerate(CONSTANTS)}
    for key, tex in CONSTANTS:
        box(c, xc[key], YT, tex, None)
    c.text((-0.45, YT), "constants", pos="left")
    c.text((-0.45, YB), "units", pos="left")
    for j, (sym, name, fix, deps) in enumerate(UNITS):
        x = j * DX
        box(c, x, YB, f"\\mathrm{{{sym}}}", None)
        c.text((x, YB - BH / 2 - 0.04), name, pos="below")
        n = len(deps)
        for i, k in enumerate(sorted(deps, key=lambda d: xc[d])):
            xe = x + (i - (n - 1) / 2) * 0.12
            c.arrow((xc[k], YT - BH / 2), (xe, YB + BH / 2 + 0.01), color="accent" if k == fix else "muted",
                    width=style.VECTOR if k == fix else style.CTRL)
