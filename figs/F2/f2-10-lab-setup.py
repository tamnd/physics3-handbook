"""F2, Chapter 10, fig:gof-lab-setup. The set-up of the ringing-glass lab, side on (sec:gof-sound-decay-lab).

(a) A table; on it a folded towel, drawn as two layers joined by a fold, and a wine glass standing on the towel. A
pencil comes in from the upper left and touches the rim. A phone lies flat on the table to the right, its microphone
at the end toward the glass, and a double arrow from the stem of the glass to a dotted line above the microphone is
labelled with about 20 cm. Not to scale. (b) A sketch of the record, with no numbers on the axes: the level L_p in dB
against t, flat at the room level before the tap, a jump at the tap, then a straight fall in dB that bends into the
room level, drawn as the sum of a decaying tone and a steady floor. The asserts check that the sketch has the shape
the caption gives.
"""

import math

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

T0, PEAK, ROOM, SLOPE = 0.5, -12.0, -60.0, -18.0     # the sketch: tap time, top, room level, fall in dB per s
TEND = 4.5
GX, RIM, STEM = 0.62, 1.45, 0.72                      # the glass: axis, rim height, top of the stem
TW = 0.16                                             # the thickness of the folded towel
MIC = 2.0                                             # the end of the phone toward the glass


def sketch_level(t):
    if t < T0:
        return ROOM
    return 10 * math.log10(10 ** (ROOM / 10) + 10 ** ((PEAK + SLOPE * (t - T0)) / 10))


T_MEET = T0 + (ROOM - PEAK) / SLOPE                   # where the straight fall reaches the room level
assert T0 < T_MEET < TEND - 0.5
assert abs(sketch_level(T0) - PEAK) < 0.01 and abs(sketch_level(TEND) - ROOM) < 0.05
assert abs(sketch_level(T0 + 1.0) - (PEAK + SLOPE)) < 0.01          # straight in dB well above the room
assert MIC - GX > 1.0 and RIM > STEM > TW

ALT = ("Two panels, side on, not to scale. (a) A wine glass, labelled wine glass, stands on a folded towel, "
       "labelled towel, on a table, labelled table. A pencil, labelled pencil, comes in from the upper left and "
       "touches the rim of the glass. A phone, labelled phone, lies flat on the table to the right; a dot at its "
       "end toward the glass is labelled mic. A double arrow from the stem of the glass to a dotted line above the "
       "mic is labelled about 20 cm. "
       "(b) A sketch with no numbers on the axes: the level L_p in dB against the time t in s. The line runs flat at "
       "a low level, labelled room, jumps straight up at a moment labelled tap, falls along a straight slope, and "
       "bends into the flat room level again at the right.")


def bowl_half(y):
    return 0.24 * math.sqrt(max(0.0, (y - STEM) / (RIM - STEM)))


def setup(c):
    ph.ground(c, -0.35, 3.75, 0.0)
    c.label((3.75, 0.0), r"\text{table}", pos="above left", gap=3)
    for y0 in (0.0, TW / 2):                          # the towel, folded once: two layers and the fold at the left
        c.polygon([(0.05, y0), (1.25, y0), (1.25, y0 + TW / 2), (0.05, y0 + TW / 2)], color="ink",
                  width=style.CTRL, fill=tint("accent", 0.7))
    c.arc((0.05, TW / 2), TW / 2, 90, 270, color="ink", width=style.CTRL)
    c.label((1.07, TW), r"\text{towel}", pos="above", gap=3)
    base = TW
    c.polygon([(GX - 0.2, base), (GX + 0.2, base), (GX + 0.05, base + 0.04), (GX - 0.05, base + 0.04)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.85))
    c.polygon([(GX - 0.02, base + 0.04), (GX + 0.02, base + 0.04), (GX + 0.02, STEM), (GX - 0.02, STEM)],
              color="ink", width=style.CTRL, fill=tint("muted", 0.85))
    n = 24
    ys = [STEM + (RIM - STEM) * k / n for k in range(n + 1)]
    right = [(GX + bowl_half(y), y) for y in ys]
    left = [(GX - bowl_half(y), y) for y in reversed(ys)]
    c.polygon(right + left, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.label((GX + 0.24, RIM - 0.15), r"\text{wine glass}", pos="right", gap=4)
    tip = (GX - 0.25, RIM + 0.02)                     # the pencil, its tip on the rim at the left
    a = math.radians(152)
    u = (math.cos(a), math.sin(a))
    v = (-u[1], u[0])
    w, ln, cone = 0.035, 0.95, 0.12
    p0 = (tip[0] + cone * u[0], tip[1] + cone * u[1])
    p1 = (tip[0] + ln * u[0], tip[1] + ln * u[1])
    c.polygon([tip, (p0[0] + w * v[0], p0[1] + w * v[1]), (p1[0] + w * v[0], p1[1] + w * v[1]),
               (p1[0] - w * v[0], p1[1] - w * v[1]), (p0[0] - w * v[0], p0[1] - w * v[1])], color="ink",
              width=style.CTRL, fill=tint("accent", 0.5))
    c.label(p1, r"\text{pencil}", pos="above", gap=3)
    c.polygon([(MIC, 0.0), (MIC + 1.05, 0.0), (MIC + 1.05, 0.08), (MIC, 0.08)], color="ink", width=style.VECTOR,
              fill="muted")
    c.point((MIC + 0.04, 0.04), color="accent", r=1.6)
    c.label((MIC, 0.08), r"\text{mic}", pos="above left", gap=2)
    c.label((MIC + 0.55, 0.08), r"\text{phone}", pos="above", gap=3)
    yd = 0.56
    ph.dimension(c, (GX + 0.02, yd), (MIC + 0.04, yd), None, color="ink", ext=False)
    c.segment((MIC + 0.04, 0.1), (MIC + 0.04, yd), color="muted", width=style.CTRL, dash="dotted")
    c.label(((GX + MIC) / 2 + 0.03, yd), r"\approx 20\ \mathrm{cm}", pos="above", gap=3)


def sketch(c):
    f = ph.Frame(c, (0, TEND), (-70, 0), box=(0, 0, 2.0, 1.8))
    f.axes("t", "L_p", "s", "dB", xticks=(), yticks=(), grid=False, over=0.12)
    pts = [f(0, ROOM), f(T0, ROOM)] + [f(T0 + (TEND - T0) * k / 120, sketch_level(T0 + (TEND - T0) * k / 120))
                                       for k in range(121)]
    c.path(pts, color="accent", width=style.CURVE)
    c.label(f(T0, PEAK), r"\text{tap}", pos="above right", gap=3)
    c.label(f(TEND, ROOM), r"\text{room}", pos="below left", gap=3)


@figure("f2-10-lab-setup", size=(5.2, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def lab_setup(a, b):
    setup(a)
    sketch(b)
