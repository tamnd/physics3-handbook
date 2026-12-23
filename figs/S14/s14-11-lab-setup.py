"""S14, Chapter 11, fig:drg-lab-setup (lab:drg-paper-cases). A side view of the set-up, not to scale: a metre stick
upright on a bare wall, with its lower end on the floor; a strip of tape on the wall 1.50 m above the floor (Y0 of
_s14_11b); a stack of cases held open side up with its bottom at the tape, a little in front of the wall, and its
path down to the floor (dashed, with two paler cases on the way); a phone on a pile of books about 2.5 m from the
wall at about 0.75 m, with dashed lines from its lens to the floor and to the tape: the picture shows the whole fall.
"""

from _s14_11b import Y0, case

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 1.1                  # units of the drawing for each metre of height
XP = 3.0                 # the phone (the 2.5 m are not to scale)
YT = S * Y0
YL = S * 0.75            # the lens
XC = 0.32                # the path of the stack

ALT = ("A side view of the set-up, not to scale. On the left is an upright wall, marked wall, standing on the floor. "
       "A metre stick with marks stands on the floor against the wall, marked metre stick. A strip of tape on the "
       "wall higher up is marked tape. A double arrow from the floor to the tape is marked 1.50 m. A paper case, "
       "open side up, sits a little in front of the wall with its bottom at the tape, marked stack of cases. A "
       "dashed line with an arrow runs from it straight down to the floor, past two paler cases. On the right a "
       "phone stands upright on a pile of books, marked phone and books. Two dashed lines go from the phone to the "
       "foot of the wall and to above the tape. A double arrow along the floor from the wall to the phone is marked "
       "about 2.5 m.")


@figure("s14-11-lab-setup", size=(4.6, 2.4), aspect="equal", alt=ALT)
def lab_setup(c):
    ph.ground(c, -0.25, XP + 0.45)
    # the wall and the metre stick
    c.path([(0.0, 0.0), (0.0, YT + 0.4)], color="ink", width=style.VECTOR)
    c.text((0.0, YT + 0.4), "wall", pos="above", gap=3)
    c.path([(0.0, 0.0), (0.05, 0.0), (0.05, S), (0.0, S)], color="ink", width=style.CTRL, closed=True,
           fill="muted!20")
    for k in range(1, 10):
        c.path([(0.05, 0.1 * S * k), (0.05 - (0.035 if k == 5 else 0.02), 0.1 * S * k)], color="ink",
               width=style.GRID)
    c.path([(-0.12, 0.55 * S), (0.02, 0.55 * S)], color="ink", width=style.GRID)
    c.text((-0.12, 0.55 * S), "metre stick", pos="left", gap=2)
    # the tape
    c.path([(0.0, YT - 0.025), (0.07, YT - 0.025), (0.07, YT + 0.025), (0.0, YT + 0.025)], color="ink",
           width=style.CTRL, closed=True, fill="ink!60")
    c.path([(-0.12, YT), (0.0, YT)], color="ink", width=style.GRID)
    c.text((-0.12, YT), "tape", pos="left", gap=2)
    ph.dimension(c, (-0.55, 0.0), (-0.55, YT), r"1.50\,\mathrm{m}", offset=0.0)
    # the stack at the tape, its path, and two paler cases on the way
    c.path([(XC, YT - 0.02), (XC, 0.06)], color="muted", width=style.CTRL, dash="dashed", arrow="->")
    for y in (0.95, 0.35):
        case(c, XC, y, fill="white", color="muted")
    case(c, XC, YT, n=4)
    c.text((XC + 0.13, YT + 0.06), "stack of cases", pos="right", gap=3)
    # the phone on its books, and what it sees
    for k in range(3):
        y0 = 0.22 * k
        c.path([(XP - 0.25, y0), (XP + 0.25, y0), (XP + 0.25, y0 + 0.2), (XP - 0.25, y0 + 0.2)], color="ink",
               width=style.CTRL, closed=True, fill="muted!20")
    c.text((XP + 0.25, 0.32), "books", pos="right", gap=3)
    c.rounded_rect(XP - 0.03, 0.66, XP + 0.03, 0.98, 0.01, color="ink", width=style.CTRL, fill="ink!70")
    lens = (XP - 0.035, YL)
    for q in ((0.0, 0.0), (0.0, YT + 0.25)):
        c.path([lens, q], color="muted", width=style.GRID, dash="dashed")
    c.text((XP + 0.03, 0.9), "phone", pos="right", gap=3)
    ph.dimension(c, (0.0, 0.0), (XP, 0.0), None, offset=-0.2)
    c.label((0.5 * XP, -0.2), r"\text{about } 2.5\,\mathrm{m}", pos="below", gap=3)
