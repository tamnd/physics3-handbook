"""T1, Chapter 1, fig:tem-three-scales. The kelvin, Celsius and Fahrenheit scales side by side.

Three upright scales drawn in proportion to the kelvin temperature from 0 to 373.15 K, with five marks across them:
absolute zero (0 K, -273.15 °C, -459.67 °F), nitrogen boils (77 K, -196.15 °C, -321.07 °F, as in the
exercises), the triple point of water (273.16 K, 0.01 °C, 32.02 °F), a human body
(310.15 K, 37.00 °C, 98.60 °F) and water boils at one standard atmosphere (373.15 K, 100.00 °C, 212.00 °F). The
values come from theta = T - 273.15 and F = 1.8 theta + 32 (asserted). Each value sits just to the right of its scale,
and the name of each mark to the right of the three scales.
"""

from phb.figlib import FULL, figure, style

MARKS = [(0.0, "absolute zero"), (77.0, "nitrogen boils"), (273.16, "triple point of water"),
         (310.15, "human body"), (373.15, "water boils")]
S = 2.4 / 373.15                   # inches of the drawing per kelvin
XK, XC, XF = 0.0, 1.3, 2.6          # the three scales


def celsius(t):
    return t - 273.15


def fahrenheit(t):
    return 1.8 * celsius(t) + 32


VALS = [(f"{t:.2f}", f"{celsius(t):.2f}", f"{fahrenheit(t):.2f}") for t, _ in MARKS]
assert VALS == [("0.00", "-273.15", "-459.67"), ("77.00", "-196.15", "-321.07"), ("273.16", "0.01", "32.02"),
                ("310.15", "37.00", "98.60"), ("373.15", "100.00", "212.00")]
assert (310.15 - 273.16) * S > 0.2              # the labels of the triple point and the body do not touch

ALT = ("Three upright scales side by side, headed kelvin, degrees Celsius and degrees Fahrenheit, with five lines "
       "across them. Absolute zero: 0 K, minus 273.15 degrees Celsius, minus 459.67 degrees Fahrenheit. Nitrogen "
       "boils: 77 K, minus 196.15, minus 321.07. The triple point of water: 273.16 K, 0.01, 32.02. A human body: "
       "310.15 K, 37.00, 98.60. Water boils: 373.15 K, 100.00, 212.00.")


@figure("t1-01-three-scales", size=(FULL, 3.2), alt=ALT)
def three_scales(c):
    for x, head in zip((XK, XC, XF), (r"\mathrm{K}", r"^\circ\mathrm{C}", r"^\circ\mathrm{F}")):
        c.path([(x, -0.1), (x, 2.6)], color="ink", width=style.VECTOR)
        c.label((x, 2.6), head, pos="above", gap=3)
    for (t, name), vals in zip(MARKS, VALS):
        y = t * S
        c.path([(XK - 0.08, y), (XF + 0.9, y)], color="muted", width=style.CONSTR)
        for x, v in zip((XK, XC, XF), vals):
            c.label((x, y), v, pos="above right", gap=1.5)
        c.text((XF + 0.9, y), name, pos="above right", gap=1.5, size="footnotesize")
