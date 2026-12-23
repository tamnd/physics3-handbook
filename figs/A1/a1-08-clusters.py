"""A1, Chapter 8, fig:hrd-clusters. The HR diagrams of the Pleiades, the Hyades and M67: absolute magnitude M_G against
the colour BP-RP from Gaia DR3, for the members of Gaia Collaboration, Babusiaux et al. (2018), tables A1a and A1b
(data/A1/gaia-dr3-clusters). M_G = G minus the distance modulus of each cluster (5.667, 3.389, 9.726). No correction
for dust. The grey line is the main sequence of the mean dwarfs of Pecaut and Mamajek (2013). The dashed line is a
sketch of the turn-off: the age of Babusiaux et al. (log t = 8.04, 8.90, 9.54) gives the mass by eq:hrd-turn-off-mass,
L = M^3.5 the luminosity, and the mean dwarf of that luminosity the M_G (turn_off_mg of _a1_08): -0.80, 1.07, 3.05.

The program checks the facts quoted in sec:hrd-lifetimes: the brightest member of the Pleiades in the list has
M_G = -0.46 and no member is a giant (redder than 0.8 and brighter than M_G = 2); the Hyades have two giants near
M_G = 0 at BP-RP 1.2; M67 has stars brighter than M_G = 0 (its giants) and its bluest stars of the main sequence
brighter than M_G = 3.5 sit near BP-RP 0.7.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

NAMES = ["Pleiades", "Hyades", "M67"]
DATA = {n: t.cluster(n) for n in NAMES}
TO = {n: t.turn_off_mg(n) for n in NAMES}
assert abs(min(p[1] for p in DATA["Pleiades"]) + 0.46) < 0.01
assert not [p for p in DATA["Pleiades"] if p[0] > 0.8 and p[1] < 2.0]
assert len([p for p in DATA["Hyades"] if 1.1 < p[0] < 1.3 and -0.2 < p[1] < 0.3]) == 2
assert len([p for p in DATA["M67"] if p[1] < 0.0]) >= 5
assert abs(TO["Pleiades"] + 0.80) < 0.02 and abs(TO["Hyades"] - 1.07) < 0.02 and abs(TO["M67"] - 3.05) < 0.02
AGES = {"Pleiades": "110 million years", "Hyades": "790 million years", "M67": "3.5 billion years"}
for n in NAMES:
    a = 10 ** t.CLUSTER_LOG_AGE[n]
    assert abs(float(AGES[n].split()[0]) * (1e6 if "million" in AGES[n] else 1e9) / a - 1) < 0.02
XR, YR = (-0.5, 3.5), (14.0, -3.0)
W, GAP, H = 1.5, 0.25, 3.0

ALT = ("Three HR diagrams side by side, absolute magnitude in the Gaia G band from 14 at the bottom to minus 3 at "
       "the top, against the colour BP minus RP from minus 0.5 to 3.5. A grey line, the mean main sequence, runs "
       "from the upper left to the lower right in each. The Pleiades, 110 million years: the dots follow the line "
       "from the faint red end up to the bluest and brightest stars near magnitude minus 0.5; the dashed turn-off "
       "line lies just above the top, at minus 0.8. The Hyades, 790 million years: the dots follow the line up to "
       "about magnitude 1, near the dashed line, and two giants sit apart at the upper right, near magnitude 0 and "
       "colour 1.2. M67, 3.5 billion years: the main sequence stops near magnitude 3, at the dashed line, where a "
       "branch turns to the right and up towards a group of giants at magnitude 0 to minus 2 and colour 1.2 to 2.")


@figure("a1-08-clusters", size=(5.3, 3.6), aspect="auto", alt=ALT)
def clusters(c):
    ms = [(d["bprp"], d["mg"]) for d in t.dwarfs() if d["bprp"] is not None and d["mg"] is not None]
    for k, n in enumerate(NAMES):
        x0 = k * (W + GAP)
        f = ph.Frame(c, XR, YR, box=(x0, 0.0, x0 + W, H))
        f.axes(r"G_\mathrm{BP} - G_\mathrm{RP}" if k == 2 else "", r"M_G" if k == 0 else "", "", "",
               xticks=[0, 1, 2, 3], yticks=[12, 8, 4, 0],
               yticklabels=None if k == 0 else ["", "", "", ""], grid=False, over=(0.08, 0.1))
        c.path([f(*p) for p in ms if XR[0] <= p[0] <= XR[1] and YR[1] <= p[1] <= YR[0]], color="muted",
               width=style.VECTOR)
        for x, y in DATA[n]:
            if XR[0] <= x <= XR[1] and YR[1] <= y <= YR[0]:
                c.point(f(x, y), color="series1", r=0.55)
        c.path([f(XR[0], TO[n]), f(XR[1], TO[n])], color="ink", width=style.CTRL, dash="dashed")
        c.text(f(1.5, YR[1]) + (0, 0.62), r"\strut " + n, pos="above", gap=1, size="footnotesize")
        c.text(f(1.5, YR[1]) + (0, 0.36), AGES[n], pos="above", gap=1, size="footnotesize")
