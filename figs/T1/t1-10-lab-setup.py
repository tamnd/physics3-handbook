"""T1, Chapter 10, fig:fre-lab-setup. The kit of lab:fre-aa-cell. A sketch, not to scale."""

from _t1_10 import PALE, rect

from phb.figlib import figure, style, tint

ALT = ("A cell lies in a holder. Two wires lead from it to the ends of a resistor that lies on a plate. From the "
       "same two ends two thin wires run on to an Arduino, one to the pin A0 and one to the pin GND. A cable joins "
       "the Arduino to a computer.")


@figure("t1-10-lab-setup", size=(4.8, 2.0), alt=ALT)
def setup(c):
    c.rounded_rect(0, 0.0, 1.5, 0.5, 0.04, fill="white", color="ink", width=style.CTRL)
    rect(c, 0.12, 0.09, 1.3, 0.41, PALE, width=style.VECTOR)
    rect(c, 1.3, 0.19, 1.36, 0.31, tint("muted", 0.4), width=style.CTRL)
    c.text((0.71, 0.25), "AA cell", pos="center", size="small")
    c.label((0.0, 0.25), "-", pos="left", gap=3)
    c.label((1.5, 0.25), "+", pos="right", gap=3)
    y = 1.25
    c.path([(0.12, 0.25), (0.06, 0.25), (0.06, y), (0.45, y)], color="ink", width=style.VECTOR)
    c.path([(1.36, 0.25), (1.44, 0.25), (1.44, y), (1.05, y)], color="ink", width=style.VECTOR)
    c.rounded_rect(0.3, y - 0.2, 1.2, y - 0.13, 0.03, fill="white", color="ink", width=style.CTRL)
    c.rounded_rect(0.45, y - 0.1, 1.05, y + 0.1, 0.04, fill=tint("accent", 0.6), color="ink", width=style.VECTOR)
    c.label((0.75, y), "R", pos="center")
    for x in (0.38, 1.12):
        c.point((x, y), r=1.4, color="ink")
    x0, x1 = 2.35, 3.2
    c.path([(1.12, y), (1.12, 1.5), (x0, 1.5)], color="accent", width=style.CTRL)
    c.path([(0.38, y), (0.38, 1.72), (2.0, 1.72), (2.0, 1.1), (x0, 1.1)], color="ink", width=style.CTRL)
    c.rounded_rect(x0, 0.75, x1, 1.7, 0.05, fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    c.label((x0, 1.5), r"\mathrm{A0}", pos="right", gap=2, size="footnotesize")
    c.label((x0, 1.1), r"\mathrm{GND}", pos="right", gap=2, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.75), "Arduino", pos="below", gap=3, size="small")
    c.path([(x1, 1.2), (3.65, 1.2)], color="ink", width=style.VECTOR)
    c.rounded_rect(3.65, 0.95, 4.5, 1.55, 0.04, fill="white", color="ink", width=style.VECTOR)
    c.polygon([(3.55, 0.85), (4.6, 0.85), (4.5, 0.95), (3.65, 0.95)], fill=tint("muted", 0.6), color="ink",
              width=style.CTRL)
    c.path([(3.75, 1.45), (4.0, 1.38), (4.25, 1.27), (4.4, 1.08)], color="accent", width=style.VECTOR)
    c.text((4.07, 0.83), "computer", pos="below", gap=3, size="small")
