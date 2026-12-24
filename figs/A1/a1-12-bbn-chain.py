"""A1, Chapter 12, fig:bbg-bbn-chain. The main reactions of the first minutes, which build helium and a trace of
lithium from neutrons and protons, through deuterium.

The reactions are those of the network of Big-Bang nucleosynthesis in the review of the Particle Data Group
(navas2024) and in fields2020, cut to the ones the text names:
    p + n -> D + gamma;  D + p -> 3He + gamma;  D + D -> 3He + n;  D + D -> T + p;  T + D -> 4He + n;
    3He + n -> T + p;  4He + T -> 7Li + gamma;  4He + 3He -> 7Be + gamma;  7Be + e- -> 7Li + nu.
Each nuclide sits in a column by its mass number A (1, 2, 3, 4, 7). Every path to helium goes through deuterium,
which photons break up until about 190 s (fig:bbg-bottleneck): the bottleneck. The program checks that each
reaction keeps the number of nucleons and the charge.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

NUC = {"n": (1, 0), "p": (1, 1), "D": (2, 1), "T": (3, 1), "3He": (3, 2), "4He": (4, 2), "7Li": (7, 3),
       "7Be": (7, 4), "g": (0, 0), "e": (0, -1), "nu": (0, 0)}
REACTIONS = [("p n", "D g"), ("D p", "3He g"), ("D D", "3He n"), ("D D", "T p"), ("T D", "4He n"),
             ("3He n", "T p"), ("4He T", "7Li g"), ("4He 3He", "7Be g"), ("7Be e", "7Li nu")]
for lhs, rhs in REACTIONS:
    a = np.sum([NUC[s] for s in lhs.split()], axis=0)
    b = np.sum([NUC[s] for s in rhs.split()], axis=0)
    assert tuple(a) == tuple(b), (lhs, rhs)

TEX = {"n": r"\mathrm{n}", "p": r"\mathrm{p}", "D": r"\mathrm{D}", "T": r"\mathrm{T}", "3He": r"{}^{3}\mathrm{He}",
       "4He": r"{}^{4}\mathrm{He}", "7Li": r"{}^{7}\mathrm{Li}", "7Be": r"{}^{7}\mathrm{Be}"}
X = {1: 0.0, 2: 0.9, 3: 1.9, 4: 2.85, 7: 3.8}
AT = {"n": (X[1], 0.6), "p": (X[1], -0.6), "D": (X[2], 0.0), "T": (X[3], 0.6), "3He": (X[3], -0.6),
      "4He": (X[4], 0.0), "7Li": (X[7], 0.6), "7Be": (X[7], -0.6)}
assert all(X[NUC[k][0]] == AT[k][0] for k in AT)
W, H = 0.25, 0.17                                 # half the width and height of a box
# (from, to, label, side of the label)
ARROWS = [("n", "D", None, None), ("p", "D", None, None), ("D", "T", "+\\mathrm{D}", "above left"),
          ("D", "3He", "+\\mathrm{p},\\ +\\mathrm{D}", "above right"), ("3He", "T", "+\\mathrm{n}", "right"),
          ("T", "4He", "+\\mathrm{D}", "above right"), ("4He", "7Li", "+\\mathrm{T}", "above left"),
          ("4He", "7Be", "+{}^{3}\\mathrm{He}", "below left"), ("7Be", "7Li", "+e^{-}", "right")]

ALT = ("A diagram of the reactions of the first minutes, with the nuclei in boxes and arrows between them. On the "
       "left, a neutron and a proton join to make deuterium, D, marked as the bottleneck. From deuterium, adding "
       "a deuteron gives tritium, T, and adding a proton or a deuteron gives helium-3. Helium-3 and a neutron give "
       "tritium. Tritium and a deuteron give helium-4. On the right, helium-4 and tritium give lithium-7, and "
       "helium-4 and helium-3 give beryllium-7, which becomes lithium-7 by taking an electron.")


def edge(p, q):
    """The point where the segment from the centre p toward q leaves the box around p, a little outside."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    s = min(W / abs(d[0]) if d[0] else np.inf, H / abs(d[1]) if d[1] else np.inf)
    return p + d * s + d / np.linalg.norm(d) * 0.04


@figure("a1-12-bbn-chain", size=(WIDE, 1.9), alt=ALT)
def bbn_chain(c):
    for k, (x, y) in AT.items():
        hot = k == "D"
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.05, color="accent" if hot else "ink",
                       width=style.VECTOR, fill=tint("accent", 0.9) if hot else None)
        c.label((x, y), TEX[k], pos="center", gap=0, color="accent" if hot else "ink")
    c.text((X[2], -H - 0.08), "bottleneck", pos="below", gap=2, color="accent")
    for a, b, lab, pos in ARROWS:
        p, q = edge(AT[a], AT[b]), edge(AT[b], AT[a])
        c.arrow(p, q, color="ink", width=style.CTRL)
        if lab:
            c.label((p + q) / 2, lab, pos=pos, gap=2, size="footnotesize")
