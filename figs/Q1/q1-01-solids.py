"""Q1, Chapter 1, fig:cri-solids. C_p/(3R) of twelve solid elements at 298.15 K from the JANAF tables
(data/Q1/janaf-heat-capacities), sorted from high to low. The program checks the order and the values of the alt
text.
"""

from _q1_01 import R, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SOL = [(r["formula"], float(r["Cp_J_molK"]) / (3 * R)) for r in rows("janaf-heat-capacities", "298K")
       if r["phase"] == "solid"]
SOL.sort(key=lambda p: -p[1])
assert [s for s, _ in SOL] == ["Na", "Pb", "Ni", "Fe", "Mg", "Cu", "W", "Al", "Si", "Be", "B", "C"]
assert [f"{v:.2f}" for _, v in SOL] == ["1.13", "1.08", "1.04", "1.01", "1.00", "0.98", "0.97", "0.97", "0.80",
                                        "0.66", "0.45", "0.34"]

ALT = ("A bar chart of C p over 3 R at 298 K for twelve solid elements, from the JANAF tables, sorted from high "
       "to low: sodium 1.13, lead 1.08, nickel 1.04, iron 1.01, magnesium 1.00, copper 0.98, tungsten 0.97, "
       "aluminium 0.97, silicon 0.80, beryllium 0.66, boron 0.45 and graphite 0.34. A dashed line at 1 marks the"
       " law of Dulong and Petit.")


@figure("q1-01-solids", size=(FULL, 2.3), alt=ALT)
def solids(c):
    n = len(SOL)
    g = ph.Frame(c, (0.3, n + 0.7), (0, 1.25), box=(0, 0, 10.0, 3.0))
    g.axes("", r"C_p/3R", "", "", xticks=list(range(1, n + 1)),
           xticklabels=[rf"\mathrm{{{s}}}" for s, _ in SOL], yticks=[0, 0.5, 1], grid=False)
    for k, (s, v) in enumerate(SOL):
        x = k + 1
        c.region([g(x - 0.3, 0), g(x + 0.3, 0), g(x + 0.3, v), g(x - 0.3, v)], color="accent", k=0.55,
                 edge="accent", width=style.CTRL)
        c.label(g(x, v), f"{v:.2f}", pos="above", size="footnotesize")
    c.segment(g(0.3, 1), g(n + 0.7, 1), color="ink", width=style.CTRL, dash="dashed")
    c.text(g(n + 0.7, 1), "Dulong and Petit", pos="right", size="footnotesize")
