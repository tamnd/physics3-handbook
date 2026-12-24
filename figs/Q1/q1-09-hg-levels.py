"""Q1, Chapter 9, fig:frh-hg-levels. The lowest levels of the mercury atom from the NIST Atomic Spectra Database
(data/Q1/nist-hg-levels), converted to eV with hc = 1.239841984e-4 eV cm: the ground level 6s2 1S0, the three levels
6s6p 3P0, 3P1, 3P2, the level 6s6p 1P1, the two levels 6s7s and the group of 6s7p and 6s6d levels, and the
ionization limit. The up arrow is the energy that an electron gives in a collision; the down arrows are the lines
at 253.7 nm and 184.9 nm in vacuum. The program checks 4.667, 4.886, 5.461, 6.704 and 10.44 eV and the two
wavelengths.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A level diagram of mercury on a vertical energy axis from 0 to 11 eV. The ground level is at 0. Three close "
       "levels labelled 6 3P0, 6 3P1 and 6 3P2 lie at 4.67, 4.89 and 5.46 eV, a level 6 1P1 at 6.70 eV, two levels "
       "near 7.7 and 7.9 eV and a group of thin levels near 8.6 to 8.9 eV. A dashed line at 10.44 eV is labelled "
       "ionization. On the left a dashed upward arrow from the ground level to 4.89 eV is labelled collision. Two "
       "solid downward arrows end on the ground level: one from 4.89 eV labelled 253.7 nm and one from 6.70 eV "
       "labelled 184.9 nm.")

HC = 1.239841984e-4                         # eV cm
LEV = [(r["configuration"], r["term"].rstrip("*"), r["J"], float(r["level_cm-1"]) * HC)
       for r in rows("nist-hg-levels", "hg-levels")]
LIMIT = [e for cfg, t, j, e in LEV if t == "limit"]
LEVELS = [x for x in LEV if x[1] != "limit"]
E = {(cfg, t + j): e for cfg, t, j, e in LEVELS}
P0, P1, P2 = E[("5d10.6s.6p", "3P0")], E[("5d10.6s.6p", "3P1")], E[("5d10.6s.6p", "3P2")]
Q1 = E[("5d10.6s.6p", "1P1")]
assert [f"{v:.3f}" for v in (P0, P1, P2, Q1)] == ["4.667", "4.886", "5.461", "6.704"]
assert len(LIMIT) == 1 and f"{LIMIT[0]:.2f}" == "10.44"
NM = {1: 1239.841984 / P1, 2: 1239.841984 / Q1}
assert f"{NM[1]:.1f}" == "253.7" and f"{NM[2]:.1f}" == "184.9"
NAMES = {(P0, "6^3P_0"), (P1, "6^3P_1"), (P2, "6^3P_2"), (Q1, "6^1P_1"), (0.0, "6^1S_0")}


@figure("q1-09-hg-levels", size=(FULL, 3.2), alt=ALT)
def hg_levels(c):
    g = ph.Frame(c, (0, 10), (0, 11), box=(0, 0, 8.0, 6.2))
    c.path([g(0, 0), g(0, 11) + (0, 0.35)], color="ink", width=style.AXIS, arrow="->")
    for y in range(0, 12, 2):
        c.tick(g(0, y), (1, 0))
        c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, 11) + (0, 0.35), r"E\ (\mathrm{eV})", pos="right", gap=4)
    for cfg, t, j, e in LEVELS:
        main = cfg in ("5d10.6s2", "5d10.6s.6p")
        c.segment(g(3.0, e), g(8.0, e), color="ink", width=style.CURVE if main else style.CONSTR)
    c.segment(g(3.0, LIMIT[0]), g(8.0, LIMIT[0]), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(8.0, LIMIT[0]), "ionization", pos="right", size="footnotesize", gap=3)
    c.label(g(8.0, LIMIT[0]), rf"{LIMIT[0]:.2f}", pos="above left", size="footnotesize", gap=1)
    for e, name in sorted(NAMES):
        dy = {P0: -0.22, P1: 0.08, P2: 0.12}.get(e, 0.0)
        c.label(g(8.0, e + dy), name, pos="right", size="footnotesize", gap=3)
        if e > 0:
            c.label(g(3.0, e + dy), f"{e:.2f}", pos="left", size="footnotesize", gap=2)
    c.arrow(g(1.6, 0), g(1.6, P1), color="ink", width=style.VECTOR, dash="dashed")
    c.text(g(1.6, P1 / 2), "collision", pos="left", size="footnotesize", gap=3)
    for x, e, k in ((4.6, P1, 1), (6.4, Q1, 2)):
        c.arrow(g(x, e), g(x, 0), color="series1", width=style.VECTOR)
        c.label(g(x, e / 2), rf"{NM[k]:.1f}\ \mathrm{{nm}}", pos="right", size="footnotesize", color="series1", gap=3)
