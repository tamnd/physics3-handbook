"""Q1, Chapter 1, fig:cri-gases. C_V/R of five gases at 298.15 K from the JANAF tables (data/Q1/janaf-heat-capacities).

For an ideal gas C_V = C_p - R. The program checks the values of the alt text: He and Ar 1.50, N2 2.50, O2 2.53,
Cl2 3.08.
"""

from _q1_01 import R, rows

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GASES = ["He", "Ar", "N2", "O2", "Cl2"]
CP = {r["formula"]: float(r["Cp_J_molK"]) for r in rows("janaf-heat-capacities", "298K")}
CV = [(CP[g] - R) / R for g in GASES]
assert [f"{v:.2f}" for v in CV] == ["1.50", "1.50", "2.50", "2.53", "3.08"]
NAMES = [r"\mathrm{He}", r"\mathrm{Ar}", r"\mathrm{N_2}", r"\mathrm{O_2}", r"\mathrm{Cl_2}"]

ALT = ("Five dots for C V over R of helium, argon, nitrogen, oxygen and chlorine at 298 K, from the JANAF "
       "tables. Horizontal dashed lines mark 3 halves, 5 halves and 7 halves. Helium and argon lie on 1.5, "
       "nitrogen at 2.50 and oxygen at 2.53, chlorine at 3.08, between the lines for 5 halves and 7 halves.")


@figure("q1-01-gases", size=(WIDE, 2.2), alt=ALT)
def gases(c):
    g = ph.Frame(c, (0.4, 5.6), (1, 4), box=(0, 0, 5.2, 2.6))
    g.axes("", r"C_V/R", "", "", xticks=[1, 2, 3, 4, 5], xticklabels=NAMES, yticks=[1, 2, 3, 4], grid=False)
    for y, lab in ((1.5, r"3/2"), (2.5, r"5/2"), (3.5, r"7/2")):
        c.segment(g(0.4, y), g(5.6, y), color="muted", width=style.CTRL, dash="dashed")
        c.label(g(5.6, y), lab, pos="right", size="footnotesize")
    for k, v in enumerate(CV):
        g.point(k + 1, v, color="accent", r=2.6)
        c.label(g(k + 1, v), f"{v:.2f}", pos="above", size="footnotesize")
