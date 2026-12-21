"""M1, Chapter 11, fig:pendulum-lab. The phone pendulum of lab:phone-pendulum-g. (a) The set-up: two strings in a V
hold the phone below a fixed support, over a cushion; L is the vertical distance from the line of the support to the
centre of the phone, and the phone swings at right angles to the page. (b) The plot of the analysis, T^2 L against
L^2, a straight line with the slope 4 pi^2/g and the intercept 4 pi^2 k^2/g. The points are computed for g = 9.80 m/s^2
and a radius of gyration k = 4.5 cm, from T = 2 pi sqrt((L^2 + k^2)/(g L)); they are not a measurement."""

import math

from _m1_11 import Frame

from phb.figlib import FULL, figure, style, tint

GL, K = 9.80, 0.045
LS = [0.40, 0.55, 0.70, 0.85, 1.00]


def period(L):
    return 2 * math.pi * math.sqrt((L * L + K * K) / (GL * L))


PTS = [(L * L, period(L) ** 2 * L) for L in LS]
SLOPE = 4 * math.pi ** 2 / GL
assert f"{period(1.0):.4f}" == "2.0091" and f"{PTS[-1][1]:.4f}" == "4.0366" and f"{SLOPE:.4f}" == "4.0284"

ALT = ("(a) A drawing of the set-up: a bar fixed at the top, two strings that go down in a V to a phone, and a cushion "
       "on the floor below. L is the height from the bar down to the centre of the phone. (b) A graph of T squared "
       "times L against L squared, with five points on a straight line from L squared 0.16 to 1 square metre. The "
       "slope of the line is 4 pi squared over g. The points are simulated, not measured.")


@figure("m1-11-pendulum-lab", size=(FULL, 2.4), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def lab(a, b):
    # (a) the set-up
    a.polygon([(-0.9, 2.0), (0.9, 2.0), (0.9, 2.12), (-0.9, 2.12)], fill=tint("muted", 0.5), color="ink",
              width=style.VECTOR)
    a.text((0, 2.12), "fixed support", pos="above", size="small")
    top1, top2 = (-0.6, 2.0), (0.6, 2.0)
    a.segment(top1, (-0.15, 0.75), color="ink", width=style.VECTOR)     # taped to the upper corners of the case
    a.segment(top2, (0.15, 0.75), color="ink", width=style.VECTOR)
    a.rounded_rect(-0.16, 0.35, 0.16, 0.75, 0.04, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    a.point((0, 0.55), color="ink", r=1.4)
    a.text((0.16, 0.55), "phone", pos="right", size="small")
    a.rounded_rect(-0.6, -0.15, 0.6, 0.05, 0.08, color="muted", width=style.VECTOR, fill=tint("muted", 0.8))
    a.text((0, -0.15), "cushion", pos="below", size="small", color="mutedtext")
    a.arrow((-0.85, 2.0), (-0.85, 0.55), color="ink", width=style.VECTOR, both=True)
    a.label((-0.85, 1.28), "L", pos="left", size="small")
    a.helper((-0.85, 0.55), (0, 0.55))
    # (b) the plot of T^2 L against L^2
    F = Frame(b, (0, 1.1), (0, 4.5), (0, 0, 3.0, 1.9))
    F.axes(xlabel=r"L^2 / \mathrm{m^2}", ylabel=r"T^2L / (\mathrm{s^2\,m})", xticks=[0, 0.25, 0.5, 0.75, 1.0],
           yticks=[0, 1, 2, 3, 4], over=0.25)
    k2 = 4 * math.pi ** 2 * K * K / GL
    b.path(F.fn(lambda x: SLOPE * x + k2, 0, 1.08), color="accent", width=style.VECTOR)
    for x, y in PTS:
        b.point(F(x, y), color="ink", r=2.2)
    b.label(F(0.55, SLOPE * 0.55 + k2), r"\text{slope } 4\pi^2/g", pos="above left", size="small", gap=6)
    b.text(F(1.08, 0.5), "simulated, not measured", pos="left", size="small", color="mutedtext")
