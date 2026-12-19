"""E1, Chapter 10, fig:far-e-vs-r. The size of the induced field of Example far-solenoid against r.

The solenoid of the example: radius 5.0 cm, 1000 turns per metre, current that grows at 10 A/s, so
dB/dt = mu0 n dI/dt = 0.0126 T/s. E = (r/2) dB/dt inside and (R^2/2r) dB/dt outside (h.solenoid_e). The largest
field, at the winding, is 0.31 mV/m; at r = 2.0 cm the field is 0.13 mV/m.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_10 import MU0, solenoid_e

RAD = 0.050                    # m, the radius of the solenoid
DBDT = MU0 * 1000 * 10         # T/s: n = 1000 turns per metre, dI/dt = 10 A/s
R2 = 0.020                     # m, the point of the example


def e_mv(r_cm):
    """The induced field in mV/m at r in cm."""
    return 1e3 * float(solenoid_e(r_cm / 100, RAD, DBDT))


EMAX = e_mv(100 * RAD)
E2 = e_mv(100 * R2)
assert f"{DBDT:.4f}" == "0.0126"
assert f"{EMAX:.2f}" == "0.31" and f"{E2:.2f}" == "0.13"
assert all(e_mv(r) <= EMAX for r in (1, 3, 4.9, 5.1, 8, 15))

ALT = ("A graph of the size of the induced field in millivolts per metre against the distance r from the axis, from "
       "0 to 15 centimetres. The field rises along a straight line from 0 to 0.31 at the winding, at 5 centimetres, "
       "and then falls as 1 over r. A point marks 0.13 at 2 centimetres.")


@figure("e1-10-e-vs-r", size=(WIDE, 2.4), alt=ALT)
def e_vs_r(c):
    f = ph.Frame(c, (0, 15), (0, 0.35), box=(0, 0, 4.6, 2.2))
    f.axes("r", "E", "cm", "mV/m", xticks=[0, 2, 5, 10, 15], yticks=[0, 0.1, 0.2, 0.3], grid=False)
    c.segment(f(5, 0), f(5, 0.35), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(5, 0.35), "winding", pos="above", gap=2)
    f.curve(e_mv, 0, 15, color="accent", n=600)
    f.point(5, EMAX, rf"{EMAX:.2f}\ \mathrm{{mV/m}}", pos="right", color="accent")
    c.segment(f(2, 0), f(2, E2), color="muted", width=style.CTRL, dash="dotted")
    f.point(2, E2, rf"{E2:.2f}\ \mathrm{{mV/m}}", pos="below right", color="accent")
    c.label(f(10.5, e_mv(10.5)), r"E = \frac{R^2}{2r}\,\frac{\mathrm{d}B}{\mathrm{d}t}", pos="above right")
