"""E1, Chapter 6, fig:cur-rc-energy. The energies in the charge of a capacitor, from the simulation sims/E1/rc.

The circuit of fig:cur-rc-charge (RC = 1 s, E = 5 V, C = 100 uF). The work of the source rises to C E^2 = 2.5 mJ; the
energy in the capacitor and the heat in the resistor each rise to C E^2/2 = 1.25 mJ. At t = RC the heat is 1.08 mJ and
the capacitor holds 0.50 mJ.
"""

import json
import os

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "rc", "out")
with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
    RUN = json.load(fh)
D = ph.read_table(os.path.join(OUT, "charge.csv"))
HALF = RUN["half_c_v0_sq"] * 1e3                     # C E^2 / 2 in mJ
assert abs(HALF - 1.25) < 1e-12 and abs(RUN["charge_er"] * 1e3 - 1.25) < 1e-6
at1 = D["t"] == 1.0
EC1, ER1 = 1e3 * D["e_c"][at1][0], 1e3 * D["e_r"][at1][0]
assert abs(EC1 - 0.50) < 0.005 and abs(ER1 - 1.08) < 0.005
assert abs(D["e_s"] - D["e_c"] - D["e_r"]).max() < 1e-9

ALT = ("A graph of three energies, in millijoules, against the time from 0 to 6 seconds. The work of the source "
       "rises from zero towards a dashed line at 2.5 millijoules. The heat in the resistor and the energy in the "
       "capacitor both rise towards a dashed line at 1.25 millijoules, but the heat rises faster at first. At t "
       "equal to RC, 1 second, dots mark 1.08 millijoules for the heat and 0.50 millijoules for the capacitor.")


@figure("e1-06-rc-energy", size=(WIDE, 2.2), alt=ALT)
def rc_energy(c):
    f = ph.Frame(c, (0, 6), (0, 2.8), box=(0, 0, 3.4, 2.0))
    f.axes("t", r"\text{energy}", "s", "mJ", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5])
    for level in (2 * HALF, HALF):
        c.path([f(0, level), f(6, level)], color="muted", width=style.CONSTR, dash="dashed")
    keep = D["t"] <= 6 + 1e-9
    t = D["t"][keep]
    f.curve((t, 1e3 * D["e_s"][keep]), color="ink")
    f.curve((t, 1e3 * D["e_r"][keep]), color="accent")
    f.curve((t, 1e3 * D["e_c"][keep]), color="accent", dash="dashed")
    c.text(f(3.2, 2.42), "work of the source", pos="below right", size="footnotesize")
    c.label(f(4.2, 1.25), r"\text{heat in } R", pos="above", size="footnotesize", color="accent")
    c.label(f(2.1, 0.95), r"\text{energy in } C", pos="below right", size="footnotesize", color="accent")
    c.path([f(1, 0), f(1, ER1)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(1, ER1)
    f.point(1, EC1)
    c.label(f(1, ER1), r"1.08", pos="below right", size="footnotesize")
    c.label(f(1, EC1), r"0.50", pos="right", size="footnotesize")
