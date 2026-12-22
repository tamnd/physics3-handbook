"""S14, Chapter 6, fig:inr-exr-tug-of-war. The tug of war of exr:inr-tug-of-war seen from above (TUG_* of _s14_06c,
made up). A rope along the page with a knot in its middle; four people on the left and three on the right, each a
circle (a head seen from above) beside the rope, on alternate sides. The pull of each person on the rope is an arrow
from the point where the hands hold it, on the other side of the rope from the head, to one scale (one unit of the drawing for 600 N); the pull of
the third person on the right is dashed, with no length given, and marked with a question mark.
"""

from _s14_06c import TUG_LEFT, TUG_RIGHT

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.0 / 600          # units of the drawing for each newton
XL = [-0.45, -1.0, -1.55, -2.1]
XR = [0.45, 1.0, 1.55]
OFF = 0.11             # the arrows run beside the rope, on the side away from the person
HEAD = 0.3             # the head of a person, from the rope
assert TUG_LEFT == [260.0, 310.0, 240.0, 190.0] and TUG_RIGHT == [350.0, 330.0]

ALT = ("A tug of war seen from above. A rope runs from left to right with a knot in the middle. Four people hold it "
       "on the left and three on the right, each drawn as a circle beside the rope. Beside the rope, an arrow for "
       "each person points away from the knot: on the left 260, 310, 240 and 190 N, on the right 350 and 330 N and "
       "a dashed arrow marked with a question mark.")


@figure("s14-06-exr-tug-of-war", size=(4.6, 1.5), alt=ALT)
def tug(c):
    ph.rope(c, [(-2.55, 0.0), (2.05, 0.0)])
    c.circle((0.0, 0.0), 0.04, color="ink", width=style.CTRL, fill="ink")
    for k, (x, F) in enumerate(zip(XL, TUG_LEFT, strict=True)):
        s = 1 if k % 2 == 0 else -1
        c.circle((x, s * HEAD), 0.09, color="ink", width=style.CTRL, fill="muted!30")
        p = ph.force(c, (x, -s * OFF), (-K * F, 0.0))
        c.label(((x + p[0]) / 2, -s * OFF), rf"{F:.0f}\,\mathrm{{N}}", pos="below" if s > 0 else "above", gap=2,
                size="footnotesize")
    for k, x in enumerate(XR):
        s = 1 if k % 2 == 0 else -1
        c.circle((x, s * HEAD), 0.09, color="ink", width=style.CTRL, fill="muted!30")
        if k < 2:
            F = TUG_RIGHT[k]
            p = ph.force(c, (x, -s * OFF), (K * F, 0.0))
            c.label(((x + p[0]) / 2, -s * OFF), rf"{F:.0f}\,\mathrm{{N}}", pos="below" if s > 0 else "above", gap=2,
                    size="footnotesize")
        else:
            p = ph.force(c, (x, -s * OFF), (0.4, 0.0), dash="dashed")
            c.label(((x + p[0]) / 2, -s * OFF), "?", pos="below" if s > 0 else "above", gap=2)
    c.text((-1.3, 0.62), "left team", pos="above")
    c.text((1.0, 0.62), "right team", pos="above")
