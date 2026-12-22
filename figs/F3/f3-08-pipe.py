"""F3, Chapter 8, fig:ith-pipe. A pipe that narrows, with the flow lines of a gas: the same mass through each cut.

Side view, the axis of the pipe horizontal, lengths in centimetres. The radius goes from r_1 = 2.5 cm (d_1 = 5.0 cm)
to r_2 = 1.75 cm (d_2 = 3.5 cm) along a smoothstep, r = r_1 + (r_2 - r_1)(3s^2 - 2s^3) for s = (x + 1.8)/3.6 between 0
and 1. The seven flow lines are the cut through the axis of the stream tubes that hold 1/4, 2/4 and 3/4 of the area,
at y = +-r(x) sqrt(f), and the axis: for a speed that is the same across each cut, a tube that holds the fraction f of
the area holds the fraction f of the mass flow, so the lines crowd together where the pipe is narrow. The surface for
the law, the two cuts at x = -3.6 and x = 3.6 cm and the wall between them, is in the accent. The numbers are those of
ex:ith-pipe (the program asserts each to the digits printed): A_1 = pi d_1^2/4 = 1.9635e-3 m^2, A_2 = 9.621e-4 m^2,
m-dot = rho_1 v_1 A_1 = 0.1414 kg/s, v_2 = m-dot/(rho_2 A_2) = 129.6 m/s, the liquid value v_1 (d_1/d_2)^2 = 122.4 m/s,
the fall of the density 5.5 % and the factor 1.20/1.134, about 6 %.
"""

import math

import numpy as np

from phb.figlib import figure, style

D1, D2 = 0.050, 0.035                            # m
V1, RHO1, RHO2 = 60.0, 1.20, 1.134
A1, A2 = math.pi * D1 ** 2 / 4, math.pi * D2 ** 2 / 4
MDOT = RHO1 * V1 * A1
V2 = MDOT / (RHO2 * A2)
VLIQ = V1 * (D1 / D2) ** 2
assert round(A1, 7) == 1.9635e-3 and round(A2, 7) == 9.621e-4
assert round(MDOT, 4) == 0.1414 and round(V2, 1) == 129.6 and round(VLIQ, 1) == 122.4
assert round(100 * (1 - RHO2 / RHO1), 1) == 5.5 and round(100 * (RHO1 / RHO2 - 1)) == 6
assert abs(RHO2 * V2 * A2 - MDOT) < 1e-15

R1, R2 = 100 * D1 / 2, 100 * D2 / 2              # cm
X = np.linspace(-6.0, 6.0, 601)
XC = 3.6                                         # the two cuts at -XC and XC


def radius(x):
    s = np.clip((np.asarray(x, float) + 1.8) / 3.6, 0.0, 1.0)
    return R1 + (R2 - R1) * (3 * s ** 2 - 2 * s ** 3)


FRACS = (0.25, 0.5, 0.75)
for f in FRACS:                                  # each tube holds the same share of the area at both cuts
    assert abs((radius(-XC) * math.sqrt(f)) ** 2 / radius(-XC) ** 2 - (radius(XC) * math.sqrt(f)) ** 2
               / radius(XC) ** 2) < 1e-12
assert radius(-XC) == R1 and radius(XC) == R2

ALT = ("Side view of a pipe whose diameter narrows smoothly from 5.0 cm on the left to 3.5 cm on the right. Seven flow "
       "lines with arrows run along it, the middle one on the axis, and crowd closer together in the narrow part. Two "
       "vertical cuts across the pipe, one in the wide part and one in the narrow part, and the wall between them are "
       "drawn in the accent. Under the left cut: d 1 = 5.0 cm, v 1 = 60 m/s, rho 1 = 1.20 kg/m^3. Under the right cut: "
       "d 2 = 3.5 cm, v 2 = 129.6 m/s, rho 2 = 1.134 kg/m^3. Above the middle: m dot = 0.1414 kg/s through each cut.")


@figure("f3-08-pipe", size=(4.7, 2.9), alt=ALT)
def pipe(c):
    r = radius(X)
    inside = np.abs(X) <= XC
    for sgn in (1, -1):
        c.path(np.column_stack([X[X <= -XC], sgn * r[X <= -XC]]), color="ink", width=style.CURVE)
        c.path(np.column_stack([X[X >= XC], sgn * r[X >= XC]]), color="ink", width=style.CURVE)
        c.path(np.column_stack([X[inside], sgn * r[inside]]), color="accent", width=style.CURVE)
        for f in FRACS:
            c.path(np.column_stack([X[:-12], sgn * math.sqrt(f) * r[:-12]]), color="muted", width=style.VECTOR,
                   arrow="->")
    c.path([(-6.0, 0.0), (X[-13], 0.0)], color="muted", width=style.VECTOR, arrow="->")
    for x in (-XC, XC):
        c.segment((x, -radius(x)), (x, radius(x)), color="accent", width=style.CURVE)
    y0 = -R1 - 0.35
    c.label((-XC, y0), r"d_1 = 5.0\,\mathrm{cm},\ v_1 = 60\,\mathrm{m/s}", pos="below", gap=0)
    c.label((-XC, y0 - 0.62), r"\rho_1 = 1.20\,\mathrm{kg/m^3}", pos="below", gap=0)
    c.label((XC, y0), rf"d_2 = 3.5\,\mathrm{{cm}},\ v_2 = {V2:.1f}\,\mathrm{{m/s}}", pos="below", gap=0)
    c.label((XC, y0 - 0.62), rf"\rho_2 = {RHO2:.3f}\,\mathrm{{kg/m^3}}", pos="below", gap=0)
    c.text((0.0, R1 + 0.35), rf"$\dot{{m}} = {MDOT:.4f}\,\mathrm{{kg/s}}$ through each cut", pos="above", gap=0)
