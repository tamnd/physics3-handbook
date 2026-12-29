"""E2, Chapter 8, fig:dig-levels. The logic levels of the 74HC family at V_CC = 4.5 V and 25 degC [ti2021sn74hc04]:
an output with a load of 20 uA stays above V_OH = 4.4 V for a 1 and below V_OL = 0.1 V for a 0; an input reads
anything above V_IH = 3.15 V as 1 and anything below V_IL = 1.35 V as 0. The margins are 1.25 V each.
"""

from _e2_08 import PART, V_CC45, V_IH45, V_IL45, V_OH45, V_OL45

from phb.figlib import FILL, FULL, figure, tint

assert abs(V_OH45 - V_IH45 - 1.25) < 1e-9 and abs(V_IL45 - V_OL45 - 1.25) < 1e-9

ALT = ("A drawing of two columns against a scale of voltage from 0 to 4.5 volts. The left column, the output of one "
       "gate, has two thin dark bands: one from 4.4 to 4.5 volts marked 1 and V O H, and one from 0 to 0.1 volt "
       "marked 0 and V O L. The right column, the input of the next gate, has a light band from 3.15 to 4.5 volts "
       "that reads as 1, a light band from 0 to 1.35 volts that reads as 0, and a grey band between them marked no "
       "promise. Between the columns two arrows of 1.25 volts each, the noise margins, run from 4.4 down to 3.15 and "
       "from 0.1 up to 1.35 volts.")

K = 0.42                                     # inches of drawing for each volt


def band(c, x0, x1, v0, v1, fill):
    c.path([(x0, K * v0), (x1, K * v0), (x1, K * v1), (x0, K * v1)], color=None, closed=True, fill=fill, layer=FILL)
    c.path([(x0, K * v0), (x1, K * v0), (x1, K * v1), (x0, K * v1)], color="ink", width=0.5, closed=True)


@figure("e2-08-levels", size=(FULL, 2.2), alt=ALT)
def levels(c):
    # the scale
    c.path([(0.0, 0.0), (0.0, K * V_CC45 + 0.15)], color="ink", width=0.5, arrow="->")
    for v in (0.0, 1.0, 2.0, 3.0, 4.0, 4.5):
        c.tick((0.0, K * v), direction=(1, 0), length=2.5)
        c.label((0.0, K * v), f"{v:g}", pos="left", size="footnotesize")
    c.label((0.0, K * V_CC45 + 0.15), r"V\ (\mathrm{V})", pos="above", size="footnotesize")
    xo0, xo1, xi0, xi1 = 0.55, 1.2, 3.0, 3.8
    dark, light = tint("accent", 0.35), tint("accent", 0.85)
    # the output
    c.path([(xo0, 0), (xo1, 0), (xo1, K * V_CC45), (xo0, K * V_CC45)], color="muted", width=0.5, closed=True)
    band(c, xo0, xo1, V_OH45, V_CC45, dark)
    band(c, xo0, xo1, 0.0, V_OL45, dark)
    c.text(((xo0 + xo1) / 2, K * V_CC45 + 0.02), "output", pos="above", size="footnotesize")
    c.label((xo0, K * V_OH45), r"V_\mathrm{OH}", pos="left", size="footnotesize")
    c.label((xo0, K * V_OL45 + 0.02), r"V_\mathrm{OL}", pos="left", size="footnotesize")
    c.label(((xo0 + xo1) / 2, K * V_OH45), "1", pos="below", size="footnotesize", color="accent")
    c.label(((xo0 + xo1) / 2, K * V_OL45), "0", pos="above", size="footnotesize", color="accent")
    # the input
    band(c, xi0, xi1, V_IH45, V_CC45, light)
    band(c, xi0, xi1, 0.0, V_IL45, light)
    band(c, xi0, xi1, V_IL45, V_IH45, tint("muted", 0.75))
    c.text(((xi0 + xi1) / 2, K * V_CC45 + 0.02), "input", pos="above", size="footnotesize")
    c.text(((xi0 + xi1) / 2, K * (V_IH45 + V_CC45) / 2), "reads 1", pos="center", size="footnotesize")
    c.text(((xi0 + xi1) / 2, K * V_IL45 / 2), "reads 0", pos="center", size="footnotesize")
    c.text(((xi0 + xi1) / 2, K * (V_IL45 + V_IH45) / 2), "no promise", pos="center", size="footnotesize")
    c.label((xi1, K * V_IH45), r"V_\mathrm{IH} = 3.15\ \mathrm{V}", pos="right", size="footnotesize")
    c.label((xi1, K * V_IL45), r"V_\mathrm{IL} = 1.35\ \mathrm{V}", pos="right", size="footnotesize")
    # the margins
    for v0, v1, name in ((V_OH45, V_IH45, r"\mathit{NM}_\mathrm{H}"), (V_OL45, V_IL45, r"\mathit{NM}_\mathrm{L}")):
        c.segment((xo1, K * v0), (xi0, K * v0), color="muted", dash="dotted", width=0.5)
        c.segment((2.0, K * v1), (xi0, K * v1), color="muted", dash="dotted", width=0.5)
        c.arrow((2.35, K * v0), (2.35, K * v1), color="accent")
        c.label((2.35, K * (v0 + v1) / 2), name + r" = 1.25\ \mathrm{V}", pos="left", size="footnotesize",
                color="accent")
