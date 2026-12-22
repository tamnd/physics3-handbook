"""F1, Chapter 1, fig:fer-air-tree. The tree of the mass of the air in a classroom (ex:fer-air).

Each length is the geometric mean of its bounds; the volume is their product and the mass is the volume times the
density of air, 1.2 kg/m^3, a known value with no bounds.
"""

from phb.figlib import WIDE, figure

from _f1_01 import box, gm, join

RHO = 1.2
L, W, H = gm(7, 10), gm(6, 8), gm(2.7, 3.3)
V = L * W * H
M = V * RHO
assert round(V) == 173 and round(M) == 208

ALT = ("A tree of boxes in three rows. The top box, in the accent, reads: mass of the air, m = V rho = 208 kg. Below "
       "it, one box reads: volume, V = L W H = 173 cubic metres, and a second box reads: density, of air, known, rho "
       "= 1.2 kg per cubic metre. Under the volume, three boxes read: length, 7 to 10 m, L = 8.37 m; width, 6 to 8 m, "
       "W = 6.93 m; height, 2.7 to 3.3 m, H = 2.98 m. Lines join each box to the box above it.")


@figure("f1-01-air-tree", size=(WIDE, 2.2), alt=ALT)
def air_tree(c):
    root = box(c, 0.45, 0, 1.9, ["mass of the air", f"$m = V \\rho = {M:.0f}$ kg"], root=True)
    vol = box(c, -0.6, -0.75, 1.9, ["volume", f"$V = L W H = {V:.0f}\\ \\mathrm{{m^3}}$"], h=0.62)
    rho = box(c, 1.5, -0.75, 1.3, ["density", "of air", "known", f"$\\rho = {RHO}\\ \\mathrm{{kg/m^3}}$"])
    join(c, root, vol)
    join(c, root, rho)
    for i, (name, lo, hi, sym, v) in enumerate([("length", 7, 10, "L", L), ("width", 6, 8, "W", W),
                                                 ("height", 2.7, 3.3, "H", H)]):
        b = box(c, -1.7 + 1.1 * i, -1.6, 1.0, [name, f"{lo} to {hi} m", f"${sym} = {v:.2f}$ m"])
        join(c, vol, b)
