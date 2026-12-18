"""M1, Chapter 1, fig:opening-strobe. A falling ball lit by a flash every 0.05 s, and its distance against time.

The picture is drawn from the model d = g t^2 / 2 with g = 9.81 m/s^2, not from a photograph. Panel (a) has the ball at
each flash beside a ruler in centimetres; panel (b) has the same ten distances as points on a graph, with the distance up. The time axis of
(b) is drawn at 1 s = 200 cm of the drawing, so that both panels share one scale and the balls stay round.
"""

from _m1_01 import G_MODEL, ball

from phb.figlib import FULL, figure, style

DT = 0.05
TIMES = [k * DT for k in range(10)]
D = [100 * G_MODEL * t * t / 2 for t in TIMES]  # cm
assert abs(D[-1] - 99.3) < 0.1 and abs(D[1] - 1.23) < 0.01
SX = 200.0  # cm of drawing for 1 s


ALT = ("Left: ten images of a ball beside a vertical ruler marked from 0 to 100 centimetres; the gaps between images "
       "grow as the ball falls. Right: the ten distances plotted against time from 0 to 0.45 s lie on a curve that "
       "gets steeper.")


@figure("m1-01-opening-strobe", size=(FULL, 3.6), panels=2, ratios=(1, 2.1), alt=ALT)
def opening(a, b):
    for x in (-16, 16):
        a.segment((x, 3), (x, 3), color=None)
    a.segment((-9, 0), (-9, -100), color="ink", width=style.AXIS)
    for k in range(0, 101, 5):
        big = k % 10 == 0
        a.segment((-9, -k), (-9 + (3.5 if big else 2), -k), color="ink", width=style.AXIS)
        if big:
            a.label((-9, -k), str(k), pos="left", size="scriptsize", gap=1.5)
    a.label((-9, 5), r"\mathrm{cm}", pos="center", size="scriptsize")
    for k, d in enumerate(D):
        ball(a, (2, -d), 2.0)
        # the images 0 and 1 overlap, so their numbers fan out up and down
        y = {0: 2.0, 1: -1.6}.get(k, -d)
        a.helper((5, -d), (9, y))
        a.label((9, y), str(k), pos="right", size="scriptsize", gap=1.0)
    a.caption = "the ball at each flash"
    b.axes(0, SX * 0.47, 0, 100, xlabel="t\\,(\\mathrm{s})", ylabel="d\\,(\\mathrm{cm})",
           xticks=[SX * t for t in (0.1, 0.2, 0.3, 0.4)], xticklabels=["0.1", "0.2", "0.3", "0.4"],
           yticks=[20, 40, 60, 80, 100], grid=True)
    b.curve([(SX * t / 100, 100 * G_MODEL * (t / 100) ** 2 / 2) for t in range(0, 46)], color="muted",
            width=style.CONSTR)
    for t, d in zip(TIMES, D):
        b.point((SX * t, d), color="accent", r=2.0)
    b.caption = "distance fallen against time"
