"""E1, Chapter 9, fig:mmt-shells. The electrons of the outer shell of three atoms, one box for each orbit state and
one arrow for each electron (up and down for the two spin states). In helium the two electrons pair, and their
moments cancel. Sodium has one unpaired electron, and its atom has a moment of about one Bohr magneton. An iron atom
has six electrons in its five 3d states: by Hund's rule five go in with the same spin and one pairs, so four are
unpaired."""

from phb.figlib import WIDE, figure, style, tint

ROWS = [("helium", "1s", [2], r"m = 0"),
        ("sodium", "3s", [1], r"m \approx \mu_\mathrm{B}"),
        ("iron", "3d", [2, 1, 1, 1, 1], r"4 \text{ unpaired}")]

ALT = ("Three rows of boxes, one row for each atom, with an arrow for each electron. Helium has one box with one up "
       "and one down arrow, so its moment is zero. Sodium has one box with one up arrow, so its moment is about one "
       "Bohr magneton. Iron has five boxes: one with an up and a down arrow, and four with one up arrow each, so it "
       "has four unpaired electrons.")


@figure("e1-09-shells", size=(WIDE, 1.65), alt=ALT)
def shells(c):
    c.view(-0.2, 9.6, -0.35, 3.35)
    for i, (name, shell, boxes, res) in enumerate(ROWS):
        y = 2.7 - 1.15 * i
        c.text((0.0, y), name, pos="right")
        c.label((2.0, y), r"\mathrm{" + shell + "}", pos="center", color="mutedtext", gap=0)
        for j, n in enumerate(boxes):
            x0 = 2.6 + 0.7 * j
            c.path([(x0, y - 0.3), (x0 + 0.7, y - 0.3), (x0 + 0.7, y + 0.3), (x0, y + 0.3)], color="ink",
                   width=style.CTRL, closed=True, fill=tint("muted", 0.88))
            if n == 2:
                c.arrow((x0 + 0.23, y - 0.22), (x0 + 0.23, y + 0.22), color="ink", width=style.VECTOR)
                c.arrow((x0 + 0.47, y + 0.22), (x0 + 0.47, y - 0.22), color="ink", width=style.VECTOR)
            else:
                c.arrow((x0 + 0.35, y - 0.22), (x0 + 0.35, y + 0.22), color="accent", width=style.CURVE)
        c.label((6.4, y), res, pos="right", color="accent" if i else "ink")
