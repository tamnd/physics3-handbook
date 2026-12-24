"""Q1, Chapter 8, fig:bhr-sodium-levels. The levels ns, np and nd of sodium with n = 3 to 5 from the NIST ASD
(data/Q1/nist-flame-lines), measured from the ionization limit 41449.451 cm-1, beside the levels n = 3 to 5 of
hydrogen, -hcR_H/n^2 with R_H = R_inf/(1 + m_e/m_p) (CODATA 2022). A level with two values of J is drawn at the mean
of its two energies weighted by 2J + 1, as in tbl:bhr-sodium-defects. The arrow from 3p to 3s is the D light. The
program checks the energies that the alt text names.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("An energy axis from minus 5.5 to 0 eV, with four columns of short horizontal lines labelled s, p, d and H. A "
       "dashed line at 0 is labelled ionization limit. The s column has its lowest line at minus 5.14 eV, labelled 3s,"
       " then lines at minus 1.95 and minus 1.02 eV. The p column starts at minus 3.04 eV, labelled 3p, then minus "
       "1.39 and minus 0.79 eV. The d column starts at minus 1.52 eV. The H column has lines at minus 1.51, minus 0.85"
       " and minus 0.54 eV, level with the d column. A yellow arrow from 3p down to 3s is labelled 589 nm.")

HC = 1.239841984e-4                         # eV per cm-1, CODATA 2022
LEV = rows("nist-flame-lines", "na-levels")
LIMIT = float(next(r["level_cm-1"] for r in LEV if r["n"] == "limit"))
assert f"{LIMIT:.3f}" == "41449.451"


def level(n: int, l: str) -> float:
    """The energy (eV) of the level nl below the limit, the mean over J weighted by 2J + 1."""
    sel = [r for r in LEV if r["n"] == str(n) and r["l"] == l]
    w = [int(r["j"].split("/")[0]) + 1 for r in sel]
    e = sum(wi * float(r["level_cm-1"]) for wi, r in zip(w, sel)) / sum(w)
    return -(LIMIT - e) * HC


NA = {l: {n: level(n, l) for n in (3, 4, 5)} for l in "spd"}
R_H = 109737.31568157 / (1 + 1 / 1836.152673426)            # cm-1
HYD = {n: -R_H * HC / n ** 2 for n in (3, 4, 5)}
assert [f"{-NA['s'][n]:.2f}" for n in (3, 4, 5)] == ["5.14", "1.95", "1.02"]
assert [f"{-NA['p'][n]:.2f}" for n in (3, 4, 5)] == ["3.04", "1.39", "0.79"]
assert f"{-NA['d'][3]:.2f}" == "1.52"
assert [f"{-HYD[n]:.2f}" for n in (3, 4, 5)] == ["1.51", "0.85", "0.54"]
D_NM = 1e7 / ((NA["p"][3] - NA["s"][3]) / HC) / 1.000277    # the mean D line in air
assert round(D_NM) == 589
COLS = {"s": 1.0, "p": 3.0, "d": 5.0, "H": 7.4}
HALF = 0.55


@figure("q1-08-sodium-levels", size=(FULL, 3.0), alt=ALT)
def sodium_levels(c):
    g = ph.Frame(c, (0, 9), (-5.5, 0), box=(0, 0, 9.0, 5.5))
    c.path([g(0, -5.5), g(0, 0) + (0, 0.45)], color="ink", width=style.AXIS, arrow="->")
    for y in range(-5, 1):
        c.tick(g(0, y), (1, 0))
        c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, 0) + (0, 0.45), r"E - E_\infty\ (\mathrm{eV})", pos="right", gap=4)
    c.segment(g(0.2, 0), g(8.4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(8.4, 0), "ionization limit", pos="right", size="footnotesize", gap=3)
    for l in "spd":
        x = COLS[l]
        for n, y in NA[l].items():
            c.segment(g(x - HALF, y), g(x + HALF, y), color="ink", width=style.CURVE)
            c.label(g(x + HALF, y), rf"{n}\mathrm{{{l}}}", pos="right", size="footnotesize", gap=2)
        c.label(g(x, -5.5), rf"\mathrm{{{l}}}", pos="below", gap=3)
    x = COLS["H"]
    for n, y in HYD.items():
        c.segment(g(x - HALF, y), g(x + HALF, y), color="accent", width=style.CURVE)
        c.label(g(x + HALF, y), rf"n = {n}", pos="right", size="footnotesize", gap=2, color="accent")
    c.label(g(x, -5.5), r"\mathrm{H}", pos="below", gap=3, color="accent")
    yellow = "#D9A400"                      # a darker yellow than wl_rgb(589), to stand out on white
    c.arrow(g(COLS["p"] - 0.25, NA["p"][3]), g(COLS["s"] + 0.25, NA["s"][3]), color=yellow, width=style.CURVE)
    c.label(g(2.0, (NA["p"][3] + NA["s"][3]) / 2), r"589\ \mathrm{nm}", pos="left", size="footnotesize", gap=4)
