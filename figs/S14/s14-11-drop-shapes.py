"""S14, Chapter 11, fig:drg-drop-shapes (03-drg-raindrops). Falling raindrops of diameters 1 mm, 3 mm and 5 mm (the
diameter of the ball of the same water, as in Gunn and Kinzer), to one scale: a round small drop, a medium drop a
little flat at its base, and a large drop flattened into a bun. The shapes are drawn by drop() of _s14_11a.py; the
flattening is a sketch of the shapes that photographs of falling drops show, not a computed shape.
"""

from _s14_11a import drop

from phb.figlib import figure

S = 0.1                  # units of the drawing for each mm

ALT = ("Three drops side by side, drawn to one scale and marked 1 mm, 3 mm and 5 mm below them. The 1 mm drop is a "
       "small round ball. The 3 mm drop is round on top and a little flat at the base. The 5 mm drop is round on top "
       "and flat at the base, like a bun.")


@figure("s14-11-drop-shapes", size=(4.7, 1.1), alt=ALT)
def drop_shapes(c):
    for x, d, flat in ((-1.0, 1.0, 0.0), (0.0, 3.0, 0.15), (1.1, 5.0, 0.35)):
        low = drop(c, (x, 0.3), 0.5 * S * d, flat=flat)
        c.text((x, -0.05), f"{d:.0f} mm", pos="below", gap=2)
    c.view(-1.6, 1.7, -0.25, 0.65)
