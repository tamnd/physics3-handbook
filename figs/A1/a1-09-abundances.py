"""A1, Chapter 9, fig:die-abundances. The abundances of the elements in the Sun, log10 eps = log10(N_X / N_H) + 12,
against the atomic number Z from 1 to 92: Table 2 of asplund2021, in data/A1/solar-abundances. Filled points are the
present-day photosphere (68 elements; He from helioseismology), hollow points the CI chondrites (meteorites) of the
same table, renormalised to the solar silicon, for the 15 elements with no photospheric value. Missing: Tc (43), Pm
(61) and Po to Ac (84 to 89), Pa (91), which have no long-lived isotope. A thin grey line joins neighbours in Z.

The brackets at the top name where the elements were made, in broad strokes (the caption says more): H and He in
the Big Bang; C to Fe by fusion in stars and in supernovae; the heavier elements by the capture of neutrons, in
giant stars (the slow process) and in neutron-star mergers (the rapid process). Li, Be and B, made mostly by cosmic rays, are left out of the
brackets. The program checks the values it labels: H 12, He 10.914, Fe 7.46, and that Fe is the highest from Z = 21
to 92 (the iron peak).
"""

import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import DATA, rows

AB = {int(r["z"]): r for r in rows(os.path.join(DATA, "solar-abundances", "extract", "solar-abundances.csv"))}
assert len(AB) == 83 and sum(r["plotted_from"] == "photosphere" for r in AB.values()) == 68
assert AB[1]["plotted"] == 12 and AB[2]["plotted"] == 10.914 and AB[26]["plotted"] == 7.46
assert max((r["plotted"], z) for z, r in AB.items() if z >= 21)[1] == 26

ALT = ("A plot of the abundance of each element in the Sun, on a logarithmic scale with hydrogen at 12, against the "
       "atomic number from 1 to 92. Hydrogen is at 12 and helium at 10.9. Lithium, beryllium and boron fall to 1 to "
       "3. Carbon and oxygen are back near 8.5, and the values then fall with a zigzag, odd numbers lower than even "
       "ones, to a peak at iron, 7.5. Beyond iron they fall to 2 to 3 by atomic number 40 and lie between 0 and 2 "
       "up to uranium, at minus 0.5. Brackets at the top: the Big Bang over hydrogen and helium, fusion in stars "
       "and supernovae from carbon to iron, neutron capture beyond iron.")

NAMES = {1: ("H", "right"), 2: ("He", "right"), 3: ("Li", "below"), 6: ("C", "above"), 8: ("O", "above"),
         82: ("Pb", "above"), 92: ("U", "below")}


@figure("a1-09-abundances", size=(FULL, 3.3), aspect="auto", alt=ALT)
def abundances(c):
    f = ph.Frame(c, (0, 94), (-2, 15.5), box=(0, 0, 8.6, 4.6))
    f.axes("Z", r"\log_{10}\varepsilon", xticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90],
           yticks=[-2, 0, 2, 4, 6, 8, 10, 12], grid=False)
    zs = sorted(AB)
    for a, b in zip(zs, zs[1:]):
        if b == a + 1:
            c.path([f(a, AB[a]["plotted"]), f(b, AB[b]["plotted"])], color="light", width=style.CONSTR)
    for z in zs:
        r = AB[z]
        c.point(f(z, r["plotted"]), color="series1", r=1.4, hollow=r["plotted_from"] != "photosphere")
    for z, (name, pos) in NAMES.items():
        c.text(f(z, AB[z]["plotted"]), name, pos=pos, gap=2.5)
    c.text(f(26, AB[26]["plotted"]), "Fe", pos="below right", gap=1.5)
    c.path([f(33, 10.2), f(26.6, 7.85)], color="ink", width=style.CTRL, arrow="->")
    c.text(f(33, 10.2), "iron peak", pos="right", gap=1)
    # where the elements were made
    for z0, z1, y, words, pos in ((1, 2, 13.3, "Big Bang", "right"),
                                  (6, 26, 14.4, "stars and supernovae", "above"),
                                  (27, 92, 14.4, "neutron capture", "above")):
        a, b = f(z0 - 0.4, y), f(z1 + 0.4, y)
        c.path([a + (0, -0.08), a, b, b + (0, -0.08)], color="muted", width=style.CTRL)
        c.text(b if pos == "right" else (a + b) / 2, words, pos=pos, gap=2, color="muted")
    x, y = f(8, 1.3)
    c.point((x, y), color="series1", r=1.4)
    c.text((x, y), "solar photosphere", pos="right", gap=4)
    x, y = f(8, -0.4)
    c.point((x, y), color="series1", r=1.4, hollow=True)
    c.text((x, y), "meteorites (CI chondrites)", pos="right", gap=4)
