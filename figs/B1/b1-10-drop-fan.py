"""B1, Chapter 10, fig:col-drop-fan, Section 4 (where the rays pile up). Twenty rays of sunlight at the heights
b = 0.025, 0.075, ..., 0.975 above the centre of a round drop (n = 1.333), each followed through one reflection
(_b1_10.drop_path) and out again. Outside the drop only the incoming rays and the rays that leave after the
reflection are drawn. The four rays with b from 0.775 to 0.925 leave between 40.4 and 42.0 degrees from the
direction back toward the Sun (_b1_10.ray_turn) and are drawn in the accent colour; the others are grey."""

from phb.figlib import figure, tint

from _b1_10 import drop_path, ray_turn

ALT = ("A circle stands for a drop of water, with twenty parallel horizontal rays coming in from the left across "
       "its upper half. Inside, each ray crosses to the back, is reflected and crosses to the lower front, where it "
       "leaves toward the lower left. Most of the rays that leave spread out like a fan, at many angles, and are "
       "drawn grey. Four rays, which entered near the top of the drop but not at its edge, are drawn darker; they "
       "leave close together, almost parallel, and are labelled near 42°. A dashed horizontal line points back "
       "toward the Sun.")

BS = [0.025 + 0.05 * i for i in range(20)]
BRIGHT = [b for b in BS if 0.77 < b < 0.93]
ANGLES = [180 - ray_turn(b, 1.333) for b in BRIGHT]
assert len(BRIGHT) == 4 and round(min(ANGLES), 1) == 40.4 and round(max(ANGLES), 1) == 42.0
assert all(180 - ray_turn(b, 1.333) < 40.0 for b in BS if b not in BRIGHT)


@figure("b1-10-drop-fan", size=(4.4, 3.4), alt=ALT)
def drop_fan(c):
    c.circle((0, 0), 1.0, color="ink", width=1.0, fill=tint("accent", 0.9))
    c.segment((-2.6, 0), (1.2, 0), color="muted", width=0.6, dash="dashed")
    c.text((-2.6, 0), "back toward the Sun", pos="above right")
    for b in BS:
        hot = b in BRIGHT
        col, w = ("accent", 0.9) if hot else ("muted", 0.5)
        pts, u = drop_path(b, 1.333)
        c.segment((-1.3, b), pts[0], color=col, width=w)
        c.path(pts, color=col, width=0.4 if not hot else 0.6)
        c.segment(pts[2], (pts[2][0] + 2.4 * u[0], pts[2][1] + 2.4 * u[1]), color=col, width=w)
    c.text((-1.45, 0.85), "sunlight", pos="left")
    pts, u = drop_path(0.875, 1.333)
    c.text((pts[2][0] + 2.0 * u[0], pts[2][1] + 2.0 * u[1]), "near 42°", pos="below right", halo=True)
    c.view(-2.65, 1.25, -2.7, 1.1)
