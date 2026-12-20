"""M2, Chapter 5, fig:chn-pluck-energy. The share of the energy in each of the 20 modes of a chain of 20 masses
plucked at block 5, from the program `chain` (pluck_modes.csv, column energy_fraction), on a log scale: mode 1 has
0.518; the modes 4, 8, 13 and 17, with a zero near block 5, have 1.6e-3, 1.7e-3, 8e-4 and 1.5e-4."""

import math

from _m2_05 import table
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A bar chart of the share of the energy, on a logarithmic scale from 10 to the minus 4 to 1, for the modes 1 "
       "to 20. Mode 1 has about one half, mode 2 about 0.28 and mode 3 about 0.08. The other modes have between "
       "0.001 and 0.03, with deep dips at the modes 4, 8, 13 and 17, which have the least.")

LO = -4.0


@figure("m2-05-pluck-energy", size=(FULL * 0.9, 2.5), alt=ALT)
def pluck_energy(c):
    d = table("pluck_modes.csv")
    f = ph.Frame(c, (0, 20.8), (LO, 0.15), box=(0, 0, 4.0, 2.2))
    f.axes("n", r"\text{share of the energy}", xticks=[1, 4, 8, 13, 17, 20], yticks=[0, -1, -2, -3, -4],
           yticklabels=["1", "10^{-1}", "10^{-2}", "10^{-3}", "10^{-4}"], grid=False)
    for y in (-1, -2, -3):
        c.path([f(0, y), f(20.8, y)], color="light", width=style.GRID)
    for n, e in zip(d["mode"], d["energy_fraction"]):
        y = math.log10(e)
        dim = int(n) in (4, 8, 13, 17)
        col = "accent" if dim else "ink"
        c.path([f(n - 0.32, LO), f(n + 0.32, LO), f(n + 0.32, y), f(n - 0.32, y)], color=col, width=style.CTRL,
               closed=True, fill=tint(col, 0.55 if dim else 0.75))
