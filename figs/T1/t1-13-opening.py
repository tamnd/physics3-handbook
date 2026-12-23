"""T1, Chapter 13, fig:rgs-opening. The tube of Andrews and his isotherms of carbon dioxide.

(a) A drawing after the plate of the paper, not to scale: a screw presses on water, the water on mercury, and the
mercury drives the gas into a fine sealed tube in a bath of water at a fixed temperature. (b) The points of the tables
of [@andrews1869] at 13.1, 21.5, 31.1, 35.5 and 48.1 °C. The pressure is the ratio of the volumes of the air
manometer, in atmospheres. The molar volume is l/17000 of 22.263 L, the volume of a mole at 0 °C and 1 atm.
Asserted: the plateau of 13.1 °C starts at 48.89 atm.
"""

from _t1_13 import FLUID, GLASS, STEEL, rect, rows

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A = rows("andrews-1869", "isotherms")
SHOW = [(13.1, "series1", (300, 62)), (21.5, "series3", None), (31.1, "series5", None), (35.5, "series2", None),
        (48.1, "series4", None)]
MOLE = 22263.0 / 17000
assert any(r["air_ratio"] == 48.89 and r["t_nominal_C"] == 13.1 for r in A)

ALT = ("(a) The apparatus. A steel screw at the bottom enters a tube full of water, under a column of mercury. The "
       "mercury reaches up into a long, fine glass tube that is sealed at the top, with a little gas above the "
       "mercury and a drop of clear liquid between them. Around the glass tube is a wide jacket of water. (b) The "
       "pressure in atmospheres against the volume of one mole in cubic centimetres, at five temperatures. At 13.1 "
       "degrees Celsius the points rise to 49 atmospheres at 290, stay level as far as 60, and then rise steeply. At "
       "21.5 degrees they stay level near 60 atmospheres. At 31.1 degrees they bend near 74 atmospheres without a "
       "level part, and at 35.5 and 48.1 degrees they rise more and more evenly.")


@figure("t1-13-opening", size=(FULL, 3.0), panels=2, ratios=(0.55, 1.45), alt=ALT)
def opening(a, b):
    rect(a, -0.42, 0.95, 0.42, 2.45, tint("series1", 0.88), color="muted")
    rect(a, -0.2, 0.0, 0.2, 0.75, tint("series1", 0.75), width=style.VECTOR)
    rect(a, -0.2, 0.42, 0.2, 0.75, STEEL, color=None)
    a.path([(-0.2, 0.0), (-0.2, 0.75), (-0.06, 0.88), (-0.06, 2.25), (0.06, 2.25), (0.06, 0.88), (0.2, 0.75),
            (0.2, 0.0)], color="ink", width=style.VECTOR, fill=GLASS)
    a.polygon([(-0.19, 0.42), (0.19, 0.42), (0.19, 0.74), (0.045, 0.87), (0.045, 1.55), (-0.045, 1.55),
               (-0.045, 0.87), (-0.19, 0.74)], fill=tint("muted", 0.35), color=None)
    rect(a, -0.19, 0.0, 0.19, 0.42, tint("series1", 0.6), color=None)
    rect(a, -0.045, 1.55, 0.045, 1.72, FLUID, color=None)
    rect(a, -0.05, -0.42, 0.05, 0.22, STEEL)
    rect(a, -0.22, -0.52, 0.22, -0.42, STEEL)
    for k in range(5):
        a.path([(-0.05, -0.36 + 0.08 * k), (0.05, -0.32 + 0.08 * k)], color="ink", width=style.CONSTR)
    for y, name in ((2.05, "gas"), (1.63, "liquid"), (1.2, "mercury"), (0.2, "water"), (-0.3, "screw")):
        x = 0.05 if y > 0.9 or y < 0 else 0.15
        a.path([(x, y), (0.55, y)], color="muted", width=style.CONSTR)
        a.text((0.55, y), name, pos="right", gap=2)
    a.text((-0.42, 1.7), "bath", pos="left", gap=3)
    a.caption = "the tube"
    f = ph.Frame(b, (0, 500), (40, 120), box=(0, 0, 2.75, 2.45))
    f.axes(r"V_\mathrm{m}", "p", r"\mathrm{cm^3/mol}", r"\mathrm{atm}", xticks=[0, 100, 200, 300, 400, 500],
           yticks=[40, 60, 80, 100, 120], over=0.1)
    for t, col, _ in SHOW:
        d = sorted((r["l"] * MOLE, r["air_ratio"]) for r in A if r["t_nominal_C"] == t)
        d = [q for q in d if q[0] < 500 and q[1] <= 120]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, width=style.VECTOR)
        for q in d:
            f.point(*q, color=col, r=1.5)
    for x, y, col, s in ((400, 47, "series1", "13.1"), (215, 58.5, "series3", "21.5"), (165, 76.5, "series5", "31.1"),
                         (150, 88, "series2", "35.5"), (170, 100, "series4", r"48.1\ ^\circ\mathrm{C}")):
        b.label(f(x, y), s, pos="right", gap=2, color=col, size="footnotesize")
    b.caption = "his readings"
