"""E1, Chapter 9, fig:mmt-chi-scale. The susceptibility of some materials at room temperature on a log scale of the
size |chi_m|, from 1e-9 to 1. Paramagnetic materials (chi_m > 0) above the line, diamagnetic ones (chi_m < 0) below
it. The values are those of Griffiths, Table 6.1 (liquid oxygen at -200 C, the others at 20 C). Iron lies far off
the right end: chi_m of the order of 1e3 or more, and it depends on the field."""

import math

from phb.figlib import FULL, figure, style

PARA = [("O_2", 1.9e-6), ("Na", 8.5e-6), ("Al", 2.1e-5), ("W", 7.0e-5), ("Pt", 2.8e-4),
        ("O_2 liquid", 3.9e-3), ("Gd", 4.8e-1)]
DIA = [("H_2", -2.2e-9), ("CO_2", -1.2e-8), ("water", -9.0e-6), ("Cu", -9.7e-6), ("Ag", -2.4e-5),
       ("Au", -3.4e-5), ("Bi", -1.6e-4)]

ALT = ("A horizontal scale of the size of the magnetic susceptibility, from ten to the minus nine at the left to one "
       "at the right. Above the line, the paramagnetic materials: oxygen gas, sodium, aluminium, tungsten, "
       "platinum, liquid oxygen and gadolinium. Below the line, the diamagnetic materials: hydrogen gas, carbon "
       "dioxide, water, copper, silver, gold and bismuth. An arrow at the right end says that iron is far beyond "
       "the scale.")


def name(s):
    if s.endswith(" liquid"):
        return r"liquid $\mathrm{O_2}$"
    return r"$\mathrm{" + s + "}$" if "_" in s else s


@figure("e1-09-chi-scale", size=(FULL, 2.1), alt=ALT)
def chi(c):
    c.view(-9.8, 1.6, -1.8, 1.7)
    c.segment((-9.2, 0), (0.4, 0), color="ink", width=style.AXIS)
    for k in range(-9, 1):
        c.tick((k, 0), direction=(0, 1), length=4)
        c.label((k, -0.04), r"10^{" + str(k) + "}" if k < 0 else "1", pos="below")
    c.text((-9.25, 0), r"$|\chi_m|$", pos="left")
    c.arrow((0.55, 0), (1.45, 0), color="ink", width=style.VECTOR)
    c.text((1.0, 0.1), "iron", pos="above")
    # the label of each material: (x of the label, height); the leader goes from the point on the scale to it
    place = {"O_2": (-5.95, 0.5), "Na": (-5.07, 1.0), "Al": (-4.5, 0.5), "W": (-3.95, 1.0), "Pt": (-3.4, 0.5),
             "O_2 liquid": (-2.41, 0.5), "Gd": (-0.32, 0.5), "H_2": (-8.66, -0.5), "CO_2": (-7.92, -0.5),
             "water": (-5.75, -0.5), "Cu": (-5.0, -1.0), "Ag": (-4.4, -0.5), "Au": (-3.85, -1.0), "Bi": (-3.3, -0.5)}
    for (lst, color, up) in ((PARA, "accent", True), (DIA, "ink", False)):
        for s, v in lst:
            x = math.log10(abs(v))
            lx, y = place[s]
            c.path([(x, 0), (x, 0.4 * y), (lx, 0.8 * y)], color=color, width=style.CTRL)
            c.point((x, 0), color=color, r=1.6)
            c.text((lx, 0.8 * y), name(s), pos="above" if up else "below", color=color)
    c.text((-9.7, 1.45), r"paramagnetic, $\chi_m > 0$", pos="right", color="accent")
    c.text((-9.7, -1.62), r"diamagnetic, $\chi_m < 0$", pos="right", color="ink")
