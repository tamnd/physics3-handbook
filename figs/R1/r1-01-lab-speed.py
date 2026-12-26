"""R1, Chapter 1, fig:gal-lab-speed and eq:gal-cable-speed. The velocity factor u/c = 1/sqrt(kappa) of a cable
against the dielectric constant kappa of its plastic, from 1 to 2.6. Hollow circles on the curve mark air (kappa = 1,
1.00), a foam of polyethylene (about 1.5, 0.82) and PTFE (2.1, 0.69). A filled square marks the simulated result of
the lab for RG-58, 0.667 at kappa = 2.25 (ex:gal-lab-speed).
"""

import math

from _r1_01 import KAPPA_PE

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

MARKS = (("air", 1.0, "above right"), ("foam", 1.5, "above right"), ("PTFE", 2.1, "above right"))
assert [round(1 / math.sqrt(k), 2) for _, k, _ in MARKS] == [1.00, 0.82, 0.69]
LAB = 1 / math.sqrt(KAPPA_PE)
assert round(LAB, 3) == 0.667

ALT = ("A graph of the velocity factor u over c, from 0.5 to 1, against the dielectric constant kappa, from 1 to "
       "2.6. A curve falls from 1 at kappa equal to 1 as one over the square root of kappa. Open circles on it mark "
       "air at 1, a foam of polyethylene near 1.5 and PTFE at 2.1. A filled square on the curve at kappa equal to "
       "2.25 and 0.667 marks the result of the lab for RG-58.")


@figure("r1-01-lab-speed", size=(0.85 * 5.3, 2.4), alt=ALT)
def lab_speed(c):
    f = ph.Frame(c, (1.0, 2.6), (0.5, 1.05), box=(0, 0, 3.0, 1.9))
    f.axes(r"\kappa", r"u/c", xticks=[1.0, 1.5, 2.0, 2.5], yticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    f.curve(lambda k: 1 / math.sqrt(k), 1.0, 2.6, color="accent")
    for name, k, pos in MARKS:
        f.point(k, 1 / math.sqrt(k), color="ink", r=2.2, hollow=True)
        c.text(f(k, 1 / math.sqrt(k)), name, pos=pos, gap=4)
    p = f(KAPPA_PE, LAB)
    s = 0.055
    c.polygon([p + (-s, -s), p + (s, -s), p + (s, s), p + (-s, s)], color="accent", width=style.CTRL,
              fill="accent")
    c.text(p, "RG-58, lab", pos="below left", gap=5)
