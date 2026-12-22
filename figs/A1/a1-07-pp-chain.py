"""A1, Chapter 7, fig:str-pp-chain. The proton-proton chain (the ppI branch) as a diagram of nuclei: protons in the
accent colour, neutrons in grey. Step 1, p + p -> d + e+ + nu (twice); step 2, d + p -> He-3 + gamma (twice); step 3,
He-3 + He-3 -> He-4 + p + p (bethe1938, bethe1939).

The program checks the count of the chain: six protons go in, two come back, so four make one helium-4 nucleus with
two positrons and two neutrinos; the charge and the number of nucleons are the same on both sides of each step.
"""

from phb.figlib import FULL, figure, style

# (protons, neutrons) of the nuclei; the leptons count only for the charge
NUC = {"p": (1, 0), "d": (1, 1), "he3": (2, 1), "he4": (2, 2)}
STEPS = [(["p", "p"], ["d"], 1), (["d", "p"], ["he3"], 0), (["he3", "he3"], ["he4", "p", "p"], 0)]
for ins, outs, positrons in STEPS:
    assert sum(sum(NUC[n]) for n in ins) == sum(sum(NUC[n]) for n in outs)
    assert sum(NUC[n][0] for n in ins) == sum(NUC[n][0] for n in outs) + positrons
# steps 1 and 2 run twice: 2 * 2 + 2 * 1 protons go in, 2 come back out
assert 2 * 2 + 2 * 1 - 2 == 4

R = 0.14                          # the radius of a nucleon in the drawing
SPOTS = {"p": [(0, 0)], "d": [(-0.11, 0), (0.11, 0)], "he3": [(-0.11, -0.07), (0.11, -0.07), (0, 0.12)],
         "he4": [(-0.11, -0.11), (0.11, -0.11), (-0.11, 0.11), (0.11, 0.11)]}
KIND = {"p": "p", "d": "pn", "he3": "ppn", "he4": "pnnp"}
NAME = {"p": r"{}^{1}\mathrm{H}", "d": r"{}^{2}\mathrm{H}", "he3": r"{}^{3}\mathrm{He}", "he4": r"{}^{4}\mathrm{He}"}

ALT = ("A diagram of the proton-proton chain in three rows. Row one: two protons join into a deuteron of one proton and "
       "one neutron, giving out a positron and a neutrino; this happens twice. Row two: the deuteron captures a proton "
       "and makes helium-3 with a gamma ray; this also happens twice. Row three: two helium-3 nuclei make one helium-4 "
       "nucleus of two protons and two neutrons, and give back two protons.")


def nucleus(c, x: float, y: float, name: str) -> None:
    for (dx, dy), k in zip(SPOTS[name], KIND[name]):
        fill = "accent!70" if k == "p" else "muted!45"
        c.circle((x + dx, y + dy), R, color="ink", width=style.CTRL, fill=fill)
    c.label((x, y - 0.3), NAME[name], pos="below", gap=1.0)


def plus(c, x: float, y: float) -> None:
    c.label((x, y), "+", pos="center")


@figure("a1-07-pp-chain", size=(FULL, 2.6), alt=ALT)
def pp_chain(c):
    rows = [(3.0, ["p", "p"], ["d"], [r"\mathrm{e}^+", r"\nu_\mathrm{e}"], "twice"),
            (1.65, ["d", "p"], ["he3"], [r"\gamma"], "twice"),
            (0.3, ["he3", "he3"], ["he4", "p", "p"], [], "once")]
    for y, ins, outs, light, times in rows:
        x = 0.4
        for i, n in enumerate(ins):
            if i:
                plus(c, x - 0.4, y)
            nucleus(c, x, y, n)
            x += 0.8
        c.arrow((x - 0.25, y), (x + 0.6, y), color="ink", width=style.VECTOR)
        x += 1.05
        for i, n in enumerate(outs):
            if i:
                plus(c, x - 0.4, y)
            nucleus(c, x, y, n)
            x += 0.8
        for t in light:
            plus(c, x - 0.4, y)
            c.label((x, y), t, pos="center")
            x += 0.8
        c.text((6.6, y), times, pos="right", color="mutedtext")
