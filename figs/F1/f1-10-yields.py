"""F1, Chapter 10, fig:ssm-yields. Estimates of the energy of the Trinity test in kilotons of TNT: the blast law with
xi0 = 1 (_f1_10.E1_KT, Chapter 5), the blast law with xi0 = 1.033 (_f1_10.E_KT) with the range from the late to the
early points (E_LATE, E_EARLY), the estimate of Taylor (1950), the value of the Department of Energy as Selby and
colleagues quote it, and the value of Selby and colleagues (2021) with its uncertainty.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import DOE_KT, E1_KT, E_EARLY, E_KT, E_LATE, SELBY_ERR, SELBY_KT, TAYLOR_KT

ROWS = [("blast law, $\\xi_0 = 1$", E1_KT, None, "ink"),
        ("blast law, $\\xi_0 = 1.033$", E_KT, (E_LATE, E_EARLY), "accent"),
        ("Taylor 1950", TAYLOR_KT, None, "ink"),
        ("Department of Energy", DOE_KT, None, "ink"),
        ("Selby and colleagues 2021", SELBY_KT, (SELBY_KT - SELBY_ERR, SELBY_KT + SELBY_ERR), "ink")]

ALT = ("A chart of five rows with a dot in each, against the energy E in kilotons, from 10 to 30 across. From the "
       "top: blast law with xi 0 = 1, at about 19.5; blast law with xi 0 = 1.033, in the accent, at about 16.6, "
       "with a bar from about 15.3 to 17.8; Taylor 1950, at 16.8; Department of Energy, at 21; Selby and colleagues "
       "2021, at 24.8, with a bar from 22.8 to 26.8.")


@figure("f1-10-yields", size=(WIDE, 2.2), alt=ALT)
def yields(c):
    f = Frame(c, (10, 30), (0.4, 5.6), (1.95, 0, 4.1, 1.75))
    f.axes(xlabel=r"$E$ (kt)", ylabel="", xticks=[10, 15, 20, 25, 30], yticks=[],
           xticklabels=["10", "15", "20", "25", "30"])
    for i, (name, e, bar, col) in enumerate(ROWS):
        y = 5 - i
        f.hline(y, color="light")
        if bar:
            c.path([f(bar[0], y), f(bar[1], y)], color=col, width=1.0)
            for b in bar:
                c.path([f(b, y - 0.15), f(b, y + 0.15)], color=col, width=1.0)
        f.mark(e, y, color=col, r=2.2)
        c.text(f(10, y), name, pos="left", gap=6, color="accent" if col == "accent" else "ink")
