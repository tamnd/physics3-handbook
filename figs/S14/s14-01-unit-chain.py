"""S14, Chapter 1, fig:msr-unit-chain. The change of 50 km/h to m/s as a chain of factors equal to one.

50 km/h x (1000 m / 1 km) x (1 h / 3600 s) = 13.9 m/s (ex:msr-km-h). The kilometres and the hours that cancel are
drawn in the accent and struck through.
"""

from phb.figlib import FULL, figure, style

V_KMH = 50
V_MS = V_KMH * 1000 / 3600
assert f"{V_MS:.1f}" == "13.9"

ALT = ("A row of fractions: 50 km over 1 h, times 1000 m over 1 km, times 1 h over 3600 s, equals 13.9 m/s. The "
       "units km in the first and second fractions are struck through, and so are the units h in the first and third "
       "fractions.")

# each fraction: (x of its centre, numerator (number, unit, struck), denominator (number, unit, struck))
FRACTIONS = [(0.4, ("50", "km", True), ("1", "h", True)),
             (1.5, ("1000", "m", False), ("1", "km", True)),
             (2.6, ("1", "h", True), ("3600", "s", False))]


@figure("s14-01-unit-chain", size=(4.2, 1.0), alt=ALT)
def chain(c):
    c.view(-0.1, 4.0, -0.4, 0.4)
    for x, top, bottom in FRACTIONS:
        c.path([(x - 0.32, 0), (x + 0.3, 0)], color="ink", width=style.AXIS)
        for y, (num, unit, struck) in ((0.2, top), (-0.2, bottom)):
            u = (x + 0.15, y)
            c.label((x + 0.02, y), num, pos="left", gap=0.5)
            c.label(u, f"\\mathrm{{{unit}}}", pos="center", color="accent" if struck else "ink")
            if struck:
                c.path([(u[0] - 0.1, y - 0.07), (u[0] + 0.1, y + 0.07)], color="accent", width=style.VECTOR)
    for x in (0.95, 2.05):
        c.label((x, 0), r"\times", pos="center")
    c.label((3.1, 0), "=", pos="center")
    c.label((3.22, 0), r"13.9\,\mathrm{m/s}", pos="right", gap=0.5)
