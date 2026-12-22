"""F1, Chapter 1, fig:fer-tuner-tree. The tree of the estimate of the piano tuners of the Chicago area.

The values are those of ex:fer-tuners, computed in _f1_01 from the bounds: the geometric mean of each pair of bounds,
the product of the row below, the root and its factor of uncertainty from the spreads of the four guesses.
"""

from phb.figlib import FULL, figure

from _f1_01 import F_N, N_TUNERS, P_CHICAGO, H, Q, T, K, box, join

NEED = P_CHICAGO * H * Q * T
assert round(NEED, -3) == 111000 and round(N_TUNERS) == 157

ALT = ("A tree of boxes in three rows. The top box, in the accent, reads: piano tuners, N = P h q t / k = 157, "
       "factor of uncertainty 2.6. Two boxes below it read: tunings that the pianos need in a year, P h q t = 1.11 "
       "times 10 to the 5; and tunings of one tuner in a year, 500 to 1000, k = 707. Under the first of these, four "
       "boxes read: people in the area, known, P = 9.41 times 10 to the 6; homes per person, 1/3 to 1/2, h = 0.408; "
       "pianos per home, 1/30 to 1/10, q = 0.0577; tunings of a piano a year, 0.25 to 1, t = 0.5. Lines join each "
       "box to the box above it.")

W3, PITCH3 = 1.2, 1.3


@figure("f1-01-tuner-tree", size=(FULL, 2.75), alt=ALT)
def tuner_tree(c):
    root = box(c, 0, 0, 2.2, ["piano tuners", f"$N = P h q t / k = {N_TUNERS:.0f}$",
                              f"factor of uncertainty {F_N:.1f}"], root=True)
    hh = 0.8
    need = box(c, -1.3, -0.95, 2.1, ["tunings that the pianos", "need in a year",
                                     f"$P h q t = {NEED / 1e5:.2f} \\times 10^{{5}}$"], h=hh)
    tuner = box(c, 1.65, -0.95, 1.6, ["tunings of one", "tuner in a year", "500 to 1000", f"$k = {K:.0f}$"], h=hh)
    join(c, root, need)
    join(c, root, tuner)
    leaves = [["people", "in the area", "known", f"$P = {P_CHICAGO / 1e6:.2f} \\times 10^{{6}}$"],
              ["homes", "per person", "1/3 to 1/2", f"$h = {H:.3f}$"],
              ["pianos", "per home", "1/30 to 1/10", f"$q = {Q:.4f}$"],
              ["tunings of a", "piano a year", "0.25 to 1", f"$t = {T:.1f}$"]]
    for i, lines in enumerate(leaves):
        b = box(c, -1.95 + i * PITCH3, -2.05, W3, lines, h=hh)
        join(c, need, b)
