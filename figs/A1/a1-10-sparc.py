"""A1, Chapter 10, fig:mwy-sparc. The rotation curves of seven spiral and dwarf galaxies: all are flat in their outer
parts.

The speeds V_obs (km/s) against the radius R (kpc) of seven galaxies of SPARC (Lelli, McGaugh and Schombert 2016,
lelli2016), 264 points from the 21 cm line of hydrogen and from H-alpha: NGC 3198 (43 points, to 44.1 kpc), NGC 2403
(73, to 20.9 kpc), NGC 6503 (31, to 23.5 kpc), NGC 2841 (50, to 63.6 kpc), NGC 7331 (36, to 36.3 kpc), UGC 2885 (19, to
74.1 kpc) and DDO 154 (12, to 5.9 kpc). Each curve is a line through its points, with its name at its last point; NGC
3198, the galaxy of fig:mwy-ngc3198, is in the accent. Over the outer half of each curve the speed changes by less
than 15 per cent (the program checks it), while the light of each galaxy has fallen far off.
"""

import numpy as np

from _a1_10b import SPARC_NAMES, sparc
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CURVES = {n: sparc(n) for n in SPARC_NAMES}
assert sum(len(g["R_kpc"]) for g in CURVES.values()) == 264
assert [len(CURVES[n]["R_kpc"]) for n in SPARC_NAMES] == [43, 73, 31, 50, 36, 19, 12]


def outer_spread(g) -> float:
    """(max - min) / max of V_obs over the outer half of the radius of the curve."""
    v = g["V_obs"][g["R_kpc"] >= 0.5 * g["R_kpc"][-1]]
    return float((v.max() - v.min()) / v.max())


assert all(outer_spread(g) < 0.15 for g in CURVES.values()), {n: outer_spread(g) for n, g in CURVES.items()}

# where the name of each galaxy goes, from its last point: the direction and the gap
PLACE = {"NGC 3198": ("right", 3), "NGC 2403": ("right", 3), "NGC 6503": ("below right", 1),
         "NGC 2841": ("above", 3), "NGC 7331": ("right", 3), "UGC 2885": ("below", 4), "DDO 154": ("above right", 2)}

ALT = ("A graph of the rotation speed, from 0 to 350 kilometres per second, against the radius, from 0 to 80 "
       "kiloparsecs, for seven galaxies, each a line through its points with its name at the end. Each curve rises "
       "steeply in the first few kiloparsecs and then stays nearly level. The two big spirals NGC 2841 and UGC 2885 "
       "level off near 290 kilometres per second and reach 64 and 74 kiloparsecs. NGC 7331 stays near 240 to 36 "
       "kiloparsecs. NGC 3198 stays near 150 out to 44 kiloparsecs, and NGC 2403 and NGC 6503 near 130 and 115 out "
       "to about 21 and 24 kiloparsecs. The small galaxy DDO 154 rises to only 47 kilometres per second within 6 "
       "kiloparsecs and levels off too.")


@figure("a1-10-sparc", size=(FULL, 2.8), aspect="auto", alt=ALT)
def sparc_curves(c):
    f = ph.Frame(c, (0, 80), (0, 350), box=(0.0, 0.0, 4.6, 2.4))
    f.axes("R", "V", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=list(range(0, 81, 10)),
           yticks=[0, 50, 100, 150, 200, 250, 300, 350], yticklabels=["0", "", "100", "", "200", "", "300", ""],
           over=(0.15, 0.15))
    for n in SPARC_NAMES:
        g = CURVES[n]
        col = "accent" if n == "NGC 3198" else "ink"
        f.curve((g["R_kpc"], g["V_obs"]), color=col, width=style.VECTOR)
        for r, v in zip(g["R_kpc"], g["V_obs"]):
            c.point(f(r, v), color=col, r=0.8)
        pos, gap = PLACE[n]
        c.text(f(g["R_kpc"][-1], g["V_obs"][-1]), n, pos=pos, gap=gap, color=col)
