"""T1, Chapter 6, fig:eng-predict. The question before the chapter: a toy Stirling engine on hot water and on ice.

(a) The toy engine of _t1_06 on a mug of water at 80 °C, in a room at 21 °C; the arrow round the flywheel shows that
it turns. (b) The same engine on a bowl of ice and water at 0 °C, with a question mark by the flywheel. A drawing, not
to scale. Asserted: the two differences of temperature that the plates see at the start, 59 K and 21 K, the second
well above the stall difference of about 8 K that the lab finds.
"""

from _t1_06 import COLD, HOT, toy, vessel

from phb.figlib import WIDE, figure, style

ROOM, WARM, ICE = 21.0, 80.0, 0.0
assert WARM - ROOM == 59.0 and ROOM - ICE == 21.0 and ROOM - ICE > 8.0

ALT = ("Two drawings of a toy Stirling engine, a short can with a flywheel on top, in a room at 21 degrees Celsius. "
       "(a) It stands on a mug of hot water at 80 degrees, and an arrow round its flywheel shows that it turns. "
       "(b) It stands on a bowl of ice and water at 0 degrees, and a question mark beside the flywheel asks what it "
       "does now.")


def scene(c, hot):
    w = toy(c, 0.0, 0.0, turn=30.0)
    if hot:
        level = vessel(c, 0.0, 0.0, "mug", HOT)
        c.label((0.0, level - 0.4), r"80\,^\circ\mathrm{C}", pos="center")
        cx, cy = w["wheel"]
        c.arc((cx, cy), w["r"] + 0.12, 20, 140, color="accent", width=style.CURVE, arrow="->")
    else:
        vessel(c, 0.0, 0.0, "bowl", COLD, ice=True)
        c.label((0.0, -0.78), r"0\,^\circ\mathrm{C}", pos="below")
        cx, cy = w["wheel"]
        c.label((cx + w["r"] + 0.2, cy), "?", pos="right", size="large")
    c.text((0.95, 1.85), "air", pos="left", gap=2)
    c.label((0.95, 1.85), r"21\,^\circ\mathrm{C}", pos="right", gap=2)


@figure("t1-06-predict", size=(WIDE, 2.2), panels=2, alt=ALT)
def predict(a, b):
    scene(a, True)
    a.caption = "hot water"
    scene(b, False)
    b.caption = "ice"
