"""F3, Chapter 6, fig:dvc-exr-grid. The four weather stations of exr:dvc-grid-wind round a town.

The stations stand 50 km east, west, north and south of the town; their winds (east, north) in m/s are E (-2.0, 6.0),
W (3.0, -5.0), N (-6.0, -1.5) and S (5.0, 2.5), drawn at 4 km per m/s. The central differences give the divergence
-9.0e-5 1/s and the curl 2.2e-4 1/s (asserted), as in the solution.
"""

import numpy as np

from phb.figlib import figure, style

D = 50.0e3
WIND = {"E": (-2.0, 6.0), "W": (3.0, -5.0), "N": (-6.0, -1.5), "S": (5.0, 2.5)}
POS = {"E": (50.0, 0.0), "W": (-50.0, 0.0), "N": (0.0, 50.0), "S": (0.0, -50.0)}
DIV = (WIND["E"][0] - WIND["W"][0]) / (2 * D) + (WIND["N"][1] - WIND["S"][1]) / (2 * D)
CURL = (WIND["E"][1] - WIND["W"][1]) / (2 * D) - (WIND["N"][0] - WIND["S"][0]) / (2 * D)
assert abs(DIV + 9.0e-5) < 1e-12 and abs(CURL - 2.2e-4) < 1e-12

ALT = ("A town at the centre and four weather stations 50 kilometres from it, to the east, west, north and south, "
       "each with an arrow of its wind. The east station has a wind toward the north, the west station toward the "
       "south, the north station toward the west and the south station toward the east and a little north, so the "
       "winds go round the town counterclockwise and lean a little inward.")


@figure("f3-06-exr-grid", size=(3.6, 2.5), alt=ALT)
def grid(c):
    k = 4.0
    c.view(-82, 82, -68, 75)
    c.segment(POS["W"], POS["E"], color="muted", width=style.CONSTR, dash="dashed")
    c.segment(POS["S"], POS["N"], color="muted", width=style.CONSTR, dash="dashed")
    c.point((0, 0), r=2.4, hollow=True)
    c.text((0, 0), "town", pos="above left", size="small")
    for name, p in POS.items():
        p = np.array(p)
        c.point(p, r=1.8)
        c.arrow(p, p + k * np.array(WIND[name]), color="accent", width=style.CURVE)
        c.label(p, name, pos={"E": "below right", "W": "above left", "N": "above right", "S": "below left"}[name],
                gap=4)
    c.label((25.0, 0.0), "50\\ \\mathrm{km}", pos="below", halo=True)
