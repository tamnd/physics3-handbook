"""F6, Chapter 1, fig:prb-tree. The tree of a lepton candidate: real or fake, then passed or failed.

One candidate in ten is a real lepton; a real lepton passes the identification with the probability 0.95, a fake
one with 0.01. The four leaves carry the products of the probabilities along their branches.
"""

from phb.figlib import FULL, figure, style

PR, EFF, FAKE = 0.1, 0.95, 0.01
LEAVES = [PR * EFF, PR * (1 - EFF), (1 - PR) * FAKE, (1 - PR) * (1 - FAKE)]
assert [round(x, 3) for x in LEAVES] == [0.095, 0.005, 0.009, 0.891]
assert abs(sum(LEAVES) - 1) < 1e-12
assert round(LEAVES[0] / (LEAVES[0] + LEAVES[2]), 3) == 0.913

ALT = ("A tree that grows from left to right. The root, a candidate, splits into two branches: real, with the "
       "probability 0.1, and fake, with 0.9. Each splits again into passes and fails: real passes 0.95 and fails "
       "0.05, fake passes 0.01 and fails 0.99. The four leaves read 0.095, 0.005, 0.009 and 0.891. The two leaves "
       "where the candidate passes are in a different colour.")


@figure("f6-01-tree", size=(FULL, 2.2), aspect="auto", alt=ALT)
def tree(c):
    root = (0.0, 1.0)
    mid = {"real": (1.9, 1.6), "fake": (1.9, 0.4)}
    leaf = [(3.8, 1.9), (3.8, 1.3), (3.8, 0.7), (3.8, 0.1)]
    c.point(root, r=2.0)
    c.text(root, "candidate", pos="left")
    for (name, p), lab in zip(mid.items(), ("0.1", "0.9")):
        c.segment(root, p, color="ink", width=style.VECTOR)
        c.label(((root[0] + p[0]) / 2, (root[1] + p[1]) / 2), lab, pos="above" if p[1] > 1 else "below")
        c.point(p, r=2.0)
        c.text(p, name, pos="above" if p[1] > 1 else "below")
    probs = ("0.95", "0.05", "0.01", "0.99")
    names = ("passes", "fails", "passes", "fails")
    for i, q in enumerate(leaf):
        p = mid["real"] if i < 2 else mid["fake"]
        col = "accent" if names[i] == "passes" else "ink"
        c.segment(p, q, color=col, width=style.VECTOR)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), probs[i], pos="above" if q[1] > p[1] else "below")
        c.point(q, r=2.0, color=col)
        c.text(q, names[i], pos="right", color=col)
        c.label((q[0] + 1.15, q[1]), f"{LEAVES[i]:.3f}", pos="right", color=col)
