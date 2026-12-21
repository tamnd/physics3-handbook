"""E1, Chapter 4, fig:pot-air-energy. The energy per volume of a field in air, from fair weather to breakdown
(est:pot-storm-energy).

u_E = eps0 E^2/2 (eq:pot-energy-density) on log scales: a straight line of slope 2. Fair weather, E = 100 V/m:
4.4e-8 J/m^3. A thundercloud, 1e5 V/m: 0.044 J/m^3. The breakdown field of air, 3e6 V/m: 40 J/m^3, where the line
ends, since air can hold no stronger field. Petrol holds about 3e10 J/m^3 of chemical energy (the text), almost a
billion times more than air at breakdown.
"""

import math

from _e1_04 import EB, EPS0

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def u(e):
    return EPS0 * e * e / 2


POINTS = [(100.0, "fair weather", "below right"), (1e5, "thundercloud", "below right"),
          (EB, "breakdown of air", "below right")]
PETROL = 3e10
assert round(u(100) * 1e8, 1) == 4.4 and round(u(1e5), 3) == 0.044 and round(u(EB)) == 40
assert 7e8 < PETROL / u(EB) < 1e9                              # "almost a billion times"

ALT = ("A graph on logarithmic scales of the energy per volume of the electric field in air, from 10 to the minus 10 "
       "to 10 to the 11 joules per cubic metre, against the field, from 10 to 10 to the 7 volts per metre. A straight "
       "rising line of slope 2 carries three dots: fair weather, 100 volts per metre and 4.4 times 10 to the minus 8 "
       "joules per cubic metre; a thundercloud, 10 to the 5 volts per metre and 0.044 joules per cubic metre; and the "
       "breakdown of air, 3 million volts per metre and 40 joules per cubic metre, where the line ends. A dashed "
       "level line near the top marks petrol, 3 times 10 to the 10 joules per cubic metre.")


def pw(k):
    return "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")


@figure("e1-04-air-energy", size=(WIDE, 2.5), alt=ALT)
def air_energy(c):
    f = ph.Frame(c, (1, 7), (-10, 11), box=(0, 0, 3.0, 2.2))
    f.axes("E", "u_E", "V/m", "J/m^3", xticks=range(1, 8), yticks=range(-10, 12, 3),
           xticklabels=[pw(k) for k in range(1, 8)], yticklabels=[pw(k) for k in range(-10, 12, 3)])
    f.curve(lambda x: math.log10(u(10 ** x)), 1, math.log10(EB), color="accent", n=50)
    c.path([f(math.log10(EB), -10), f(math.log10(EB), 11)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([f(1, math.log10(PETROL)), f(7, math.log10(PETROL))], color="ink", width=style.CTRL, dash="dashed")
    c.text(f(1.2, math.log10(PETROL)), "petrol", pos="below right", size="footnotesize")
    for e, words, pos in POINTS:
        x, y = math.log10(e), math.log10(u(e))
        f.point(x, y, color="accent")
        c.text(f(x, y), words, pos=pos, size="footnotesize")
    c.label(f(math.log10(EB), math.log10(u(EB))), r"40\ \mathrm{J/m^3}", pos="above left", color="accent",
            size="footnotesize")
