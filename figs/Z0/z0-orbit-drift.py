"""Z0, the gallery of the physics kit (docs/figures.md): a plot of the output of a simulation. The program
sims/M1/orbit integrates two bodies by velocity Verlet for 1000 orbits; the figure reads its CSV files with
ph.read_table. The plan of M1 has this figure in Chapter 12 as orbit-energy-drift."""

import json
import os

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "orbit", "out")
SCALE = 1e9         # the energy error in parts in 10^9


@figure("z0-orbit-drift", size=(FULL, 2.1), panels=2, ratios=(1, 1.9), aspect="auto", share=False,
        alt="Left: the two bodies of the simulation orbit on ellipses about their centre of mass. Right: the "
            "relative error of the energy in each of 1000 orbits stays between 0 and about 6.4 parts in a billion, "
            "with no growth, under the limit of 1 part in 10^8.")
def orbit_drift(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert run["method"] == "verlet" and run["orbits"] == 1000
    assert run["max_energy"] < 1e-8 and run["max_angular"] < 1e-8      # the test of sims/M1/orbit

    track = ph.read_table(os.path.join(OUT, "track.csv"))
    a.aspect = "equal"
    for x, y, color in (("x1", "y1", "ink"), ("x2", "y2", "accent")):
        a.curve(np.stack([track[x], track[y]], axis=1), color=color)
    a.point((track["x1"][0], track["y1"][0]), r=3.2, label="m_1", pos="left")
    a.point((track["x2"][0], track["y2"][0]), r=2.2, color="accent", label="m_2", pos="right")
    a.point((0, 0), r=1.4, color="muted")
    a.caption = "one orbit"

    drift = ph.read_table(os.path.join(OUT, "drift.csv"))
    n = drift["orbit"]
    lo, hi = SCALE * drift["de_min"], SCALE * drift["de_max"]
    ph.plot_frame(b, 0, 1000, -1, 11, x="", y=r"10^{9}\,\Delta E/|E_0|", xticks=[0, 250, 500, 750, 1000],
                  yticks=[0, 2, 4, 6, 8, 10])
    b.label((1060, -1), "orbit", pos="right", gap=3, math=False)         # a word: the sidecar translates it
    b.region(list(zip(n, hi, strict=True)) + list(zip(n[::-1], lo[::-1], strict=True)), k=0.75)
    b.curve(list(zip(n, lo, strict=True)), width=0.6)
    b.curve(list(zip(n, hi, strict=True)), width=0.6)
    b.path([(0, 10), (1000, 10)], color="muted", dash="dashed", width=0.6)     # the limit of the test
    b.label((1000, 10), r"10^{-8}", pos="above left", color="muted", size="footnotesize")
    b.caption = "the energy error in each orbit"
