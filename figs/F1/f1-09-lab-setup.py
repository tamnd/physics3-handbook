"""F1, Chapter 9, fig:pwl-lab-setup. The lab of sec:pwl-crumpled-lab: a sheet of A4 paper cut into pieces of 1/2,
1/4, 1/8 and 1/16 of the sheet, a piece crumpled into a ball, and the diameter of the ball read between the jaws of a
caliper. Not to scale.
"""

from phb.figlib import WIDE, figure, tint

ALT = ("Three parts from left to right. On the left, a sheet of paper standing upright, cut by lines into a half on "
       "the left and smaller pieces on the right, marked 1/2, 1/4, 1/8 and 1/16. In the middle, an arrow from the "
       "sheet to a round paper ball with a few crease lines, marked crumple. On the right, the same ball between the "
       "two flat jaws of a caliper, with a double arrow d across the ball from jaw to jaw, marked turn and read three "
       "times.")


@figure("f1-09-lab-setup", size=(WIDE, 2.0), alt=ALT)
def lab_setup(c):
    w, h = 1.2, 1.2 * 2 ** 0.5
    sheet = [(0, 0), (w, 0), (w, h), (0, h)]
    c.polygon(sheet, fill="white", color="ink", width=0.7)
    for p, q in (((w / 2, 0), (w / 2, h)), ((w / 2, h / 2), (w, h / 2)), ((w * 3 / 4, 0), (w * 3 / 4, h / 2)),
                 ((w * 3 / 4, h / 4), (w, h / 4))):
        c.path([p, q], color="ink", width=0.5, dash="dashed")
    c.text((w / 4, h / 2), "$1/2$", pos="center")
    c.text((w * 3 / 4, h * 3 / 4), "$1/4$", pos="center")
    c.text((w * 5 / 8, h / 4), "$1/8$", pos="center")
    c.text((w * 7 / 8, h * 3 / 8), "$1/16$", pos="center")
    c.text((w * 7 / 8, h / 8), "$1/16$", pos="center")
    c.arrow((w + 0.15, h / 2), (w + 0.65, h / 2), color="ink")
    c.text((w + 0.4, h / 2 + 0.08), "crumple", pos="above")
    bx, by, r = w + 1.0, h / 2, 0.25
    for cx in (bx, bx + 1.35):
        c.circle((cx, by), r, color="ink", width=0.7, fill=tint("accent", 0.85))
        c.path([(cx - 0.15, by + 0.05), (cx - 0.02, by - 0.08), (cx + 0.12, by + 0.1)], color="muted", width=0.4)
        c.path([(cx - 0.08, by + 0.17), (cx + 0.05, by + 0.02), (cx + 0.18, by - 0.06)], color="muted", width=0.4)
    cx = bx + 1.35
    c.path([(cx - r - 0.1, by + r + 0.25), (cx + r + 0.1, by + r + 0.25)], color="ink", width=1.2)
    for s in (-1, 1):
        c.path([(cx + s * r, by + r + 0.25), (cx + s * r, by - 0.05)], color="ink", width=1.2)
    c.arrow((cx - r, by - 0.32), (cx + r, by - 0.32), color="accent", both=True)
    for s in (-1, 1):
        c.path([(cx + s * r, by - 0.05), (cx + s * r, by - 0.36)], color="muted", width=0.4, dash="dotted")
    c.text((cx, by - 0.36), "$d$", pos="below", color="accent")
    c.text((cx, by + r + 0.32), "turn and read three times", pos="above")
