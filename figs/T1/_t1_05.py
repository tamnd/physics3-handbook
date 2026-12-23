"""T1, Chapter 5: the numbers that several figures of the chapter share.

MAT: thermal conductivity k in W/(m K), density in kg/m^3 and specific heat capacity in J/(kg K) near 300 K, from
Appendix A of Bergman and co-authors (2011); the skin is from Carluccio and co-authors (2013). b(m) is the thermal
effusivity sqrt(k rho c). layers() gives the temperatures through layers in series, with the resistances of ISO 6946
for the air (0.13 indoors, 0.04 outdoors and 0.17 for a gap of 15 mm, in m^2 K/W) and glass of 4 mm.
"""

import math

MAT = {
    "skin": (0.37, 1109, 3391), "copper": (401, 8933, 385), "aluminium": (237, 2702, 903),
    "steel": (14.9, 7900, 477), "concrete": (1.4, 2300, 880), "glass": (1.4, 2500, 750), "brick": (0.72, 1920, 835),
    "oak": (0.17, 545, 2385), "cork": (0.039, 120, 1800), "foam": (0.027, 55, 1210),
}
K_AIR, K_GLASS, K_BRICK, K_WOOL = 0.0263, 1.4, 0.72, 0.038
R_IN, R_OUT, R_GAP = 0.13, 0.04, 0.17
R_PANE = 0.004 / K_GLASS


def b(m: str) -> float:
    k, rho, c = MAT[m]
    return math.sqrt(k * rho * c)


def diffusivity(m: str) -> float:
    k, rho, c = MAT[m]
    return k / (rho * c)


def contact(m1: str, t1: float, m2: str, t2: float) -> float:
    return (b(m1) * t1 + b(m2) * t2) / (b(m1) + b(m2))


def layers(rs, ti: float = 20.0, to: float = 0.0) -> list[float]:
    """The temperatures at the borders of the layers with the resistances rs (m^2 K/W), from ti to to."""
    q = (ti - to) / sum(rs)
    ts = [ti]
    for r in rs:
        ts.append(ts[-1] - q * r)
    return ts


SINGLE = layers([R_IN, R_PANE, R_OUT])
DOUBLE = layers([R_IN, R_PANE, R_GAP, R_PANE, R_OUT])
BRICK = layers([R_IN, 0.22 / K_BRICK, R_OUT])
WOOL = layers([R_IN, 0.22 / K_BRICK, 0.10 / K_WOOL, R_OUT])
assert round(SINGLE[1], 1) == 5.0 and round(DOUBLE[1], 1) == 12.5
assert [round(t[-2], 1) for t in (SINGLE, DOUBLE, BRICK, WOOL)] == [4.6, 2.3, 1.7, 0.3]
assert round(contact("skin", 33, "steel", 20), 1) == 21.8 and round(contact("skin", 33, "oak", 20), 1) == 29.3


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)
