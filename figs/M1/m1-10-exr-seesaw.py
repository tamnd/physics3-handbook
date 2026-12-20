"""M1, Chapter 10, fig:exr-seesaw and exr:seesaw. A see-saw: a uniform plank of 3.0 m and 10 kg on a pivot at its middle,
a child of 30 kg at the left end and a child of 32 kg at the unknown distance x from the pivot, on the right. The
second child is drawn at the balance point, 1.41 m from the pivot, which the solution finds."""

from _m1_10 import BODY, G, beam, dim, ground

from phb.figlib import WIDE, figure, style, tint

LP, M1_, M2_ = 3.0, 30.0, 32.0
X = M1_ * LP / 2 / M2_
assert abs(X - 1.406) < 0.001 and abs((10 + M1_ + M2_) * G - 706.3) < 0.05
S = 1.0       # units of the drawing for each metre
assert X + 0.09 / S <= LP / 2 + 1e-9    # the second child, 0.18 wide, is on the plank too

ALT = ("A see-saw: a level plank on a pivot at its middle. A child of 30 kilograms sits at the left end. A child of "
       "32 kilograms sits on the right, at a distance x from the pivot, a little nearer the middle than the end.")


def child(c, x, y, mass):
    c.polygon([(x - 0.09, y), (x + 0.09, y), (x + 0.08, y + 0.4), (x - 0.08, y + 0.4)], fill=tint("ink", 0.75),
              color="ink", width=style.VECTOR)
    c.circle((x, y + 0.5), 0.09, color="ink", width=style.VECTOR, fill="white")
    c.text((x + 0.12, y + 0.5), mass, pos="right")


@figure("m1-10-exr-seesaw", size=(WIDE, 1.8), alt=ALT)
def seesaw(c):
    h = 0.45
    ground(c, -1.9, 1.9, 0.0, step=0.2, depth=0.1)
    c.polygon([(0.0, h - 0.06), (-0.25, 0.0), (0.25, 0.0)], fill=tint("ink", 0.8), color="ink", width=style.VECTOR)
    beam(c, -LP / 2 * S, LP / 2 * S, h, h=0.06, fill=BODY)
    child(c, -LP / 2 * S + 0.09, h, "30 kg")    # the whole child on the plank, at its end
    child(c, X * S, h, "32 kg")
    yd = h + 1.0                  # the dimension line, above the heads
    c.segment((0.0, h), (0.0, yd + 0.05), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((X * S, h + 0.61), (X * S, yd + 0.05), color="muted", width=style.CONSTR, dash="dotted")
    dim(c, (0.0, yd), (X * S, yd), "x", off=(0, 0), pos="above")
