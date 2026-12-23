"""T1, Chapter 10, fig:fre-exr-button. A zinc-air button cell, cut through. A sketch, not to scale."""

from _t1_10 import SOFT, rect

from phb.figlib import figure, style, tint

ALT = ("A flat round cell cut through. A steel cap at the top holds zinc in a gel and is marked with a minus sign. "
       "Below the zinc lies a thin wet sheet, and below that a thin black air electrode. A steel can closes the "
       "bottom, marked with a plus sign. Three small holes in it let air in, shown by three arrows.")


@figure("t1-10-exr-button", size=(3.9, 1.8), alt=ALT)
def button(c):
    w = 2.0
    steel = tint("muted", 0.45)
    rect(c, 0, 0, w, 0.95, steel, width=style.VECTOR)
    rect(c, 0.14, 0.42, w - 0.14, 1.12, steel, width=style.VECTOR)
    rect(c, 0.22, 0.34, w - 0.22, 1.04, SOFT, color=None)
    rect(c, 0.08, 0.24, w - 0.08, 0.34, "white", width=style.CONSTR)
    rect(c, 0.08, 0.12, w - 0.08, 0.24, tint("ink", 0.3), color=None)
    for x in (0.5, 1.0, 1.5):
        rect(c, x - 0.05, -0.01, x + 0.05, 0.12, "white", color=None)
        c.arrow((x, -0.33), (x, 0.09), color="accent", width=style.VECTOR)
    c.text((1.0, -0.33), "air", pos="below", gap=2, size="footnotesize")
    c.text((1.0, 0.69), "zinc in a gel", pos="center", size="small")
    for x, y, words in ((w - 0.18, 1.08, "steel cap"), (w - 0.3, 0.29, "wet sheet"), (w - 0.3, 0.18, "air electrode")):
        end = {"steel cap": 1.08, "wet sheet": 0.45, "air electrode": 0.1}[words]
        c.path([(x, y), (w + 0.2, end)], color="ink", width=style.CONSTR)
        c.point((x, y), r=0.9, color="ink")
        c.text((w + 0.2, end), words, pos="right", gap=2, size="footnotesize")
    c.label((1.0, 1.13), "-", pos="above", gap=2)
    c.label((0.0, 0.1), "+", pos="left", gap=3)
