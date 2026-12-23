"""B1, Chapter 6, fig:cok-wave, Section 5 (standing waves and hot spots). The standing wave of eq:cok-standing in
front of a metal wall at x = 0, E / E0 = 2 sin(2 pi x / lambda) cos(omega t), from x = 0 to 1.5 lambda. (a) The field
at omega t = 0, pi/3 and 2 pi/3. (b) The mean over a period of E^2, 2 E0^2 sin^2(2 pi x / lambda), with its peaks at
lambda/4, 3 lambda/4 and 5 lambda/4: the hot spots, lambda/2 apart. With f = 2.45 GHz, lambda / 2 = 6.12 cm."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

LAM = 2.99792458e8 / 2.45e9
assert round(100 * LAM, 2) == 12.24 and round(50 * LAM, 2) == 6.12
PHASES = [(0.0, "series1", r"\omega t = 0"), (math.pi / 3, "series2", r"\pi/3"), (2 * math.pi / 3, "series3",
                                                                                     r"2\pi/3")]

ALT = ("Two graphs against x over lambda, from 0 to 1.5. (a) E over E_0, from minus 2 "
       "to 2: three sine curves with zeros at 0, 0.5, 1 and 1.5, of heights 2, 1 and minus 1, for omega t = 0, pi "
       "over 3 and 2 pi over 3. (b) The mean of E squared over E_0 squared, from 0 to 2: a row of three humps that "
       "touch zero at 0, 0.5, 1 and 1.5 and peak at 2 at 0.25, 0.75 and 1.25. An arrow between two peaks is marked "
       "lambda over 2.")


@figure("b1-06-wave", size=(4.5, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def wave(a, b):
    xs = [1.5 * k / 240 for k in range(241)]
    ph.plot_frame(a, 0, 1.5, -2, 2, x=r"x/\lambda", y=r"E/E_0", xticks=[0, 0.5, 1, 1.5], yticks=[-2, -1, 0, 1, 2])
    a.path([(0, 0), (1.5, 0)], color="ink", width=0.5)
    for ph_, col, name in PHASES:
        a.curve([(x, 2 * math.sin(2 * math.pi * x) * math.cos(ph_)) for x in xs], color=col)
    a.label((0.36, 1.9), r"\omega t = 0", pos="right", size="footnotesize", color="series1")
    a.label((0.75, -1.0), r"\pi/3", pos="below", size="footnotesize", color="series2")
    a.label((0.75, 1.0), r"2\pi/3", pos="above", size="footnotesize", color="series3")
    a.caption = "the field"
    ph.plot_frame(b, 0, 1.5, 0, 2.6, x=r"x/\lambda", y=r"\overline{E^2}/E_0^2", xticks=[0, 0.5, 1, 1.5],
                  yticks=[0, 1, 2])
    b.region([(0, 0)] + [(x, 2 * math.sin(2 * math.pi * x) ** 2) for x in xs] + [(1.5, 0)], color="light", k=0.3)
    b.curve([(x, 2 * math.sin(2 * math.pi * x) ** 2) for x in xs], color="ink")
    b.arrow((0.25, 2.3), (0.75, 2.3), color="ink", width=0.6)
    b.arrow((0.75, 2.3), (0.25, 2.3), color="ink", width=0.6)
    b.label((0.5, 2.3), r"\lambda/2", pos="above", size="footnotesize")
    b.caption = "the mean of $E^2$"
