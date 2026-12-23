"""F1, Chapter 11, fig:phe-atom. The energy of the electron of hydrogen held in a region of size r (_f1_11.atom_energy)
against r / a_0: the kinetic energy hbar^2 / (2 m_e r^2) (dashed), the electric energy -e^2 / (4 pi eps0 r) (dotted)
and their sum (the accent), with its least value -13.6 eV at r = a_0.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import A0, EV, HBAR, K_E, M_E, RY, atom_energy

YMIN, YMAX = -30.0, 30.0


def kinetic(x):
    return HBAR**2 / (2 * M_E * (x * A0) ** 2) / EV


def electric(x):
    return -K_E / (x * A0) / EV


def total(x):
    return atom_energy(x * A0) / EV


def samples(fn, x0, x1, n=300):
    out = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = fn(x)
        if YMIN <= y <= YMAX:
            out.append((x, y))
    return out


ALT = ("A graph of the energy in electronvolts, from minus 30 to 30 up, against r over a_0, from 0 to 4 across. A "
       "dashed curve, marked kinetic, falls from the top near r = 0.7 a_0 toward zero. A dotted curve, marked "
       "electric, rises from the bottom near r = 0.9 a_0 toward zero from below. A curve in the accent, marked sum, "
       "comes down from the top, reaches its lowest point, minus 13.6 eV at r = a_0, marked with a dot, and rises "
       "slowly toward zero.")


@figure("f1-11-atom", size=(WIDE, 3.0), alt=ALT)
def atom(c):
    f = Frame(c, (0.0, 4.0), (YMIN, YMAX), (0.6, 0.35, 3.85, 2.65))
    f.axes(xlabel=r"$r/a_0$", ylabel=r"$E$ (eV)", xticks=[0, 1, 2, 3, 4], yticks=[-30, -20, -10, 0, 10, 20, 30],
           xticklabels=["0", "1", "2", "3", "4"], yticklabels=["-30", "-20", "-10", "0", "10", "20", "30"])
    f.hline(0.0, color="muted", width=0.6)
    for fn, dash in ((kinetic, "dashed"), (electric, "dotted")):
        pts = samples(fn, 0.3, 4.0)
        c.path(f.pts(*zip(*pts)), color="ink", width=0.9, dash=dash)
    c.curve(f.pts(*zip(*samples(total, 0.2, 4.0))))
    f.mark(1.0, -RY / EV, color="accent", r=2.2)
    c.label(f(1.0, -RY / EV), r"-13.6\ \mathrm{eV}", pos="below right", gap=4)
    c.text(f(1.6, kinetic(1.6)), "kinetic", pos="above right", gap=4)
    c.text(f(1.6, electric(1.6)), "electric", pos="below right", gap=4)
    c.text(f(3.0, total(3.0)), "sum", pos="above", gap=4, color="accent")
