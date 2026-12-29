"""S15, Chapter 11, fig:moi-dumbbell (ex:moi-dumbbell; the still of the moving figure moi-dumbbell). Two masses of
_s15_11a.DB_M = 1.0 kg at the ends of a light rod _s15_11a.DB_L = 0.60 m long, drawn to scale in metres, with the
axis at right angles to the page, seen end on. (a) The axis at the middle: each mass is 0.30 m from it, and
I = 0.18 kg m^2. (b) The axis at one end, on the left mass: the other mass is 0.60 m from it, and I = 0.36 kg m^2.
A curved arrow under the rod marks the turn about the axis in each panel.
"""

from _s15_10a import axis_mark, turn_arrow
from _s15_11a import DB_END, DB_L, DB_M, DB_MID

from phb.figlib import figure, style
from phb.figlib import physics as ph

RB = 0.045                                    # the radius of each mass in the drawing, m
Y_DIM, Y_I = -0.17, -0.27
MASS = rf"{DB_M:.1f}\ \mathrm{{kg}}"
assert MASS == r"1.0\ \mathrm{kg}"
I_MID = rf"I = {DB_MID:.2f}\ \mathrm{{kg\,m^2}}"
I_END = rf"I = {DB_END:.2f}\ \mathrm{{kg\,m^2}}"
assert I_MID.startswith("I = 0.18") and I_END.startswith("I = 0.36")

ALT = ("Two panels, each with a straight rod and a round mass at each end, labelled 1.0 kg. The axis is a small "
       "circle with a dot. (a) About the middle: the axis is at the middle of the rod, with a curved arrow round it "
       "under the rod. A dimension line marks 0.30 m from the axis to the right mass. Under it: I = 0.18 kg m^2. "
       "(b) About one end: the axis is on the left mass, with a curved arrow round it under the rod. A dimension "
       "line marks 0.60 m from the axis to the right mass. Under it: I = 0.36 kg m^2.")


def dumbbell(c, x0, axis, d, total):
    """The rod from x0 to x0 + DB_L, the axis at x = axis, the dimension to the right mass and the value of I."""
    x1 = x0 + DB_L
    c.segment((x0, 0.0), (x1, 0.0), color="ink", width=style.CURVE)
    for x in (x0, x1):
        ph.ball(c, (x, 0.0), RB, fill="muted", k=0.4)
        c.label((x, RB), MASS, pos="above", gap=2.0)
    turn_arrow(c, (axis, 0.0), 0.1, 205, 335)
    axis_mark(c, (axis, 0.0), 0.016)
    ph.dimension(c, (axis, Y_DIM), (x1, Y_DIM), rf"{d:.2f}\ \mathrm{{m}}", offset=0.0)
    c.helper((x1, -RB), (x1, Y_DIM - 0.02))
    if abs(axis - x1) > 1e-9:
        c.helper((axis, -0.02), (axis, Y_DIM - 0.02))
    c.label(((x0 + x1) / 2, Y_I), total, pos="below", gap=1.0)


@figure("s15-11-dumbbell", size=(4.5, 1.45), panels=2, ratios=(1.0, 1.0), alt=ALT)
def picture(a, b):
    a.caption = "about the middle"
    b.caption = "about one end"
    dumbbell(a, -DB_L / 2, 0.0, DB_L / 2, I_MID)
    dumbbell(b, 0.0, 0.0, DB_L, I_END)
