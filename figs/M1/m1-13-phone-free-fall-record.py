"""M1, Chapter 13, fig:phone-free-fall-record. A model record of the accelerometer of a phone that is held still,
let go from 1.00 m and caught by a cushion (_m1_13.drop_record: a spring and a damper, 200 samples a second, a
noise of 0.05 m/s^2). The phone shows the size of the reading."""

from phb.figlib import figure, style, tint

from _m1_13 import DROP_HOLD, DROP_TFALL, G, Frame, drop_record

ALT = ("The reading of a phone accelerometer against time. While the phone is held, it reads about 9.8. During the "
       "fall of 0.45 seconds it reads zero. When the phone lands on the cushion the reading jumps to a peak of "
       "about 77. The phone bounces: it leaves the cushion and reads zero for about a third of a second, "
       "and then it lands again with a smaller peak of about 30.")


@figure("m1-13-phone-free-fall-record", size=(4.8, 2.2), alt=ALT)
def record(c):
    rec = drop_record()
    f = Frame(c, (0, 1.6), (-5, 80), (0.0, 0.0, 9.0, 3.2))
    f.axes(ylabel="\\text{reading}\\ (\\mathrm{m/s^2})", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6],
           yticks=[0, 20, 40, 60, 80], xat=-5)
    t0, t1 = DROP_HOLD, DROP_HOLD + DROP_TFALL
    c.path([f(t0, -5), f(t1, -5), f(t1, 80), f(t0, 80)], color=None, closed=True, fill=tint("accent", 0.9),
           layer=0)
    c.path([f(0, G), f(1.6, G)], color="ink", dash="dashed", width=style.CTRL)
    c.label(f(0.4, G), "g", pos="above")
    c.curve([f(t, r) for t, r in rec], color="accent", width=style.VECTOR)
    c.text(f(0.25, 18), "held", pos="center", color="mutedtext")
    c.text(f((t0 + t1) / 2, 18), "free fall", pos="center", color="mutedtext")
    c.text(f(1.2, 62), "on the cushion", pos="center", color="mutedtext")
    c.text(f(1.27, 18), "in the air", pos="center", color="mutedtext")
