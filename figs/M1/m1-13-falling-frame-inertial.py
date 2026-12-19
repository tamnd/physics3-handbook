"""M1, Chapter 13, fig:falling-frame-inertial. A capsule falls freely, and a person inside throws a ball across it
at 1.0 m/s. (a) In the frame of the ground both fall: the ball moves on a parabola and stays level with its start in
the capsule. (b) In the frame of the capsule the ball moves on a straight line at constant speed. Positions every
0.15 s from 0 to 0.60 s."""

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import G, box

ALT = ("Left, seen from the ground: a capsule drawn at five equal times as it falls, each lower than the one before "
       "and further apart. The ball inside moves to the right and down on a curve, and at each time it is at the "
       "same height in the capsule. Right, seen from inside the capsule: the capsule stays put and the dots of the "
       "ball lie on a straight horizontal line, equally spaced.")

V, TS = 1.0, [0.0, 0.15, 0.30, 0.45, 0.60]
W, H = 1.0, 0.8
Y0 = 0.4   # the height of the ball above the floor of the capsule


@figure("m1-13-falling-frame-inertial", size=(WIDE, 2.9), panels=2, ratios=(1, 1), share=True, alt=ALT)
def falling(a, b):
    for i, t in enumerate(TS):
        drop = G * t * t / 2
        last = i == len(TS) - 1
        box(a, 0.0, -drop, W, H - drop, color="ink" if last else "muted",
            fill=tint("muted", 0.92) if last else None, width=style.VECTOR if last else style.CTRL)
        a.point((0.1 + V * t, Y0 - drop), color="accent", r=2.0)
    a.curve([(0.1 + V * 0.015 * i, Y0 - G * (0.015 * i) ** 2 / 2) for i in range(41)], color="accent",
            width=style.CTRL, dash="dashed")
    a.arrow((1.5, 0.6), (1.5, -0.4), color="ink", label="\\mathbf{g}", pos="right")
    a.caption = "frame of the ground"
    box(b, 0.0, 0.0, W, H, color="ink", fill=tint("muted", 0.94))
    for t in TS:
        b.point((0.1 + V * t, Y0), color="accent", r=2.0)
    b.arrow((0.1, Y0 + 0.17), (0.5, Y0 + 0.17), color="accent", label="\\mathbf{v}'", pos="above")
    b.caption = "frame of the capsule"
    assert abs(G * 0.6 ** 2 / 2 - 1.765) < 0.001
