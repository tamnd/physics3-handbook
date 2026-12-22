"""F1, Chapter 3, fig:dim-si-constants. The seven defining constants of the 2019 SI in rows and the seven base units
in columns. A dot marks each constant whose fixed value enters the definition of a unit, as the SI Brochure writes
each unit in terms of the constants: the second from the caesium frequency only, the metre from it and c, the
kilogram from it, c and h, the ampere from it and e, the kelvin from it, h and k_B, the mole from N_A only and the
candela from the caesium frequency, h and K_cd. The dot of the constant that fixes a unit first is in the accent.
"""

from phb.figlib import FULL, figure, style

CONSTS = [r"\Delta\nu_\mathrm{Cs}", "c", "h", "e", r"k_\mathrm{B}", r"N_\mathrm{A}", r"K_\mathrm{cd}"]
UNITS = ["s", "m", "kg", "A", "K", "mol", "cd"]
USES = {"s": {0}, "m": {0, 1}, "kg": {0, 1, 2}, "A": {0, 3}, "K": {0, 2, 4}, "mol": {5}, "cd": {0, 2, 6}}
assert sum(len(v) for v in USES.values()) == 15

DX, DY, X0, Y0 = 0.5, 0.28, 1.6, 0.0

ALT = ("A grid of seven rows and seven columns. The rows are the constants Delta nu sub Cs, c, h, e, k sub B, N sub A "
       "and K sub cd; the columns are the units s, m, kg, A, K, mol and cd. Dots mark the constants used by each "
       "unit. The column s has one dot, at Delta nu. The column m has dots at Delta nu and c; kg at Delta nu, c and "
       "h; A at Delta nu and e; K at Delta nu, h and k sub B; mol only at N sub A; cd at Delta nu, h and K sub cd. On "
       "the diagonal, the dot of each constant in its own unit is in the accent and larger.")


@figure("f1-03-si-constants", size=(FULL, 2.6), alt=ALT)
def si_constants(c):
    n = len(UNITS)
    for j, u in enumerate(UNITS):
        x = X0 + j * DX
        c.label((x, Y0 + 0.5 * DY), rf"\mathrm{{{u}}}", pos="above", gap=3)
        c.path([(x, Y0 - (n - 0.5) * DY), (x, Y0 + 0.5 * DY)], color="light", width=style.GRID)
    for i, k in enumerate(CONSTS):
        y = Y0 - i * DY
        c.label((X0 - 0.5 * DX, y), k, pos="left", gap=3)
        c.path([(X0 - 0.5 * DX, y), (X0 + (n - 0.5) * DX, y)], color="light", width=style.GRID)
        for j, u in enumerate(UNITS):
            if i in USES[u]:
                c.point((X0 + j * DX, y), color="accent" if i == j else "ink", r=3.0 if i == j else 2.2)
    c.text((X0 + 3 * DX, Y0 + 0.5 * DY + 0.25), "base units", pos="above", gap=2)
    c.text((X0 - 0.5 * DX - 0.45, Y0 - 3 * DY), "constants", pos="left", gap=2)
