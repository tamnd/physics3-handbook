"""M1, Chapter 7, fig:exr-sticky-wagons. The set-up of exr:sticky-wagons: a wagon of 20 t at 2.0 m/s toward a wagon of
30 t at rest; the couplings lock on contact."""

from _m1_07 import cart, ground, vel

from phb.figlib import FULL, figure, style, tint

ALT = ("Two railway wagons on a track. The wagon of 20 tonnes on the left moves right at 2.0 metres per second toward "
       "the wagon of 30 tonnes at rest on the right. Their couplings face each other.")


@figure("m1-07-exr-sticky-wagons", size=(FULL, 1.3), alt=ALT)
def wagons(c):
    ground(c, -0.3, 7.3, 0.0)
    cart(c, 1.3, 0.0, w=2.0, h=0.75, r=0.12, label=r"20\ \mathrm{t}", fill=tint("accent", 0.8))
    cart(c, 5.0, 0.0, w=2.6, h=0.75, r=0.12, label=r"30\ \mathrm{t}")
    for x, s in ((2.3, 1), (3.7, -1)):
        c.segment((x, 0.55), (x + 0.22 * s, 0.55), color="ink", width=style.VECTOR)
        c.segment((x + 0.22 * s, 0.45), (x + 0.22 * s, 0.65), color="ink", width=style.VECTOR)
    vel(c, (1.3, 1.3), 2.0, 0.45, label=r"2.0\ \mathrm{m/s}", pos="right")
    vel(c, (5.0, 1.3), 0.0, 0.45)
    c.text((3.0, 0.9), "couplings", pos="above", color="mutedtext")
