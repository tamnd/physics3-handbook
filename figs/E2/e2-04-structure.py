"""E2, Chapter 4, fig:trn-structure. Inside an npn transistor, and its symbol.

(a) The three layers in a row, drawn far from scale: a heavily doped emitter of n type, a thin base of p type and a
collector of n type. The base and the emitter are biased forward, the collector and the base in reverse. Electrons
from the emitter cross the thin base into the collector; a few of them meet holes in the base, and the base current
makes up for those. (b) The symbol with its three currents, I_C + I_B = I_E, and the 2N3904 in its TO-92 case seen
from the flat face, with the legs E, B and C from left to right [onsemi2021bjt].
"""

from _e2_04 import npn

from phb.figlib import FILL, FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two panels. The first shows a block cut into three layers side by side: a wide emitter of n type on the "
       "left, shaded dark, a thin base of p type in the middle, and a wide collector of n type on the right. Each "
       "layer has a lead at the bottom, E, B and C. Three long arrows of electrons run from the emitter across the "
       "base into the collector; one short arrow bends down from the base into its lead. Labels say forward across "
       "the left junction and reverse across the right one. The second panel shows the symbol of an npn transistor: "
       "a bar for the base, a lead to the collector at the top, and a lead with an outward arrow to the emitter at "
       "the bottom. Arrows mark I B into the base, I C into the collector and I E out of the emitter. Beside it, a "
       "small black case with a flat face and three legs, marked E, B and C from left to right.")


def layer(c, x0, x1, y0, y1, k):
    box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    c.path(box, color=None, closed=True, fill=tint("accent", k), layer=FILL)
    c.path(box, color="ink", width=0.7, closed=True)


@figure("e2-04-structure", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def structure(a, b):
    layer(a, 0.0, 0.95, 0.4, 1.2, 0.55)
    layer(a, 0.95, 1.2, 0.4, 1.2, 0.92)
    layer(a, 1.2, 2.4, 0.4, 1.2, 0.75)
    for x, w, name in ((0.35, "emitter", "n"), (1.075, "base", "p"), (1.9, "collector", "n")):
        a.text((x, 1.28), w, pos="above", size="footnotesize")
        a.text((x, 1.12), name, pos="below", size="footnotesize", color="muted")
    for y in (0.62, 0.8, 0.98):
        a.path([(0.35, y), (1.75, y)], color="accent", width=1.0, arrow="->")
    a.text((1.75, 0.8), "electrons", pos="right", size="scriptsize", color="accent", halo=True)
    a.path([(0.98, 0.62), (1.05, 0.5), (1.075, 0.32)], color="accent", width=0.8, arrow="->")
    for x, name in ((0.2, "E"), (1.075, "B"), (2.2, "C")):
        a.path([(x, 0.4), (x, 0.1)], color="ink", width=0.9)
        a.text((x, 0.1), name, pos="below", size="footnotesize")
    a.text((0.55, 0.25), "forward", pos="center", size="scriptsize", color="muted")
    a.text((1.62, 0.25), "reverse", pos="center", size="scriptsize", color="muted")
    a.caption = "three layers"

    t = npn(b, (0.75, 0.8), s=0.8, names=False)
    ph.wire(b, [(0.15, 0.8), t["B"]])
    ph.wire(b, [t["C"], (t["C"][0], 1.45)])
    ph.wire(b, [t["E"], (t["E"][0], 0.15)])
    ph.current(b, (0.15, 0.8), t["B"], label=r"I_\mathrm{B}", side=1, length=0.18)
    ph.current(b, (t["C"][0], 1.45), t["C"], label=r"I_\mathrm{C}", side=1, length=0.18)
    ph.current(b, t["E"], (t["E"][0], 0.15), label=r"I_\mathrm{E}", side=1, length=0.18)
    b.text((0.12, 0.8), "B", pos="left", size="footnotesize")
    b.text((t["C"][0], 1.45), "C", pos="above", size="footnotesize")
    b.text((t["E"][0], 0.15), "E", pos="below", size="footnotesize")
    face = [(1.9, 0.75), (2.5, 0.75), (2.5, 1.25), (2.4, 1.38), (2.0, 1.38), (1.9, 1.25)]
    b.path(face, color=None, closed=True, fill=tint("ink", 0.7), layer=FILL)
    b.path(face, color="ink", width=0.7, closed=True)
    b.text((2.2, 1.06), "2N3904", pos="center", size="scriptsize")
    for x, name in ((2.0, "E"), (2.2, "B"), (2.4, "C")):
        b.path([(x, 0.75), (x, 0.3)], color="ink", width=1.0)
        b.text((x, 0.3), name, pos="below", size="footnotesize")
    b.caption = "the symbol and the legs"
