"""S14, Chapter 11, fig:drg-drag-speed (01-drg-air-pushes, ex:drg-car). The drag F_D = b v^2 of a car with
b = 0.40 kg/m (CAR_B of _s14_11a.py) for speeds from 0 to 65 m/s, with dots at 30 m/s (360 N) and at 60 m/s (1440 N)
and dashed guides to the axes. The guides are marked v and 2v on the speed axis, F_D and 4F_D on the drag axis.
"""

from _s14_11a import CAR_B, CAR_F, CAR_F2, CAR_V

from phb.figlib import figure
from phb.figlib import physics as ph

assert (CAR_V, round(CAR_F), round(CAR_F2)) == (30.0, 360, 1440)

ALT = ("A graph of the drag in newtons, from 0 to 1200 and beyond, against the speed in metres per second, from 0 to 60. A curve "
       "starts flat at zero and bends up more and more steeply. Two dots on the curve, at 30 and 60 metres per "
       "second, have dashed lines to the two axes, marked v and 2v on the speed axis and F sub D and 4 F sub D on "
       "the drag axis. The second dot is four times as high as the first.")


@figure("s14-11-drag-speed", size=(4.7, 2.3), aspect="auto", alt=ALT)
def drag_speed(c):
    f = ph.Frame(c, (0, 65), (0, 1650), box=(0, 0, 3.6, 1.9))
    f.axes("v", "F_D", "m/s", "N", xticks=[0, 20, 40, 60], yticks=[0, 400, 800, 1200], grid=False,
           over=(0.15, 0.12))
    f.curve(lambda v: CAR_B * v * v, 0, 64, color="accent")
    for v, F, lv, lf in ((CAR_V, CAR_F, "v", "F_D"), (2 * CAR_V, CAR_F2, "2v", "4F_D")):
        c.path([f(v, 0), f(v, F)], color="muted", dash="dashed")
        c.path([f(0, F), f(v, F)], color="muted", dash="dashed")
        f.point(v, F)
        c.label(f(v, 0) + (0.0, 0.17), lv, pos="right", gap=3)
        c.label(f(0, F) + (0.12, 0.0), lf, pos="above", gap=3)
