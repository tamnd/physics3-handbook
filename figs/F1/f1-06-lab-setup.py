"""F1, Chapter 6, fig:smy-lab-setup. The set-up of lab:smy-paper-cases: a stack of nested paper cases falls from
2.0 m beside a wall with a tape measure; a mark at 1.0 m and the floor bound the last metre, and a phone on a stand
films the fall in slow motion from about 2 m away. Not to scale.
"""

from phb.figlib import WIDE, figure, tint

Y0, M = 0.25, 1.05                       # the floor and the page length of one metre

ALT = ("A wall on the left with a tape measure from the floor up past 2 metres. A hand at the top holds a stack of "
       "paper cases at the mark 2.0 m. Lower down a stack of cases falls, with an arrow down. A line across the wall "
       "at 1.0 m is marked start, and the floor is marked stop; a brace between them is marked last metre. On the "
       "right a phone on a stand points at the wall.")


def cases(c, x, y, w=0.32, h=0.12, n=3):
    for k in range(n):
        yy = y + 0.025 * k
        c.path([(x - w / 2, yy + h), (x - w / 2 + 0.06, yy), (x + w / 2 - 0.06, yy), (x + w / 2, yy + h)],
               color="ink", width=0.6, fill=tint("accent", 0.75) if k == n - 1 else None)


@figure("f1-06-lab-setup", size=(WIDE, 3.0), alt=ALT)
def lab_setup(c):
    c.path([(0.1, Y0), (4.1, Y0)], color="ink", width=1.0)
    c.path([(0.35, Y0), (0.35, Y0 + 2.45)], color="ink", width=1.0)
    c.rounded_rect(0.38, Y0, 0.5, Y0 + 2.35, 0.02, color="muted", width=0.5, fill=tint("ink", 0.9))
    for k in range(0, 23):
        y = Y0 + k * M / 10
        c.path([(0.38, y), (0.44 if k % 5 else 0.5, y)], color="ink", width=0.4)
    for m, word in ((0, "0"), (1, "1.0 m"), (2, "2.0 m")):
        c.text((0.5, Y0 + m * M), word, pos="above right", gap=3)
    c.path([(0.5, Y0 + M), (2.2, Y0 + M)], color="accent", width=0.7, dash="dashed")
    c.text((2.2, Y0 + M), "start", pos="right", gap=3)
    c.text((2.2, Y0), "stop", pos="above right", gap=3)
    cases(c, 1.3, Y0 + 2 * M - 0.1)
    c.path([(1.3, Y0 + 2 * M + 0.06), (1.3, Y0 + 2 * M + 0.25), (1.45, Y0 + 2 * M + 0.35)], color="ink", width=1.0)
    c.text((1.45, Y0 + 2 * M + 0.3), "hand", pos="right", gap=3)
    cases(c, 1.3, Y0 + 1.35)
    c.arrow((1.3, Y0 + 1.3), (1.3, Y0 + 1.0), width=0.9)
    c.brace((1.85, Y0 + M), (1.85, Y0), label="last metre", math=False)
    c.path([(3.6, Y0), (3.5, Y0 + 0.9), (3.6, Y0 + 0.9), (3.7, Y0)], color="ink", width=0.7)
    c.rounded_rect(3.45, Y0 + 0.9, 3.75, Y0 + 1.45, 0.04, color="ink", width=0.7, fill="white")
    c.circle((3.52, Y0 + 1.36), 0.03, color="ink", width=0.5)
    c.text((3.6, Y0 + 1.45), "phone", pos="above", gap=3)
