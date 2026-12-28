"""B1, Chapter 12, fig:saf-phone, Section 4 (falls). The estimate est:saf-phone: a phone of 0.20 kg falls 1.2 m and
stops in 1 mm on concrete or in 10 mm on a carpet, under a constant force. By eq:saf-landing the force is
mg (1 + h / s), 2.4 kN and 237 N, for T = 2 s / v, 0.41 ms and 4.1 ms. Both impulses are m v = 0.97 N s, less the
small impulse of the weight during the stop."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G

M, H = 0.20, 1.2
V = math.sqrt(2 * G * H)
STOPS = [(0.001, "concrete"), (0.010, "carpet")]
PARTS = [(M * G * (1 + H / s), 2 * s / V * 1000, name) for s, name in STOPS]
assert round(PARTS[0][0] / 1000, 1) == 2.4 and round(PARTS[0][1], 2) == 0.41
assert round(PARTS[1][0]) == 237 and round(PARTS[1][1], 1) == 4.1
assert round(M * V, 2) == 0.97

ALT = ("A graph of the force on the phone in kilonewtons, 0 to 2.5, against the time in milliseconds, 0 to 5. A tall "
       "narrow shaded rectangle labelled concrete rises to about 2.4 kN and ends at about 0.4 ms. A low wide shaded "
       "rectangle labelled carpet rises to about 0.24 kN and ends at about 4.1 ms.")


@figure("b1-12-phone", size=(4.2, 2.3), aspect="auto", alt=ALT)
def phone(c):
    ph.plot_frame(c, 0, 5, 0, 2.6, x="t", y="F", xunit="ms", yunit="kN", xticks=[0, 1, 2, 3, 4, 5],
                  yticks=[0, 0.5, 1, 1.5, 2, 2.5], grid=False)
    for (f, t, name), col in zip(PARTS, ("ink", "accent")):
        f /= 1000
        c.region([(0, 0), (0, f), (t, f), (t, 0)], color=col, k=0.7)
        c.path([(0, 0), (0, f), (t, f), (t, 0)], color=col, width=1.2)
    (f1, t1, n1), (f2, t2, n2) = PARTS
    c.text((t1 + 0.12, f1 / 1000 * 0.9), n1, pos="right", halo=True)
    c.text((t2 / 2, f2 / 1000), n2, pos="above", color="accent", halo=True)
