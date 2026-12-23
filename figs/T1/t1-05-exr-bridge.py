"""T1, Chapter 5, fig:htr-exr-bridge. A panel of glass wool with five steel bolts, cut open, not to scale.

The thickness of 10 cm is marked. The five bolts run from face to face; the heat flows from the warm face at 20
degrees C to the cold face at 0 degrees C.
"""

from _t1_05 import rect

from phb.figlib import WIDE, figure, style, tint

ALT = ("A cut through a panel of glass wool, 10 centimetres thick, between two thin faces. Five steel bolts cross it "
       "from the warm face at 20 degrees Celsius on the left to the cold face at 0 degrees on the right. An arrow "
       "shows the flow of heat.")


@figure("t1-05-exr-bridge", size=(WIDE, 2.3), alt=ALT)
def bridge(c):
    h, w = 1.75, 0.8
    rect(c, 0, 0, w, h, fill=tint("muted", 0.88), color=None)
    # the fibres of the wool: short strokes in a fixed pattern
    for i in range(9):
        for j in range(20):
            x = 0.06 + 0.08 * i + 0.03 * ((j * 7 + i * 3) % 3) / 3
            y = 0.05 + 0.087 * j
            if any(abs(y - (0.175 + 0.35 * k)) < 0.07 for k in range(5)):
                continue
            dx, dy = (0.05, 0.03) if (i + j) % 2 else (0.05, -0.03)
            c.path([(x, y), (x + dx, y + dy)], color="muted", width=style.CONSTR)
    for x0 in (-0.07, w):
        rect(c, x0, 0, x0 + 0.07, h, fill=tint("muted", 0.6), color="ink", width=style.CTRL)
    for k in range(5):
        y = 0.175 + 0.35 * k
        rect(c, -0.07, y - 0.03, w + 0.07, y + 0.03, fill=tint("ink", 0.35), color="ink", width=style.CTRL)
        for x0 in (-0.14, w + 0.07):
            rect(c, x0, y - 0.07, x0 + 0.07, y + 0.07, fill=tint("ink", 0.35), color="ink", width=style.CTRL)
    c.label((-0.35, 1.45), r"20\ {}^\circ\mathrm{C}", pos="left", gap=2)
    c.label((w + 0.35, 1.45), r"0\ {}^\circ\mathrm{C}", pos="right", gap=2)
    c.arrow((-1.0, 0.7), (-0.3, 0.7), color="accent", width=1.6)
    c.arrow((w + 0.3, 0.7), (w + 1.0, 0.7), color="accent", width=1.6)
    c.brace((w, -0.06), (0, -0.06), r"10\ \mathrm{cm}")
    c.path([(w + 0.15, 0.175), (w + 0.45, 0.175)], color="ink", width=style.CTRL)
    c.text((w + 0.45, 0.175), "steel bolt", pos="right", gap=2)
    c.path([(w / 2, h - 0.08), (w / 2, h + 0.12)], color="ink", width=style.CTRL)
    c.text((w / 2, h + 0.12), "glass wool", pos="above", gap=2)
