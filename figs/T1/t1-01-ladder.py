"""T1, Chapter 1, fig:tem-ladder. Temperatures of nature on a log scale, with k_B T in electronvolts on the top axis.

Twelve rows, from the coldest to the hottest, each a dot at log10(T/K): a gas of sodium atoms at 450 pK (Leanhardt and
others 2003), the first Bose-Einstein condensate, of rubidium, at 170 nK (Anderson and others 1995), the mixing
chamber of a dilution refrigerator at about 10 mK, the cosmic microwave background at 2.725 K (Fixsen 2009), the boiling
points of helium (4.222 K) and nitrogen (77.355 K) at one standard atmosphere, the melting point of ice (273.15 K), the
boiling point of water (373.12 K), the melting point of iron (1811 K), the surface of the Sun (5772 K, Prsa and
others 2016), the solar corona (about 1e6 K) and the core of the Sun (1.57e7 K). The top axis gives k_B T in eV:
log10(k_B T / eV) = log10(T / K) + log10(8.617e-5). Asserted: k_B T at 300 K is 0.0259 eV and in the core 1.35 keV.
"""

import math

from phb.figlib import FULL, figure, style

KB_EV = 8.617333e-5               # eV/K
ROWS = [("sodium gas, 2003", 4.5e-10), ("first condensate", 1.7e-7), ("dilution fridge", 1e-2),
        ("microwave background", 2.725), ("helium boils", 4.222), ("nitrogen boils", 77.355),
        ("ice melts", 273.15), ("water boils", 373.12), ("iron melts", 1811.0), ("Sun, surface", 5772.0),
        ("Sun, corona", 1e6), ("Sun, core", 1.57e7)]
assert all(a[1] < b[1] for a, b in zip(ROWS, ROWS[1:]))
assert round(KB_EV * 300, 4) == 0.0259 and round(KB_EV * 1.57e7 / 1e3, 2) == 1.35

L0, L1 = -10.0, 8.0               # the range of log10(T / K)
SX, DY = 0.27, 0.27               # the drawing units for one decade and for one row
SHIFT = math.log10(KB_EV)         # log10(k_B T / eV) - log10(T / K)
TOP = DY * (len(ROWS) + 0.6)

ALT = ("A chart of twelve temperatures on a logarithmic scale from 10 to the minus 10 kelvins to 10 to the 8 kelvins, "
       "one row each, from the coldest at the bottom to the hottest at the top: a gas of sodium atoms in 2003 at "
       "0.45 nanokelvin, the first Bose-Einstein condensate at 170 nanokelvins, a dilution refrigerator at about 10 "
       "millikelvins, the cosmic microwave background at 2.7 kelvins, boiling helium at 4.2, boiling nitrogen at 77, "
       "melting ice at 273, boiling water at 373, melting iron at 1811, the surface of the Sun at 5772, the corona "
       "at about a million and the core of the Sun at 16 million kelvins. A second scale along the top gives the "
       "thermal energy k_B T in electronvolts, from 10 to the minus 12 to 1000.")


def x(lg: float) -> float:
    return (lg - L0) * SX


@figure("t1-01-ladder", size=(FULL, 3.3), alt=ALT)
def ladder(c):
    # the grid of the decades and the two axes
    for d in range(-10, 9, 2):
        c.path([(x(d), 0), (x(d), TOP)], color="light", width=style.GRID)
    c.path([(x(L0), 0), (x(L1) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(x(L0), TOP), (x(L1), TOP)], color="ink", width=style.AXIS)
    for d in range(-10, 9, 2):
        c.tick((x(d), 0), (0, 1))
        c.label((x(d), 0), f"10^{{{d}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((x(L1) + 0.15, 0), r"T\ (\mathrm{K})", pos="right", gap=3)
    for e in range(-12, 4, 3):
        c.tick((x(e - SHIFT), TOP), (0, 1))
        c.label((x(e - SHIFT), TOP), f"10^{{{e}}}", pos="above", size="footnotesize", gap=2.6, tick=True)
    c.label((x(L1), TOP), r"k_\mathrm{B}T\ (\mathrm{eV})", pos="right", gap=3)
    # one row for each temperature
    for i, (name, t) in enumerate(ROWS):
        y = DY * (i + 0.8)
        c.path([(x(L0), y), (x(math.log10(t)), y)], color="muted", width=style.CONSTR, dash="dotted")
        c.point((x(math.log10(t)), y), color="accent", r=2.4)
        c.text((x(L0), y), name, pos="left", gap=4, size="footnotesize")
