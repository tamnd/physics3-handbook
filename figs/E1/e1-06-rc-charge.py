"""E1, Chapter 6, fig:cur-rc-charge. The charge of a capacitor through a resistor, from the simulation sims/E1/rc.

C = 100 uF, R = 10 kOhm, E = 5 V, so RC = 1 s. (a) The voltage V_C: the line is V_C = E(1 - e^{-t/RC}), and the dots
are steps of the simulation (RK4, 1000 steps in each RC), every 0.5 s. V_C is 3.16 V (63.2 %) at t = RC, 90 % at
2.30 RC and 99 % at 4.61 RC. (b) The current I = (E/R) e^{-t/RC}, from 0.50 mA; it is 0.184 mA at t = RC.
"""

import json
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "rc", "out")
with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
    RUN = json.load(fh)
TAU, V0 = RUN["tau"], RUN["v0"]
assert RUN["r"] == 10000 and RUN["c"] == 1e-4 and V0 == 5 and TAU == 1
assert abs(RUN["t90_over_tau"] - 2.30) < 0.005 and abs(RUN["t99_over_tau"] - 4.61) < 0.005
D = ph.read_table(os.path.join(OUT, "charge.csv"))
assert abs(D["vc"] - D["vc_exact"]).max() < 1e-12
assert abs(D["vc"][D["t"] == 1.0][0] - 3.16) < 0.005

ALT = ("Two graphs against the time from 0 to 5 seconds. The first shows the voltage of the capacitor. It rises "
       "from 0 along a curve that bends over and comes near the dashed line at 5 volts. Dots from the simulation "
       "sit on the curve every half second. Dotted lines mark 3.16 volts, 63.2 percent, at t equal to RC, 1 "
       "second; 90 percent at 2.30 RC; and 99 percent at 4.61 RC. The second graph shows the current. It starts "
       "at 0.50 milliamperes and falls along a curve towards zero; at t equal to RC it is 0.184 milliamperes.")


@figure("e1-06-rc-charge", size=(FULL, 2.1), panels=2, alt=ALT)
def rc_charge(a, b):
    f = ph.Frame(a, (0, 5), (0, 5.5), box=(0, 0, 2.4, 1.9))
    f.axes("t", "V_C", "s", "V", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5])
    a.path([f(0, V0), f(5, V0)], color="muted", width=style.CONSTR, dash="dashed")
    keep = D["t"] <= 5 + 1e-9
    f.curve((D["t"][keep], D["vc_exact"][keep]), color="accent")
    for t, v in zip(D["t"], D["vc"], strict=True):
        if t <= 5 + 1e-9 and abs(t / 0.5 - round(t / 0.5)) < 1e-6:
            f.point(t, v, r=1.4)
    for k, name in ((1.0, r"63.2\ \%"), (RUN["t90_over_tau"], r"90\ \%"), (RUN["t99_over_tau"], r"99\ \%")):
        v = V0 * (1 - math.exp(-k))
        a.path([f(k, 0), f(k, v)], color="muted", width=style.CONSTR, dash="dotted")
        a.label(f(k, v), name, pos="below right", size="footnotesize")
    a.caption = "voltage of the capacitor"
    g = ph.Frame(b, (0, 5), (0, 0.55), box=(0, 0, 2.4, 1.9))
    g.axes("t", "I", "s", "mA", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5])
    g.curve((D["t"][keep], 1e3 * D["i"][keep]), color="accent")
    i1 = 0.5 * math.exp(-1)
    b.path([g(1, 0), g(1, i1)], color="muted", width=style.CONSTR, dash="dotted")
    g.point(1, i1)
    b.label(g(1, i1), r"0.184\ \mathrm{mA}", pos="above right", size="footnotesize")
    b.caption = "current"
