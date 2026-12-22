"""B1, Chapter 6, fig:cok-egg-centre, Section 3 (heat in a sphere). The temperature at the centre of the model egg of
60 g (R = 2.43 cm, D = 1.5e-7 m^2/s, tau = 398 s) in water at 100 °C, from 4 °C, against the time: the full series
of eq:cok-sphere-series and its first term T = 100 - 96 x 2 exp(-t / tau). The dotted lines mark 63 °C and 85 °C
and the time tau. The asserts check the hard-boiled time of ex:cok-egg-60 (16.9 min) from both, that the two
differ by 3.5 K at tau and by less than 0.5 K after 1.5 tau."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import first_term_time, sphere, sphere_time, tau

TAU = tau(60.0)
T0, TW = 4.0, 100.0
TH = (TW - 85) / (TW - T0)
assert round(TAU * first_term_time(TH) / 60, 2) == round(TAU * sphere_time(0.0, TH) / 60, 2) == 16.93
assert round(abs(96 * (sphere(0.0, 1.0) - 2 * math.exp(-1.0))), 1) == 3.5
assert all(abs(96 * (sphere(0.0, s) - 2 * math.exp(-s))) < 0.5 for s in (1.5, 2.0, 3.0))

ALT = ("A graph of the centre temperature in degrees Celsius, from 0 to 100, against the time in minutes, from 0 to "
       "24. A solid curve stays near 4 °C for about two minutes, rises in an S shape and levels off towards "
       "100 °C. A dashed curve, the first term, starts at 0 °C at about 4.3 minutes, rises steeply and comes close to the "
       "solid curve near the time tau, 6.6 minutes, marked by a dotted vertical line. Dotted horizontal lines mark "
       "63 °C and 85 °C; the curve reaches 85 °C at about 17 minutes.")


@figure("b1-06-egg-centre", size=(4.2, 2.5), aspect="auto", alt=ALT)
def egg_centre(c):
    ph.plot_frame(c, 0, 24, 0, 100, x="t", xunit="min", y=r"T_\mathrm{c}", yunit="°C",
                  xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 20, 40, 60, 80, 100])
    # the series converges slowly near t = 0; before t = 0.05 tau the centre has not moved
    full = [(k / 10, TW + (T0 - TW) * (1.0 if 6 * k / TAU < 0.05 else sphere(0.0, 6 * k / TAU))) for k in range(241)]
    c.curve(full, color="accent")
    s0 = math.log(2 * (TW - T0) / TW)
    first = [(TAU * s / 60, TW - (TW - T0) * 2 * math.exp(-s)) for s in [s0 + k * (3.6 - s0) / 120 for k in range(121)]]
    c.curve(first, color="ink", width=0.8, dash="dashed")
    for y in (63, 85):
        c.segment((0, y), (24, y), color="muted", width=0.5, dash="dotted")
        c.label((24, y), rf"\text{{{y} °C}}", pos="below left", size="footnotesize")
    c.segment((TAU / 60, 0), (TAU / 60, 100), color="muted", width=0.5, dash="dotted")
    c.label((TAU / 60, 8), r"\tau", pos="right")
