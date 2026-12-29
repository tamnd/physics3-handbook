"""B2, Chapter 4, fig:pwp-limits, Section 1. The Carnot efficiency 1 - T_c/T_h (T1 eq:eng-carnot) and the
endoreversible efficiency 1 - sqrt(T_c/T_h) (T1 eq:eng-ca) against the temperature of the steam, for a cold side at
15.6 °C. The dots are the plants of tbl:pwp-plants: West Thurrock, 565 °C and 0.36 (T1 tbl:eng-ca, refs/curzon1975,
with its cold side at 25 °C), and the NETL designs B11A, 566 °C and 0.386, and B12A, 593 °C and 0.403 (refs/netl2019,
higher heating value). The square is the ultra-supercritical plant of refs/iea2012hele (p. 14), up to 45 percent with
steam up to 620 °C; the bar is its aim of over 50 percent with steam at 700 to 760 °C, both against the lower heating
value. The asserts check the limits of tbl:pwp-plants."""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

K0 = 273.15
TC = 15.6 + K0


def carnot(t, tc=TC):
    return 1 - tc / (t + K0)


def endo(t, tc=TC):
    return 1 - math.sqrt(tc / (t + K0))


assert [round(carnot(t), 3) for t in (566, 593)] == [0.656, 0.667]
assert [round(endo(t), 3) for t in (566, 593)] == [0.413, 0.423]
assert round(carnot(565, 25 + K0), 3) == 0.644 and round(endo(565, 25 + K0), 3) == 0.404
PLANTS = [(565, 0.36, "West Thurrock"), (566, 0.386, "subcritical"), (593, 0.403, "supercritical")]

ALT = ("A graph of efficiency, from 0.3 to 0.8, against the temperature of the steam in degrees Celsius, from 400 "
       "to 800. The upper curve, Carnot, rises from about 0.57 to about 0.73. The lower curve, endoreversible, rises "
       "from about 0.35 to about 0.48. Three dots between 565 and 593 °C lie between 0.36 and 0.40, just below the "
       "lower curve. A square at 620 °C and 0.45 marks ultra-supercritical plants. A short bar from 700 to 760 °C at "
       "0.50, with an arrow up, marks the aim of over 50 percent.")


@figure("b2-04-limits", size=(4.5, 3.0), aspect="auto", alt=ALT)
def limits(c):
    ph.plot_frame(c, 400, 800, 0.3, 0.8, x="t", xunit="°C", y=r"\eta", xticks=[400, 500, 600, 700, 800],
                  yticks=[0.3, 0.4, 0.5, 0.6, 0.7, 0.8], grid=False)
    ts = [400 + 4 * k for k in range(101)]
    c.curve([(t, carnot(t)) for t in ts], color="series1", width=1.5)
    c.curve([(t, endo(t)) for t in ts], color="series1", width=1.2, dash="dashed")
    c.text((700, carnot(700) - 0.012), "Carnot", pos="below right")
    c.text((700, endo(700) - 0.014), "endoreversible", pos="below right")
    for t, eta, _ in PLANTS:
        c.point((t, eta), color="ink")
    c.text((560, 0.36), "West Thurrock", pos="left")
    c.text((600, 0.392), "designs of 2019", pos="right")
    c.region([(612, 0.443), (628, 0.443), (628, 0.457), (612, 0.457)], color="series2", k=0.0, edge="series2",
             width=0.6)
    c.text((607, 0.45), "ultra-supercritical", pos="left")
    c.segment((700, 0.50), (760, 0.50), color="series2", width=2.0)
    c.arrow((730, 0.50), (730, 0.545), color="series2", width=style.CURVE)
    c.text((765, 0.50), "aim", pos="right")
