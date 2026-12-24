"""T1, Chapter 14, fig:stt-lab-setup. The kit of lab:stt-beads, not to scale.

(a) From the side: a tray with beads on a table, and a phone looks down on it from two strips of wood that lie across
two stacks of books. (b) Two frames of the film, 1/15 s apart, laid on each other: open circles are the beads of the
first frame, filled ones those of the second, and an arrow joins the two places of a bead. Places and velocities by lot,
with the generator of _t1_14, seed 7.
A drawing: the only numbers are the 1/15 s and the ruler of 10 cm, which is drawn to the scale of the tray of 30 cm.
"""

import math

from _t1_14 import lot

from phb.figlib import FULL, figure, style, tint

TRAY, S = 30.0, 0.09                # the tray in cm, and the scale of panel (b)

ALT = ("(a) From the side: two stacks of books stand on a table, and two strips of wood lie across them. "
       "A phone on the strips looks down. Between the stacks lies a tray with a low rim and a layer of small beads. A double arrow shows "
       "that the tray is shaken from side to side. (b) A tray from above with a ruler of 10 centimetres along one "
       "side. Twelve open circles are joined by arrows of different lengths and directions to twelve filled circles.")


def beads():
    rnd, out = lot(7), []
    while len(out) < 12:
        x, y = 3 + 24 * rnd(), 3 + 14 * rnd()
        v, a = 2.2 * math.sqrt(-math.log(rnd())), 2 * math.pi * rnd()
        q = (x + v * math.cos(a), y + v * math.sin(a))
        ends = [p for b in out for p in b]
        free = all(math.dist(p, e) > 2.2 for p in ((x, y), q) for e in ends)
        if 1 < q[0] < 29 and 1 < q[1] < 19 and v > 0.9 and free:
            out.append(((x, y), q))
    return out


@figure("t1-14-lab-setup", size=(FULL, 2.4), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def lab_setup(a, b):
    a.path([(-2.0, 0), (2.0, 0)], color="ink", width=style.CURVE)
    for s in (-1, 1):
        for k in range(6):
            w = 0.36 + 0.05 * (k * 7 % 3)
            x = s * 1.5
            a.polygon([(x - w, 0.27 * k), (x + w, 0.27 * k), (x + w, 0.27 * (k + 1)), (x - w, 0.27 * (k + 1))],
                      fill=tint(("series2", "series3", "series4")[k % 3], 0.65), color="ink", width=style.CTRL)
    a.text((-1.5, 0), "books", pos="below", gap=4)
    a.polygon([(-1.6, 1.62), (1.6, 1.62), (1.6, 1.70), (-1.6, 1.70)], fill=tint("series2", 0.7), color="ink",
              width=style.CTRL)
    a.text((-1.0, 1.70), "strips of wood", pos="above", gap=3)
    a.rounded_rect(-0.12, 1.70, 0.78, 1.80, 0.03, fill=tint("muted", 0.6), color="ink", width=style.VECTOR)
    a.text((0.33, 1.80), "phone", pos="above", gap=3)
    a.point((0, 1.6), color="ink", r=2)
    for s in (-1, 1):
        a.path([(0, 1.58), (0.8 * s, 0.25)], color="muted", width=style.CTRL, dash="dashed")
    a.path([(-0.85, 0.24), (-0.85, 0.05), (0.85, 0.05), (0.85, 0.24)], color="ink", width=2.0)
    for x in (-0.7, -0.48, -0.31, -0.02, 0.17, 0.42, 0.55, 0.74):
        a.circle((x, 0.12), 0.05, fill=tint("series1", 0.3), color="series1", width=style.CTRL)
    a.path([(-0.35, 0.42), (0.35, 0.42)], color="series5", width=style.VECTOR, arrow="<->")
    a.text((0, 0), "tray with beads", pos="below", gap=4)
    a.caption = "the kit"
    b.rounded_rect(0, 0, TRAY * S, 20 * S, 0.08, color="ink", width=2.0, fill="white")
    for p, q in beads():
        p, q = [(S * x, S * y) for x, y in (p, q)]
        b.arrow(p, q, color="series5", width=style.VECTOR)
        b.circle(p, 0.045, color="series1", width=style.CTRL, fill="white")
        b.circle(q, 0.045, color="series1", width=style.CTRL, fill=tint("series1", 0.2))
    b.polygon([(0.6, -0.32), (0.6 + 10 * S, -0.32), (0.6 + 10 * S, -0.16), (0.6, -0.16)], fill=tint("series2", 0.7),
              color="ink", width=style.CTRL)
    for k in range(1, 10):
        b.path([(0.6 + k * S, -0.16), (0.6 + k * S, -0.24 if k % 5 else -0.28)], color="ink", width=style.CTRL)
    b.label((0.6 + 10 * S, -0.24), r"10\ \mathrm{cm}", pos="right", gap=3)
    b.caption = "two frames, one on the other"
