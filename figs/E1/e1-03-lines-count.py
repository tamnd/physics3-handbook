"""E1, Chapter 3, fig:gau-lines-count. The field lines of +2q and -q, computed: 8 lines for each unit of charge, so
16 leave +2q, 8 of them end on -q and 8 go to infinity. Four closed curves; for each, the lines that cross it outward
and inward are counted from the computed lines (assert), and out minus in is 8 per unit of enclosed charge."""

from _e1_03 import blob, charge, crossings, draw_lines, gauss_curve, lines

from phb.figlib import FULL, figure

BOX = (-4.6, 4.6, -2.45, 2.45)
CHARGES = [(2.0, (-1.0, 0.0)), (-1.0, (1.0, 0.0))]
PATHS = lines(CHARGES, per_unit=8, box=(-12, 12, -12, 12), r0=0.13, h=0.02, offset=0.0)
assert len(PATHS) == 16
CURVES = {
    "S_1": blob((-1.0, 0.0), 0.5),
    "S_2": blob((1.0, 0.0), 0.42),
    "S_3": blob((0.0, 0.0), 2.25, bumps=((0.12, 2, 0.0), (0.06, 3, 1.0))),
    "S_4": blob((-3.65, 0.0), 0.62, bumps=((0.2, 2, 0.8),)),
}
COUNTS = {k: crossings(PATHS, v)[:2] for k, v in CURVES.items()}
assert COUNTS["S_1"][0] - COUNTS["S_1"][1] == 16
assert COUNTS["S_2"][0] - COUNTS["S_2"][1] == -8
assert COUNTS["S_3"][0] - COUNTS["S_3"][1] == 8
assert COUNTS["S_4"][0] == COUNTS["S_4"][1] > 0
WHERE = {"S_1": ((-1.0, 0.5), "above left"), "S_2": ((1.0, -0.42), "below right"),
         "S_3": ((-1.9, -1.45), "below left"), "S_4": ((-3.65, 0.62), "above")}

ALT = ("The field lines of a charge plus 2q on the left and minus q on the right. Sixteen lines leave plus 2q; eight "
       "end on minus q and eight go far away. Four dashed closed curves: round plus 2q, 16 lines go out; round minus "
       "q, 8 lines come in; round both, 8 more lines go out than come in; and a curve that encloses no charge has as "
       "many lines in as out.")


@figure("e1-03-lines-count", size=(FULL, 2.75), alt=ALT)
def count(c):
    c.view(*BOX)
    draw_lines(c, PATHS, heads=(0.35,), clip=BOX)
    for name, curve in CURVES.items():
        out, inn = COUNTS[name]
        p, pos = WHERE[name]
        gauss_curve(c, curve)
        c.label(p, rf"{name}\colon\ {out} - {inn} = {out - inn}", pos=pos, color="accent", halo=True)
    charge(c, (-1.0, 0.0), 1, r=0.16)
    charge(c, (1.0, 0.0), -1, r=0.14)
    c.label((-1.0, 0.0), "+2q", pos="below left", gap=12, halo=True)
    c.label((1.0, 0.0), "-q", pos="above right", gap=11, halo=True)
