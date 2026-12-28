"""R1, Chapter 4, fig:lrt-three and sec:lrt-consequences. Three effects from one transformation, for a train at 0.6c
(gamma = 1.25), drawn in the frame of the platform. The numbers are those of _r1_03.

(a) Time dilation: a clock of the train passes two clocks of the platform 1.80 km apart. They read 10.0 us apart and
the train clock 8.0 us. The hollow dot is the train clock at the start.
(b) Length contraction: a train 1.80 km long at rest has its ends marked at once on the platform, 1.44 km apart.
(c) The lag: two clocks at the ends of that train, set by Einstein's rule on the train, read at one moment of the
platform. The rear clock is ahead by L0 v/c^2 = 3.6 us. One scale for the three panels.
"""

from _r1_03 import D_TRAIN, G_T, LAG_T, T_TRAIN, T_TRIP

from phb.figlib import FULL, figure, style, tint

K = 1.15e-3                       # units of the drawing per metre
XB = K * D_TRAIN
XL = K * D_TRAIN / G_T            # the moving train on the platform
H = 0.24
WIN = (-0.45, 2.85, -0.5, 0.62)
US = r"\ \mu\mathrm{s}"
READ = {"trip": f"{T_TRIP * 1e6:.1f}", "train": f"{T_TRAIN * 1e6:.1f}", "lag": f"{LAG_T * 1e6:.1f}"}
assert READ == {"trip": "10.0", "train": "8.0", "lag": "3.6"} and round(XL / K) == 1440

ALT = ("Three panels, two above and one below, all in the frame of the platform, with the train moving to the right at "
       "0.6 c. In the first, a clock of the train passes clock A of the platform, both reading 0, and later clock B, "
       "1.80 kilometres further on. B reads 10.0 microseconds and the train clock 8.0. In the second, a train of rest "
       "length 1.80 kilometres has its two ends marked on the platform at one moment, 1.44 kilometres apart. In the "
       "third, the same train carries a clock at each end. At one moment of the platform the rear clock reads 3.6 "
       "microseconds and the front clock 0.")


def platform(c):
    c.segment((-0.3, 0.0), (2.55, 0.0), color="ink", width=style.CONSTR)


def car(c, x0, x1):
    c.polygon([(x0, 0.05), (x1, 0.05), (x1, 0.05 + H), (x0, 0.05 + H)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))


def speed(c, x):
    c.arrow((x, 0.17), (x + 0.45, 0.17), color="ink", width=style.VECTOR, label=r"0.6c", pos="right")


@figure("r1-04-three", size=(FULL, 2.4), panels=3, cols=2, alt=ALT)
def three(a, b, cc):
    for c in (a, b, cc):
        c.view(*WIN)
        platform(c)
    # (a) time dilation
    for x, name, read in ((0.0, "A", "0"), (XB, "B", READ["trip"] + US)):
        a.point((x, 0.0), color="ink", r=2.6)
        a.label((x, 0.0), r"\mathrm{" + name + r"}:\ " + read, pos="below", gap=5)
    a.point((0.0, 0.2), color="accent", r=3.2, hollow=True)
    a.label((0.0, 0.2), "0", pos="above", color="accent", gap=4)
    a.point((XB, 0.2), color="accent", r=3.2)
    a.label((XB, 0.2), READ["train"] + US, pos="above", color="accent", gap=4)
    a.arrow((0.25, 0.2), (0.75, 0.2), color="accent", width=style.VECTOR, label=r"0.6c", pos="right")
    a.caption = "time dilation"
    # (b) length contraction
    car(b, 0.0, XL)
    speed(b, XL + 0.1)
    for x in (0.0, XL):
        b.segment((x, -0.12), (x, 0.0), color="accent", width=style.VECTOR)
    b.label((XL / 2, 0.05 + H), r"L_0 = 1.80\ \mathrm{km}", pos="above", gap=3)
    b.label((XL / 2, -0.12), r"1.44\ \mathrm{km}", pos="below", gap=3)
    b.segment((0.0, -0.08), (XL, -0.08), color="muted", width=style.CONSTR)
    b.caption = "length contraction"
    # (c) the lag
    car(cc, 0.0, XL)
    speed(cc, XL + 0.1)
    for x, read, word in ((0.0, READ["lag"] + US, "rear"), (XL, "0", "front")):
        cc.point((x + (0.1 if x == 0 else -0.1), 0.05 + H / 2), color="accent", r=3.2)
        cc.label((x + (0.1 if x == 0 else -0.1), 0.05 + H), read, pos="above", color="accent", gap=3)
        cc.text((x, 0.0), word, pos="below", gap=4)
    cc.caption = "the lag"
