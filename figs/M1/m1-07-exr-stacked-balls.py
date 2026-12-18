"""M1, Chapter 7, fig:exr-stacked-balls. The set-up of exr:stacked-balls: a tennis ball of 58 g on a basketball of
600 g, dropped together from the height h above the floor."""

from _m1_07 import ball, floor

from phb.figlib import FULL, figure, style, tint

ALT = ("A small tennis ball rests on top of a large basketball, held at the height h above a hard floor. A double "
       "arrow gives h from the floor to the bottom of the basketball, and an arrow points down for the drop. The masses "
       "are 58 grams for the tennis ball and 600 grams for the basketball.")


@figure("m1-07-exr-stacked-balls", size=(FULL, 2.0), alt=ALT)
def stacked(c):
    floor(c, -1.5, 3.0, 0.0)
    rb, rt = 0.6, 0.17
    yb = 1.9
    ball(c, (0.0, yb + rb), rb, label=r"600\ \mathrm{g}", fill=tint("accent", 0.75))
    ball(c, (0.0, yb + 2 * rb + rt), rt, fill=tint("muted", 0.6))
    c.label((0.0 + rt, yb + 2 * rb + rt), r"58\ \mathrm{g}", pos="right", gap=4)
    c.arrow((-1.0, 0.0), (-1.0, yb), color="ink", width=style.CTRL, both=True, label=r"h", pos="left", at=0.5)
    c.segment((-1.15, yb), (-0.1, yb), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((1.1, yb + 1.2), (1.1, yb + 0.4), color="accent", width=style.CURVE)
    c.text((1.25, yb + 0.8), "dropped together", pos="right")
