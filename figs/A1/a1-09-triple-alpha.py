"""A1, Chapter 9, fig:die-triple-alpha. The triple alpha process as a diagram of nuclei, protons in the accent colour
and neutrons in grey, in three rows: He-4 + He-4 -> Be-8 (which breaks apart again in about 1e-16 s, kondev2021);
Be-8 + He-4 -> C-12 + gamma; C-12 + He-4 -> O-16 + gamma.

The program checks the count of each step (protons and nucleons the same on both sides) and the energy of the text:
3 x 4.002602 u - 12 u = 0.0078 u, which is 7.27 MeV and 0.065 percent of the mass.
"""

import math

from phb.figlib import FULL, figure, style

U_MEV = 931.49410242          # MeV in 1 u (CODATA 2018)
M_HE4 = 4.002602              # u, the mass of the atom of helium 4 (AME2020)
NUC = {"he4": (2, 2), "be8": (4, 4), "c12": (6, 6), "o16": (8, 8)}
STEPS = [(["he4", "he4"], ["be8"]), (["be8", "he4"], ["c12"]), (["c12", "he4"], ["o16"])]
for ins, outs in STEPS:
    assert sum(NUC[n][0] for n in ins) == sum(NUC[n][0] for n in outs)
    assert sum(sum(NUC[n]) for n in ins) == sum(sum(NUC[n]) for n in outs)
DM = 3 * M_HE4 - 12.0
assert round(DM, 4) == 0.0078 and round(DM * U_MEV, 2) == 7.27 and round(100 * DM / (3 * M_HE4), 3) == 0.065

R = 0.085                      # the radius of a nucleon in the drawing
NAME = {"he4": r"{}^{4}\mathrm{He}", "be8": r"{}^{8}\mathrm{Be}", "c12": r"{}^{12}\mathrm{C}",
        "o16": r"{}^{16}\mathrm{O}"}


def spots(n: int):
    """n nucleons packed in a small cluster: rings of 1, 6 and 12 around the middle, in a fixed order."""
    out = [(0.0, 0.0)]
    for ring, count in ((1, 6), (2, 12)):
        for k in range(count):
            a = 2 * math.pi * k / count + 0.3 * ring
            out.append((ring * 1.9 * R * math.cos(a), ring * 1.9 * R * math.sin(a)))
    return out[:n]


ALT = ("A diagram of the triple alpha process in three rows. Row one: two helium-4 nuclei, each of two protons and "
       "two neutrons, join into beryllium-8, which breaks apart again in about 10 to the minus 16 seconds. Row two: "
       "beryllium-8 takes up a third helium-4 nucleus and becomes carbon-12, giving out a gamma ray. Row three: "
       "carbon-12 takes up a fourth helium-4 nucleus and becomes oxygen-16, giving out a gamma ray.")


def nucleus(c, x: float, y: float, name: str) -> float:
    z, nn = NUC[name]
    pts = spots(z + nn)
    for i, (dx, dy) in enumerate(pts):
        fill = "accent!70" if i % 2 == 0 else "muted!45"
        c.circle((x + dx, y + dy), R, color="ink", width=style.CTRL, fill=fill)
    half = max(math.hypot(dx, dy) for dx, dy in pts) + R
    c.label((x, y - half), NAME[name], pos="below", gap=1.0)
    return half


@figure("a1-09-triple-alpha", size=(4.6, 2.5), alt=ALT)
def triple_alpha(c):
    rows = [(2.6, ["he4", "he4"], "be8", None, r"\text{breaks apart in }\sim 10^{-16}\,\mathrm{s}"),
            (1.3, ["be8", "he4"], "c12", r"\gamma", None),
            (0.0, ["c12", "he4"], "o16", r"\gamma", None)]
    for y, ins, out, light, note in rows:
        x = 0.3
        for i, n in enumerate(ins):
            if i:
                c.label((x - 0.32, y), "+", pos="center")
            nucleus(c, x, y, n)
            x += 0.75
        c.arrow((x - 0.3, y), (x + 0.45, y), color="ink", width=style.VECTOR)
        x += 0.95
        nucleus(c, x, y, out)
        if light:
            c.label((x + 0.6, y), "+", pos="center")
            c.label((x + 0.95, y), light, pos="center")
        if note:
            c.label((x + 0.45, y), note, pos="right", color="mutedtext")
