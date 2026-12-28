"""E2, Chapter 1, fig:ckt-meter-loading. The reading of a 10 Mohm meter on a divider of two equal resistors R.

The divider is across 10.0 V, so the true voltage across the lower resistor is 5.00 V for every R. The meter puts
R_in = 10 Mohm in parallel with the lower resistor, and reads V = 10.0 R' /(R + R') with R' = R R_in/(R + R_in). R
runs from 1 kohm to 100 Mohm on a log scale. Up to 100 kohm the reading is within 0.5 % of 5.00 V; at 1 Mohm it is
4.76 V (Example ex:ckt-meter-divider); at R = R_in (dotted) it is a third of the source; and at 100 Mohm it is
0.833 V, a sixth of the true voltage.
"""

from _e2_01 import log_axis

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

VS, R_IN = 10.0, 1.0e7           # V, ohm


def reading(lg: float) -> float:
    """The reading (V) for R = 10^lg ohm."""
    r = 10.0 ** lg
    rp = r * R_IN / (r + R_IN)
    return VS * rp / (r + rp)


assert abs(reading(6) - 4.7619) < 1e-4 and abs(reading(7) - VS / 3) < 1e-12 and abs(reading(8) - 5.0 / 6) < 1e-9
assert 1 - reading(5) / 5.0 < 0.005

ALT = ("A graph of the reading of the meter in volts, from 0 to 6, against the resistance R of each half of the "
       "divider on a logarithmic scale, from 1 kilohm to 100 megohms. A dashed level line at 5.00 volts is the true "
       "voltage. The solid curve of the reading stays on it up to about 100 kilohms, is at 4.76 volts at 1 megohm, "
       "falls to a third of the 10 volt source at 10 megohms, where R equals R in, and to 0.83 volts at 100 megohms.")


@figure("e2-01-meter-loading", size=(WIDE, 2.4), alt=ALT)
def meter_loading(c):
    f = ph.Frame(c, (3, 8), (0, 6), box=(0, 0, 3.2, 2.0))
    f.axes("", "V", "", "V", xticks=[], yticks=[0, 1, 2, 3, 4, 5, 6])
    log_axis(c, f, 3, 8, 0, names={3: r"1\ \mathrm{k}\Omega", 4: r"10\ \mathrm{k}\Omega",
                                   5: r"100\ \mathrm{k}\Omega", 6: r"1\ \mathrm{M}\Omega",
                                   7: r"10\ \mathrm{M}\Omega", 8: r"100\ \mathrm{M}\Omega"})
    c.label(f(8, 0) + (0.3, 0), "R", pos="right", gap=3)
    f.curve(([3, 8], [5.0, 5.0]), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(3.1, 5.0), "true voltage", pos="above right", size="footnotesize")
    f.curve(reading, 3, 8)
    # R = R_in, where the reading is a third of the source
    c.path([f(7, 0), f(7, 6)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(7, 5.5), r"R = R_\mathrm{in}", pos="left", size="footnotesize")
    f.point(6, reading(6))
    c.label(f(6, reading(6)), r"4.76\ \mathrm{V}", pos="below left", size="footnotesize")
    f.point(8, reading(8))
    c.label(f(8, reading(8)), r"0.83\ \mathrm{V}", pos="below left", size="footnotesize")
    c.text(f(7.3, 3.6), "reading", pos="right", size="footnotesize", color="accent")
