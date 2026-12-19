"""M1, Chapter 6, fig:exr-car-power-100. The free-body diagram of a car at constant velocity on a level road, as a
side view: the weight F_g, the normal forces F_N at the wheels, the forward force f of the road on the driven front
wheels, the rolling resistance F_r and the drag F_D, drawn at the rear of the body. Not to scale."""

from _m1_06 import ground

from phb.figlib import FULL, figure, style, tint

ALT = ("The side view of a car that moves to the right on a level road. Arrows show the weight down from the centre "
       "of the car, a normal force up at each wheel, the forward force f of the road at the front wheel, the rolling "
       "resistance back at the rear wheel and the drag of the air, drawn back from the rear of the body.")


@figure("m1-06-exr-car-power-100", size=(FULL * 0.6, 1.7), alt=ALT)
def car(c):
    ground(c, -0.7, 4.4, 0.0)
    r = 0.32
    body = [(0.1, 0.3), (3.7, 0.3), (3.8, 0.75), (2.8, 0.85), (2.2, 1.35), (1.0, 1.35), (0.4, 0.85), (0.05, 0.8)]
    c.polygon(body, fill=tint("muted", 0.8), color="ink", width=style.VECTOR)
    rear, front = (0.85, r), (3.05, r)
    for w in (rear, front):
        c.circle(w, r, color="ink", width=style.VECTOR, fill="white")
    cm = (1.95, 0.75)
    c.point(cm, r=2.0)
    c.arrow(cm, (cm[0], cm[1] - 0.95), color="accent", width=style.CURVE, label=r"\mathbf{F}_g", pos="right")
    for x in (rear[0], front[0]):
        c.arrow((x, 0.0), (x, 0.6), color="accent", width=style.CURVE)
    c.label((front[0], 0.6), r"\mathbf{F}_N", pos="above right", color="accent", halo=True)
    c.arrow((front[0], 0.0), (front[0] + 0.75, 0.0), color="accent", width=style.CURVE, label=r"\mathbf{F}_f",
            pos="below")
    c.arrow((rear[0], 0.0), (rear[0] - 0.4, 0.0), color="accent", width=style.CURVE, label=r"\mathbf{F}_r",
            pos="below")
    c.arrow((0.06, 0.65), (-0.6, 0.65), color="accent", width=style.CURVE, label=r"\mathbf{F}_D", pos="above")
    c.arrow((0.2, 1.75), (1.1, 1.75), color="muted", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
