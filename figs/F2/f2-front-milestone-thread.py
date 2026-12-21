"""F2, front matter, fig:f2-milestone-thread. The milestone of F2, g from a phone pendulum, and the step that each
chapter adds to it (docs/plan/volumes/F2.md, section 3.3).

The left panel is a sketch of the pendulum: a phone on a thread from a pivot, with its length L from the pivot to the
centre of the phone and its amplitude theta_0. The right panel is the thread of the book: one dot for each chapter that
adds a step. Chapters 4 and 10 add none.
"""

import math

from phb.figlib import FULL, figure, tint

STEPS = [
    (1, "How well can a phone measure g?"),
    (2, "Type B: the tape and the clock of the phone"),
    (3, "Type A: the spread of the timed periods"),
    (5, "The first uncertainty budget"),
    (6, "The sensitivity coefficients of L and T"),
    (7, "Two lengths read with one tape"),
    (8, "The weighted mean with free fall"),
    (9, "The fit of the squared period against L"),
    (11, "The Monte Carlo check of the budget"),
    (12, "The corrections for amplitude and centre of mass"),
    (13, "The report against normal gravity"),
]
assert [n for n, _ in STEPS] == sorted(set(range(1, 14)) - {4, 10})

DY = 0.27              # inches between two dots
XT = 1.75              # the thread
PIVOT = (0.75, 2.85)
L, THETA = 2.2, math.radians(16)

ALT = ("On the left, a sketch of a phone that hangs from a pivot on a thread and swings as a pendulum, with the length "
       "from the pivot to the centre of the phone marked L and the angle of the swing marked theta zero. On the right, "
       "a vertical line with eleven dots, each with the number of a chapter and what that chapter adds to the "
       "measurement of g, from Chapter 1, the question, at the top, to Chapter 13, the report against normal gravity, "
       "at the bottom. Chapters 4 and 10 have no dot.")


@figure("f2-front-milestone-thread", size=(FULL, 3.2), alt=ALT)
def milestone(c):
    px, py = PIVOT
    # the support and the vertical through the pivot
    c.segment((px - 0.45, py), (px + 0.45, py), width=1.2)
    for k in range(7):
        x = px - 0.42 + 0.13 * k
        c.segment((x, py), (x + 0.1, py + 0.1), width=0.4)
    c.segment((px, py), (px, py - L - 0.2), color="muted", dash="dashed", width=0.5)
    # the thread and the phone, turned by the amplitude
    s, co = math.sin(THETA), math.cos(THETA)
    cx, cy = px + L * s, py - L * co
    c.segment((px, py), (px + (L - 0.3) * s, py - (L - 0.3) * co), width=0.8)
    w, h = 0.16, 0.3
    corners = [(-w, -h), (w, -h), (w, h), (-w, h)]
    pts = [(cx + x * co - y * s, cy + x * s + y * co) for x, y in corners]
    c.polygon(pts, fill=tint("accent", 0.8), color="ink", width=0.8)
    c.point((cx, cy), r=1.5)
    c.point((px, py), r=1.5)
    c.angle((px, py), (px, py - 1), (cx, cy), label=r"\theta_0", r=26)
    c.label((px + 0.5 * L * s, py - 0.5 * L * co), "L", pos="right")
    # the thread of the book
    top = py
    bottom = top - DY * (len(STEPS) - 1)
    c.segment((XT, top), (XT, bottom), color="accent", width=1.2)
    for i, (n, words) in enumerate(STEPS):
        y = top - DY * i
        c.point((XT, y), color="accent", r=2.6)
        c.text((XT + 0.15, y), f"{n}", pos="right", color="accent")
        c.text((XT + 0.45, y), words, pos="right")
