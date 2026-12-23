"""S14, Chapter 11, fig:drg-hand-window (01-drg-air-pushes). A hand held out of the window of a car that moves to the
right, seen from the side, at one speed. The air streams past to the left (grey lines with arrow heads, in the frame
of the car). (a) The hand flat, palm down: a short arrow of the drag of the air. (b) The palm forward: a long arrow.
The arrows start at the back of the hand and point back. Not to scale; no numbers.
"""

from _s14_02a import open_arrow
from _s14_09a import hand

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. In each, a hand seen from the side sticks out of a car window, grey lines with arrow heads show "
       "the air streaming to the left past it, and an open arrow at the top points to the right, marked the car "
       "moves. (a) The hand lies flat, with its thin edge to the air, and a short red arrow marked drag of the air "
       "points to the left from its back edge. (b) The hand stands up with the palm facing forward, and a long red "
       "arrow marked drag of the air points to the left from its back.")


@figure("s14-11-hand-window", size=(4.7, 1.7), panels=2, share=True, alt=ALT)
def hand_window(a, b):
    for p, turn, L, cap in ((a, "down", 0.22, "flat"), (b, "right", 0.7, "palm forward")):
        p.caption = cap
        for y in (0.05, 0.55, 1.05):
            p.path([(1.05, y), (0.55, y)], color="muted", width=0.6, arrow="->")
        p.text((1.05, 1.05), "air", pos="right", gap=3)
        if turn == "down":
            hand(p, (0.15, 0.6), turn="down", size=0.9)
            tail = (-0.3, 0.6)
        else:
            hand(p, (0.15, 0.55), turn="right", size=0.9)
            tail = (0.05, 0.55)
        ph.force(p, tail, (-L, 0.0), kind="drag")
        if turn == "down":
            p.text((-0.55, 0.52), "drag of the air", pos="below", gap=2, color=ph.FORCES["drag"])
        else:
            p.text((tail[0] - 0.5 * L, tail[1]), "drag of the air", pos="above", gap=4, color=ph.FORCES["drag"])
        open_arrow(p, (-0.2, 1.45), (0.4, 1.45), color="ink", w=0.03, head=0.12)
        p.text((0.4, 1.45), "the car moves", pos="right", gap=4)
        p.view(-1.15, 1.35, -0.1, 1.6)
