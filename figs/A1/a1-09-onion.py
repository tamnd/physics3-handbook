"""A1, Chapter 9, fig:die-onion. The layers of a massive star at the end of silicon burning, not to scale: an iron
core at the centre, wrapped in shells of silicon, oxygen (with neon and magnesium), carbon, helium and hydrogen, as
concentric rings; each shell burns at its inner edge, drawn as a thin accent line (woosley2002). A wedge is cut away
so that the layers show; the iron core is labelled with its mass of about 1.4 solar masses and its size of a few
thousand kilometres.

The program draws only a diagram and checks the order of the layers, from the heaviest at the centre outward.
"""

import math

import numpy as np

from phb.figlib import figure, style

LAYERS = [("hydrogen", 2.25), ("helium", 1.75), ("carbon", 1.35), ("oxygen, neon", 1.0), ("silicon", 0.68),
          ("iron", 0.38)]
Z = {"hydrogen": 1, "helium": 2, "carbon": 6, "oxygen, neon": 8, "silicon": 14, "iron": 26}
assert [Z[n] for n, _ in LAYERS] == sorted(Z[n] for n, _ in LAYERS)
SHADE = ["accent!8", "accent!18", "accent!30", "accent!44", "accent!60", "muted!70"]

ALT = ("A diagram, not to scale, of a massive star at the end of its life, as nested rings with a slice cut out. "
       "From the outside in: hydrogen, helium, carbon, oxygen and neon, silicon, and at the centre an iron core of "
       "about 1.4 solar masses, a few thousand kilometres across. A thin line at the inner edge of each shell marks "
       "where it burns.")


def disk(r: float, a0: float, a1: float, n: int = 160):
    t = np.linspace(a0, a1, n)
    return [(0.0, 0.0)] + [(r * math.cos(a), r * math.sin(a)) for a in t] + [(0.0, 0.0)]


@figure("a1-09-onion", size=(4.25, 2.6), alt=ALT)
def onion(c):
    a0, a1 = math.radians(40), math.radians(360)
    for (name, r), shade in zip(LAYERS, SHADE):
        c.polygon(disk(r, a0, a1), fill=shade, color="ink", width=style.CTRL)
    for (name, r), (_, r_in) in zip(LAYERS[:-1], LAYERS[1:]):
        t = np.linspace(a0, a1, 160)
        c.path([(r_in * math.cos(a), r_in * math.sin(a)) for a in t], color="accent", width=style.CURVE)
    for k, (name, r) in enumerate(LAYERS):
        r_in = LAYERS[k + 1][1] if k + 1 < len(LAYERS) else 0.0
        mid = (r + r_in) / 2
        a = -math.radians(10 + 10 * k)          # one ray from the centre for each layer, so no two leaders cross
        y = 2.45 * math.sin(a)
        c.path([(mid * math.cos(a), mid * math.sin(a)), (2.45 * math.cos(a), y), (2.7, y)], color="ink",
               width=style.CONSTR)
        c.text((2.75, y), name if name != "iron" else "iron core", pos="right", gap=0)
    c.text((-1.9, -2.2), "not to scale", pos="center", color="muted")
