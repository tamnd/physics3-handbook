"""T1, Chapter 11, fig:mxr-lab-readings. Simulated readings of lab:mxr-rubber-band, from its two tables.

The readings come from a model, not from a measurement. (a) The probe between the strips of tbl:mxr-lab-stretch:
the strips are stretched at 0 s and let go at 120 s. (b) The stiffness mu = f/(A0 (lam - 1/lam^2)) from the lengths
of tbl:mxr-lab-heat, with f = 4.90 N on each strand, A0 = 7.0 mm2 and the natural length 9.0 cm, as dots, with the
straight line of least squares. The dashed line is mu proportional to T through 0.400 MPa at 295.15 K. Asserted:
the rise and the fall of the probe, 0.50 K and 0.56 K, mu at 22 °C and 62 °C, the slope of the fit,
1.17e-3 MPa/K, and the temperature where it meets zero, near -49 K.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TIME = [0, 4, 8, 12, 16, 20, 30, 60, 120, 124, 128, 136, 150, 180, 240]
PROBE = [22.0, 22.3125, 22.4375, 22.5, 22.5, 22.5, 22.4375, 22.1875, 22.0625, 21.75, 21.625, 21.5, 21.5625,
         21.8125, 21.9375]
assert max(PROBE) - PROBE[0] == 0.5 and PROBE[8] - min(PROBE) == 0.5625
AIR = [22, 32, 42, 52, 62]
LENGTH = [18.0, 17.6, 17.3, 17.0, 16.7]
F, A0, L0 = 0.5 * 9.80665, 7.0e-6, 9.0
TK = [t + 273.15 for t in AIR]
G = [F / (A0 * (x / L0 - (x / L0) ** -2)) / 1e6 for x in LENGTH]
assert round(F, 2) == 4.90 and round(G[0], 3) == 0.400 and round(G[-1], 3) == 0.448
MX, MY = sum(TK) / 5, sum(G) / 5
SLOPE = sum((x - MX) * (y - MY) for x, y in zip(TK, G)) / sum((x - MX) ** 2 for x in TK)
ICEPT = MY - SLOPE * MX
assert round(SLOPE * 1e3, 2) == 1.17 and round(-ICEPT / SLOPE) == -49

ALT = ("Simulated readings, two graphs. (a) The probe between the strips in degrees Celsius against the time in "
       "seconds, from 0 to 240. From 22.0 it rises within 12 seconds to 22.5, then sinks slowly back to 22.06 at "
       "120 seconds, when the strips are let go. It then drops to 21.5 at 136 seconds and creeps back up to 21.94 "
       "at 240. (b) The stiffness in megapascals against the temperature in kelvin, from 290 to 340. Five dots "
       "rise from 0.400 at 295 kelvin to 0.448 at 335, along a straight line. A dashed line, the stiffness in "
       "proportion to the temperature, passes through 0.400 at 295 kelvin and reaches 0.454 at 335, above the "
       "last dot.")


@figure("t1-11-lab-readings", size=(FULL, 2.3), panels=2, alt=ALT)
def lab_readings(a, b):
    f = ph.Frame(a, (0, 240), (21.4, 22.6), box=(0, 0, 2.0, 1.6))
    f.axes("t", "T", r"\mathrm{s}", r"^\circ\mathrm{C}", xticks=[0, 60, 120, 180, 240],
           yticks=[21.4, 21.6, 21.8, 22.0, 22.2, 22.4, 22.6], grid=True, over=0.12)
    a.path([f(120, 21.4), f(120, 22.6)], color="muted", width=style.CONSTR, dash="dashed")
    a.text(f(34, 22.6), "stretch", pos="below right", gap=3)
    a.text(f(120, 22.6), "let go", pos="below right", gap=3)
    f.curve((TIME, PROBE), color="series5", width=style.CTRL)
    for t, x in zip(TIME, PROBE):
        f.point(t, x, color="series5", r=1.7)
    a.caption = "probe"
    g = ph.Frame(b, (290, 340), (0.38, 0.47), box=(0, 0, 2.0, 1.6))
    g.axes("T", r"\mu", r"\mathrm{K}", r"\mathrm{MPa}", xticks=[290, 300, 310, 320, 330, 340],
           yticks=[0.38, 0.40, 0.42, 0.44, 0.46], grid=True, over=0.12)
    g.curve(lambda t: 0.400 * t / 295.15, 290, 340, color="ink", width=style.VECTOR, dash="dashed")
    g.curve(lambda t: ICEPT + SLOPE * t, 290, 340, color="series1", width=style.VECTOR)
    for t, x in zip(TK, G):
        g.point(t, x, color="series1", r=1.9)
    b.label(g(318, 0.400 * 318 / 295.15), r"\mu \propto T", pos="above left", gap=4)
    b.caption = "stiffness"
