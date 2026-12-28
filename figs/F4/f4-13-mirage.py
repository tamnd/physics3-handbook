"""F4, Chapter 13, fig:var-mirage. A mirage over a hot road: rays in the hot layer are parabolas.

The air touches the road at 45 C and is at 25 C above a layer h = 0.20 m thick. With n - 1 = 2.93e-4 at 0 C, going
as 1/T, n - 1 is 2.684e-4 above the layer and 2.516e-4 at the road, Delta n = 1.69e-5. Across the layer n^2 grows in
proportion to the height, so a ray there has the same y'' = (n_top^2 - n_road^2)/(2 h C^2) = 8.4e-5 per metre
everywhere, with C = n_top cos(alpha) from eq:var-ray-layers.
(a) 10^4 (n - 1) against the height, 0 to 40 cm, with the layer shaded.
(b) Rays from an eye 1.5 m up at 0.20, 0.25, 0.30 and 0.40 degrees below the level, out to 560 m: straight above
the layer, parabolas in it. The first three turn at 12.8, 8.7 and 3.7 cm and go back up; the last reaches the road
223 m ahead. The heights are stretched about 100 times against the lengths.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N0, T0 = 2.93e-4, 273.15
N_TOP, N_ROAD = 1 + N0 * T0 / 298.15, 1 + N0 * T0 / 318.15
HL, EYE, XMAX = 0.20, 1.5, 560.0
ANGLES = (0.20, 0.25, 0.30, 0.40)
assert round((N_TOP - 1) * 1e4, 3) == 2.684 and round((N_ROAD - 1) * 1e4, 3) == 2.516
assert round((N_TOP - N_ROAD) * 1e5, 2) == 1.69 and round(math.degrees(math.sqrt(2 * (N_TOP - N_ROAD))), 3) == 0.333


def n_at(y):
    y = np.asarray(y, float)
    return np.where(y < HL, np.sqrt(N_ROAD ** 2 + (N_TOP ** 2 - N_ROAD ** 2) * np.clip(y, 0, HL) / HL), N_TOP)


def ray(deg):
    """The points of the ray from the eye down at deg below the level, and its lowest height (or 0 at the road)."""
    s = math.tan(math.radians(deg))
    k = (N_TOP ** 2 - N_ROAD ** 2) / (2 * HL * (N_TOP * math.cos(math.radians(deg))) ** 2)
    xe = (EYE - HL) / s
    ymin = HL - s * s / (2 * k)
    if ymin <= 0:
        xr = xe + (s - math.sqrt(s * s - 2 * k * HL)) / k
        u = np.linspace(0, xr - xe, 60)
        xs = np.concatenate([[0.0], xe + u])
        ys = np.concatenate([[EYE], HL - s * u + 0.5 * k * u * u])
        return xs, ys, 0.0, xr, k
    span = 2 * s / k
    u = np.linspace(0, span, 120)
    xs = np.concatenate([[0.0], xe + u, [XMAX]])
    ys = np.concatenate([[EYE], HL - s * u + 0.5 * k * u * u, [HL + s * (XMAX - xe - span)]])
    return xs, ys, ymin, xe + span, k


RAYS = [ray(d) for d in ANGLES]
assert [round(r[2] * 100, 1) for r in RAYS[:3]] == [12.8, 8.7, 3.7] and round(RAYS[3][3]) == 223
assert all(round(r[4] * 1e5, 1) == 8.4 for r in RAYS)

ALT = ("(a) A graph of the index of the air, as ten thousand times n minus 1, against the height up to 40 "
       "centimetres. In the shaded hot layer, 20 centimetres thick, it grows from 2.52 at the road to 2.68 at the "
       "top, and stays at 2.68 above. (b) The road, the hot layer over it, and four rays from an eye 1.5 metres "
       "up, going down at small angles. The three gentlest bend in the layer and go back up without touching the "
       "road; the steepest reaches the road. The heights are stretched a hundred times.")


@figure("f4-13-mirage", size=(FULL, 2.5), panels=2, ratios=(0.85, 1.5), share=False, alt=ALT)
def mirage(a, b):
    f = ph.Frame(a, (2.45, 2.75), (0, 40), box=(0, 0, 1.7, 2.2))
    a.region(f.pts([2.45, 2.75, 2.75, 2.45], [0, 0, 20, 20]), color="accent", k=0.88)
    f.axes("10^4(n - 1)", "y", "", "cm", xticks=(2.5, 2.6, 2.7), yticks=(0, 10, 20, 30, 40))
    ys = np.linspace(0, 40, 201)
    f.curve(((n_at(ys / 100) - 1) * 1e4, ys), color="accent")
    a.caption = "index of the air"

    g = ph.Frame(b, (0, XMAX), (0, 1.6), box=(0, 0, 3.6, 2.2))
    b.region(g.pts([0, XMAX, XMAX, 0], [0, 0, HL, HL]), color="accent", k=0.88)
    g.axes("x", "y", "m", "m", xticks=(0, 100, 200, 300, 400, 500), yticks=(0, 0.5, 1.0, 1.5), grid=False)
    for d, (xs, ys_, ymin, xend, _) in zip(ANGLES, RAYS):
        g.curve((xs, ys_), color="ink", width=style.VECTOR)
        if ymin > 0:
            b.label(g(XMAX, ys_[-1]), f"{d:.2f}^\\circ", pos="right", size="small", gap=2)
        else:
            g.point(xend, 0.0, r=2.0)
            xl = 150.0
            b.label(g(xl, EYE - math.tan(math.radians(d)) * xl), f"{d:.2f}^\\circ", pos="below left", size="small",
                    gap=2)
    g.point(0, EYE, r=2.4)
    b.label(g(0, EYE), "eye", math=False, pos="above right", gap=3)
    b.label(g(70, 0.1), "hot layer", math=False, pos="center", size="small")
    b.caption = "rays from the eye"
