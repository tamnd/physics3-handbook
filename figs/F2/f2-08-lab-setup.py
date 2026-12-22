"""F2, Chapter 8, fig:cmb-lab-setup. The set-up of the free-fall lab (_f2_08, lab:cmb-free-fall), side on, in metres.

(a) A ruler on a table, one end over the edge, with the ball on that end; an arrow marks the flick of a finger that
knocks the ruler away, a dashed line the fall of the ball, and the ball is drawn again, faint, on the floor; a double
arrow marks the height H from the floor to the bottom of the ball. (b) The phone lies on the table near the ruler, its
microphone a dot at its end; arcs mark the tap at the end of the ruler and the landing on the floor, and an arrow runs
from the landing up to the phone, about 1 m. (c) A tape stands on the floor beside the ball and reads H at the bottom
of the ball. The table, the ruler and H = FF_H are to scale; the ball and the phone are drawn larger.
"""

import math

from _f2_08 import FF_H, FF_PATH

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert FF_H == 1.000 and FF_PATH == 1.00
TOP, SLAB, RT = FF_H - 0.012, 0.04, 0.012          # the top of the table, its thickness, the ruler
R = 0.045                                           # the ball, drawn larger
XB = 0.085                                          # the centre of the ball, over the end of the ruler
RX0, RX1 = -0.32, 0.13                              # the ruler, its end over the edge at x = 0
assert abs(TOP + RT - FF_H) < 1e-12 and RX0 < 0 < XB - R < XB + R < RX1 + 0.03

ALT = ("Three panels, side on. (a) A table at the left with its top near 1 m. A ruler lies on it, one end over the "
       "edge of the table, labelled ruler, and a ball, labelled ball, rests on that end. A short arrow labelled "
       "flick points at the end of the ruler. A dashed line runs from the ball down to the floor, where the ball is "
       "drawn again, faint. A double arrow at the right, labelled H, runs from the floor up to the bottom of the "
       "ball. (b) The same table, ruler and ball. A flat phone, labelled phone, lies on the table a little behind "
       "the ruler, with a dot at its end for the microphone. Small arcs at the end of the ruler are labelled tap. "
       "Arcs on the floor below the ball mark the landing, and an arrow runs from them up to the microphone, "
       "labelled about 1 m. (c) The same table, ruler and ball, and an upright tape with ticks beside the ball, "
       "labelled tape, standing on the floor. A dotted level line joins the bottom of the ball to the tape, and a "
       "double arrow beside the tape, labelled H, runs from the floor to that line.")


def scene(c, ball=True):
    """The floor, the table, the ruler over the edge and the ball on its end."""
    ph.ground(c, -0.75, 0.45, 0.0)
    c.polygon([(-0.7, TOP - SLAB), (0, TOP - SLAB), (0, TOP), (-0.7, TOP)], color="ink", width=style.VECTOR,
              fill="light")
    for x in (-0.64, -0.08):
        c.polygon([(x, 0), (x + 0.035, 0), (x + 0.035, TOP - SLAB), (x, TOP - SLAB)], color="ink",
                  width=style.CTRL, fill="light")
    c.polygon([(RX0, TOP), (RX1, TOP), (RX1, TOP + RT), (RX0, TOP + RT)], color="ink", width=style.CTRL,
              fill=tint("muted", 0.5))
    if ball:
        c.circle((XB, FF_H + R), R, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))


def drop(c):
    scene(c)
    c.label((RX0 + 0.02, TOP + RT), r"\text{ruler}", pos="above", gap=3)
    c.label((XB, FF_H + 2 * R), r"\text{ball}", pos="above", gap=3)
    c.arrow((RX1 + 0.17, TOP + RT / 2), (RX1 + 0.02, TOP + RT / 2), color="accent", width=style.VECTOR)
    c.label((RX1 + 0.17, TOP + RT / 2), r"\text{flick}", pos="right", gap=3, color="accent")
    c.segment((XB, FF_H), (XB, 2 * R + 0.02), color="accent", width=style.CTRL, dash="dashed", arrow="->")
    c.circle((XB, R), R, color="muted", width=style.CONSTR, fill=tint("accent", 0.85))
    ph.dimension(c, (XB + R, 0), (XB + R, FF_H), "H", offset=-0.2, color="ink")


def listen(c):
    scene(c)
    px0, px1, pt = -0.58, -0.42, 0.018              # the phone, flat on the table
    c.rounded_rect(px0, TOP, px1, TOP + pt, 0.006, color="ink", width=style.VECTOR, fill="muted")
    mic = (px1, TOP + pt / 2)
    c.point(mic, color="ink", r=1.4)
    c.label(((px0 + px1) / 2, TOP + pt), r"\text{phone}", pos="above", gap=3)
    for r in (0.04, 0.07):                           # the tap of the finger on the end of the ruler
        c.arc((RX1, TOP + RT / 2), r, -40, 40, color="accent", width=style.CTRL)
    c.label((RX1 + 0.08, TOP + RT / 2), r"\text{tap}", pos="right", gap=3, color="accent")
    c.circle((XB, R), R, color="muted", width=style.CONSTR, fill=tint("accent", 0.85))
    for r in (0.09, 0.13):                           # the landing on the floor
        c.arc((XB, 0.0), r, 30, 150, color="accent", width=style.CTRL)
    c.arrow((XB - 0.06, 0.16), (mic[0] + 0.03, mic[1] - 0.05), color="accent", width=style.VECTOR, dash="dashed")
    y = 0.30                                         # the label sits right of the arrow, clear of the legs
    xa = XB - 0.06 + (mic[0] - XB + 0.06) * (y - 0.16) / (mic[1] - 0.05 - 0.16)
    c.label((xa, y), r"\text{about } 1\ \mathrm{m}", pos="right", gap=6)
    assert math.dist((XB, 0.0), mic) < 1.15


def tape(c):
    scene(c)
    x0, w, top = XB + R + 0.07, 0.035, FF_H + 0.08   # the tape, standing on the floor beside the ball
    c.polygon([(x0, 0), (x0 + w, 0), (x0 + w, top), (x0, top)], color="ink", width=style.CTRL, fill="white")
    for k in range(1, 11):
        y = 0.1 * k
        c.segment((x0, y), (x0 + (0.02 if k % 5 == 0 else 0.012), y), color="ink", width=style.CONSTR)
    c.segment((XB, FF_H), (x0 + w, FF_H), color="muted", width=style.CTRL, dash="dotted")
    c.label((x0 + w / 2, top), r"\text{tape}", pos="above", gap=3)   # above the tape, clear of the legs
    ph.dimension(c, (x0 + w, 0), (x0 + w, FF_H), "H", offset=-0.14, color="ink")


@figure("f2-08-lab-setup", size=(5.2, 2.3), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def lab_setup(a, b, c):
    drop(a)
    listen(b)
    tape(c)
