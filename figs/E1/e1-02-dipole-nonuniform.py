"""E1, Chapter 2, fig:efl-dipole-nonuniform. A dipole in the non-uniform field of a positive charge Q, with p along
E. The charge -q is nearer to Q, where the field is stronger, so the pull on it is larger than the push on +q.
The arrows are drawn in proportion to kQq/r^2 at r = 1.8 and 2.6. The net force points toward the stronger field,
toward Q. This is why a charged body attracts neutral molecules and small pieces of paper."""

import numpy as np

from _e1_02 import charge

from phb.figlib import WIDE, figure

ALT = ("A positive charge Q on the left, with straight field lines going out from it in all directions. To its right "
       "a dipole lies along a field line, with -q nearer to Q and +q farther away, so that p points away from Q. A long "
       "force arrow on -q points toward Q, and a shorter force arrow on +q points away from Q. Below the dipole, a "
       "net force arrow points toward Q.")

XM, XP = 1.8, 2.6
S = 3.0


@figure("e1-02-dipole-nonuniform", size=(WIDE, 1.6), alt=ALT)
def nonuniform(c):
    c.view(-1.2, 4.6, -1.15, 1.15)
    for k in range(12):            # 12 evenly spaced lines; the one at k = 0 runs through the dipole
        t = 2 * np.pi * k / 12
        d = np.array([np.cos(t), np.sin(t)])
        c.segment(0.3 * d, 6 * d, color="light", width=0.6)
    charge(c, (0, 0), 1, r=0.2)
    c.label((0, 0), "Q", pos="below left", gap=12, halo=True)
    c.segment((XM, 0), (XP, 0), color="ink", width=0.8)
    charge(c, (XM, 0), -1, r=0.12)
    charge(c, (XP, 0), 1, r=0.12)
    c.label((XM, 0), "-q", pos="below", gap=6)
    c.label((XP, 0), "+q", pos="below", gap=6)
    fm, fp = S / XM**2, S / XP**2
    c.arrow((XM - 0.14, 0.32), (XM - 0.14 - fm, 0.32), color="accent", width=1.2, label=r"F_-", pos="above")
    c.arrow((XP + 0.14, 0.32), (XP + 0.14 + fp, 0.32), color="accent", width=1.2, label=r"F_+", pos="above")
    c.arrow((XP + 0.55, 0), (XP + 1.1, 0), color="ink", width=0.8, label=r"\mathbf{p}", pos="above")
    mid = 0.5 * (XM + XP)
    c.arrow((mid, -0.6), (mid - (fm - fp), -0.6), color="ink", width=1.2, label=r"F_\text{net}", pos="left")
    assert abs((fm - fp) / fm - (1 - (XM / XP) ** 2)) < 1e-12
