"""F4, Chapter 9, fig:lgd-lab-setup. The set-up of lab:lgd-home-field, seen from above, north up the page.

(a) A board (light grey) with a ruler taped along its left edge as a fence (darker grey), running north and south;
the phone lies screen up with its long edge against the fence and its top to the north. Its axes as the sensor
reports them: x to the right edge, y to the top and z out of the screen (a dot in a circle), drawn from the middle
of the screen. An arrow at the right points north. (b) The three positions against the same fence: A screen up, top
north; B turned half round, top south; C turned over about its long axis, screen down, top north (the back is drawn
grey, with the camera at the top). Under each, the parts of the field that its readings x, y, z hold, besides the
offset of the chip: A (Y, X, -Z), B (-Y, -X, -Z), C (-Y, X, Z), with X north, Y east and Z down, as in
eq:lgd-lab-flips. A small dot at the top of the screen side, or the camera circle on the back, marks the top.
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("(a) Seen from above, a phone lies screen up on a board, its long left edge against a ruler that runs north "
       "and south, its top to the north. Arrows from the middle of the screen show its axes: x to the right, y "
       "toward the top, and z out of the screen as a dot in a circle. An arrow beside the board points north. "
       "(b) Three small phones against the ruler: A screen up with the top north, B turned half round with the top "
       "south, C turned over with the screen down and the top north. Under them are the field parts their readings "
       "hold: Y, X, minus Z for A; minus Y, minus X, minus Z for B; minus Y, X, Z for C.")

BOARD, FENCE, BACK = tint("ink", 0.9), tint("ink", 0.6), tint("ink", 0.75)


def rect(c, x0, y0, x1, y1, **kw):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


def phone(c, x0, y0, w, h, up=True, top=True):
    """A phone with its lower left corner at (x0, y0); up: screen up; top: top to the north (up the page)."""
    rect(c, x0, y0, x0 + w, y0 + h, color="ink", width=style.VECTOR, fill="white" if up else BACK)
    yc = y0 + h - 0.12 * h if top else y0 + 0.12 * h
    if up:
        rect(c, x0 + 0.08 * w, y0 + 0.12 * h, x0 + 0.92 * w, y0 + 0.88 * h, color="ink", width=style.CONSTR)
        c.point((x0 + 0.5 * w, (y0 + h - 0.06 * h) if top else (y0 + 0.06 * h)), color="ink", r=1.2)
    else:
        c.point((x0 + 0.25 * w, yc), color="ink", hollow=True, r=2.6)


@figure("f4-09-lab-setup", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def setup(a, b):
    rect(a, 0, 0, 3.0, 4.6, color="ink", width=style.CTRL, fill=BOARD, layer=1)
    rect(a, 0, 0, 0.3, 4.6, color="ink", width=style.CTRL, fill=FENCE, layer=1)
    phone(a, 0.3, 0.5, 2.0, 3.6)
    o = (1.3, 2.1)
    a.path([o, (2.05, 2.1)], color="accent", width=style.VECTOR, arrow="->")
    a.path([o, (1.3, 2.85)], color="accent", width=style.VECTOR, arrow="->")
    a.label((2.05, 2.1), "x", pos="right", gap=2)
    a.label((1.3, 2.85), "y", pos="above", gap=2)
    a.point(o, color="accent", hollow=True, r=3.2)
    a.point(o, color="accent", r=1.1)
    a.label(o, "z", pos="below left", gap=4)
    a.path([(3.5, 2.6), (3.5, 3.8)], color="ink", width=style.VECTOR, arrow="->")
    a.text((3.5, 3.8), "north", pos="above", size="small")
    a.text((0.15, 0.0), "fence", pos="below", size="small")
    a.caption = "the phone on the board"

    rect(b, -0.25, -0.3, 0.0, 3.3, color="ink", width=style.CTRL, fill=FENCE, layer=1)
    rect(b, 1.95, -0.3, 2.2, 3.3, color="ink", width=style.CTRL, fill=FENCE, layer=1)
    rect(b, 4.15, -0.3, 4.4, 3.3, color="ink", width=style.CTRL, fill=FENCE, layer=1)
    phone(b, 0.0, 0.0, 1.5, 2.7)
    phone(b, 2.2, 0.0, 1.5, 2.7, top=False)
    phone(b, 4.4, 0.0, 1.5, 2.7, up=False)
    for x, name, parts in ((0.75, "A", "(Y,\\ X,\\ -Z)"), (2.95, "B", "(-Y,\\ -X,\\ -Z)"),
                           (5.15, "C", "(-Y,\\ X,\\ Z)")):
        b.label((x, 3.3), f"\\mathrm{{{name}}}", pos="above", gap=2)
        b.label((x, -0.3), parts, pos="below", size="small", gap=3)
    b.caption = "the three positions"
