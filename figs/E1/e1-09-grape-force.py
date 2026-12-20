"""E1, Chapter 9, fig:mmt-grape-force. (a) A stack of four disc magnets (each 10 mm across and 5 mm thick), north
face up, and a grape of diameter 22 mm with its lowest point 3 mm above the stack; drawn to scale. (b) The field
B_z on the axis above the stack, from the formula of a uniformly magnetized cylinder of radius a and length h,
B_z = (mu_0 M/2) [(z + h)/sqrt((z + h)^2 + a^2) - z/sqrt(z^2 + a^2)], with mu_0 M = 1.28 T, a = 5 mm, h = 20 mm,
and z measured from the top face. The field falls from 0.30 T at the bottom of the grape (z = 3 mm, assert) to a few
hundredths of a tesla at its middle, so most of the push acts on the part of the grape nearest the magnet."""

import math

import numpy as np
from _e1_03 import Frame
from _e1_09 import magnet

from phb.figlib import FULL, figure, style, tint

A, HH, BM = 5.0, 20.0, 1.28
RG, GAP = 11.0, 3.0


def bz(z):
    return BM / 2 * ((z + HH) / math.sqrt((z + HH) ** 2 + A * A) - z / math.sqrt(z * z + A * A))


assert abs(bz(GAP) - 0.30) < 0.005
assert bz(GAP + RG) < 0.04

ALT = ("(a) A side view, to scale, of a stack of four disc magnets with a grape just above it. (b) A graph of the "
       "field of the stack along its axis against the height above its top face, from 0 to 30 millimetres. The "
       "field is 0.3 tesla at the bottom of the grape and falls quickly with height; a band marks the heights "
       "that the grape fills.")


@figure("e1-09-grape-force", size=(FULL, 2.4), panels=2, ratios=(1, 2), share=False, alt=ALT)
def grape(a, b):
    a.view(-14, 14, -22, 30)
    for k in range(4):
        magnet(a, -A, -HH + 5 * k, A, -HH + 5 * k + 5, north_up=True, labels=False)
    a.label((A + 1, -10), r"\mathbf{M}", pos="right")
    a.circle((0, GAP + RG), RG, color="ink", width=style.CTRL, fill=tint("muted", 0.75))
    a.text((0, GAP + RG), "grape", pos="center")
    a.segment((-A - 3, 0), (A + 3, 0), color="muted", width=style.GRID, dash="dashed")
    a.label((-A - 3, 0), "z = 0", pos="left")
    a.caption = "the set-up"

    zs = np.linspace(0, 30, 200)
    f = Frame(b, (0, 30), (0, 0.6), (0, 0, 3.0, 1.75))
    f.axes(r"z\ (\mathrm{mm})", r"B_z\ (\mathrm{T})", xticks=(0, 10, 20, 30), yticks=(0, 0.2, 0.4, 0.6), nd=1)
    b.path([f(GAP, 0), f(GAP + 2 * RG, 0), f(GAP + 2 * RG, 0.6), f(GAP, 0.6)], color=None, closed=True,
           fill=tint("muted", 0.85), layer=0)
    f.curve(zs, [bz(z) for z in zs], color="accent")
    f.mark(GAP, bz(GAP), color="accent")
    b.label(f(GAP, bz(GAP)), r"0.30\,\mathrm{T}", pos="right", color="accent")
    b.text(f(GAP + RG, 0.5), "grape", pos="center")
    b.caption = "the field on the axis"
