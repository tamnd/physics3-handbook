"""M1, Chapter 13, fig:exr-cannon-ball. The shell of exr:cannon-ball, seen from above: a gun at the latitude 45
degrees north fires due north at a target 20 km away. Where does it land, east or west of the target?"""

from phb.figlib import figure, style, tint

from _m1_13 import CANNON_X

ALT = ("A map seen from above with north up. A gun at the bottom fires a shell north along a dashed line 20 "
       "kilometres long to a target at the top. A small arrow near the target points east, to the right, marked "
       "with a question mark.")


@figure("m1-13-exr-cannon-ball", size=(2.7, 2.7), alt=ALT)
def cannon(c):
    assert abs(CANNON_X - 20e3) < 1e-9
    c.rounded_rect(-0.2, -0.12, 0.2, 0.12, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.segment((0, 0.12), (0, 0.45), color="ink", width=2.0)
    c.text((0, -0.12), "gun", pos="below")
    c.segment((0, 0.5), (0, 3.4), color="accent", width=style.CURVE, dash="dashed")
    for r in (0.22, 0.14):
        c.circle((0, 3.6), r, color="ink", width=style.CTRL)
    c.point((0, 3.6), r=1.6)
    c.text((-0.25, 3.6), "target", pos="left")
    c.arrow((0.3, 3.6), (0.85, 3.6), color="accent", width=1.0)
    c.label((0.85, 3.6), "?", pos="right", math=False, color="accent")
    c.brace((0.45, 3.4), (0.45, 0.5), "20\\ \\mathrm{km}")
    c.arrow((-1.3, 0.3), (-1.3, 1.0), color="ink", width=style.VECTOR, label="\\mathrm{N}", pos="above")
    c.arrow((-1.3, 0.3), (-0.75, 0.3), color="ink", width=style.VECTOR, label="\\mathrm{E}", pos="right")
