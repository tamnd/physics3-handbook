"""B1, Chapter 6, fig:cok-egg-model, Section 3 (a model egg). (a) An egg in section, its long axis across, with the
shell, the white, the yolk and the air cell at the blunt end (a sketch). (b) The model egg: a sphere of radius R with
the density of water and one diffusivity D, the edge of the yolk dashed at 0.70 R (_b1_06.YOLK)."""

import math

from phb.figlib import figure

from _b1_06 import YOLK

ALT = ("Two drawings side by side. (a) An egg cut along its length, the blunt end on the right: a thin shell, a "
       "white inside it, a round yolk near the middle and a small air cell at the blunt end, each named. (b) A "
       "circle of radius R with a dashed circle inside it of radius 0.70 R, the edge of the yolk; the words one D, "
       "rho = 1000 kg/m^3 are written under it.")


def egg(w, n=160):
    a, b = w * 0.65, w / 2
    return [(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n) * (1 + 0.12 * math.cos(2 * math.pi * k / n)))
            for k in range(n)]


@figure("b1-06-egg-model", size=(4.5, 2.1), panels=2, alt=ALT)
def egg_model(a, b):
    out = egg(2.0)
    a.region(out, color="accent", k=0.9)
    a.polygon(out, color="ink", width=1.4)
    cell = [(1.30 * math.cos(t) , 0.62 * math.sin(t)) for t in [math.radians(-35 + 70 * k / 40) for k in range(41)]]
    a.region([(1.02, cell[0][1])] + cell + [(1.02, cell[-1][1])], color="white", k=0.0)
    a.path([(1.02, cell[0][1]), (1.02, cell[-1][1])], color="ink", width=0.5)
    a.region([(-0.1 + 0.48 * math.cos(2 * math.pi * k / 90), 0.48 * math.sin(2 * math.pi * k / 90)) for k in range(90)],
             color="accent", k=0.45, edge="ink", width=0.6)
    a.text((-0.1, 0), "yolk")
    a.text((-0.1, 0.72), "white")
    a.segment((0.55, -0.92), (0.75, -1.25), color="muted", width=0.4)
    a.text((0.75, -1.25), "shell", pos="below")
    a.segment((1.15, 0.12), (1.45, 0.95), color="muted", width=0.4)
    a.text((1.45, 0.95), "air cell", pos="above")
    a.caption = "an egg"
    r = 1.0
    b.region([(r * math.cos(2 * math.pi * k / 144), r * math.sin(2 * math.pi * k / 144)) for k in range(144)],
             color="accent", k=0.9)
    b.circle((0, 0), r, color="ink", width=1.0)
    b.circle((0, 0), YOLK * r, color="ink", width=0.6, dash="dashed")
    b.point((0, 0), r=1.4)
    b.segment((0, 0), (r * math.cos(math.radians(40)), r * math.sin(math.radians(40))), color="ink", width=0.6)
    b.label((0.5 * math.cos(math.radians(40)), 0.5 * math.sin(math.radians(40))), "R", pos="above left")
    b.segment((0, 0), (YOLK * r * math.cos(math.radians(-60)), YOLK * r * math.sin(math.radians(-60))), color="ink",
              width=0.6)
    b.label((0.5 * YOLK * math.cos(math.radians(-60)), 0.5 * YOLK * math.sin(math.radians(-60))), r"0.70\,R",
            pos="left")
    b.label((0, -r), r"\text{one } D,\ \rho = 1000\ \mathrm{kg/m^3}", pos="below", gap=4)
    b.caption = "the model"
