"""E2, Chapter 4, fig:trn-mosfet-structure. Inside an n-channel MOSFET, and its symbol.

(a) A cut through the part, far from scale: a body of p type with two islands of n type, the source and the drain,
and between them a gate of metal on a thin layer of oxide. A positive gate voltage above the threshold draws
electrons to the surface under the oxide, and they form a thin channel of n type from source to drain. (b) The
symbol, with the body joined to the source and the body diode that this makes, and the 2N7000 in its TO-92 case seen
from the flat face, with the legs S, G and D from left to right [onsemi2025mosfet].
"""

from _e2_04 import nmos

from phb.figlib import FILL, FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two panels. The first is a cut through a MOSFET: a wide block of p type at the bottom, with two shaded "
       "islands of n type set into its top surface, the source on the left and the drain on the right. Between "
       "them, on the surface, lies a thin grey layer of oxide, and on it a dark plate, the gate. A thin strip just "
       "under the oxide, from source to drain, is marked channel, with an arrow of electrons along it. Leads S, G "
       "and D rise from the source, the gate and the drain. The second panel shows the symbol of an n-channel "
       "MOSFET, with the gate on the left, the drain at the top, the source at the bottom, and a small diode drawn "
       "from the source up to the drain. Beside it, a small case with a flat face, marked 2N7000, and three legs, "
       "marked S, G and D from left to right.")


def box(c, x0, x1, y0, y1, fill, edge=0.7):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    c.path(pts, color=None, closed=True, fill=fill, layer=FILL)
    c.path(pts, color="ink", width=edge, closed=True)


@figure("e2-04-mosfet-structure", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def mosfet_structure(a, b):
    box(a, 0.0, 2.4, 0.1, 0.9, tint("accent", 0.92))
    box(a, 0.15, 0.7, 0.6, 0.9, tint("accent", 0.6))
    box(a, 1.7, 2.25, 0.6, 0.9, tint("accent", 0.6))
    box(a, 0.62, 1.78, 0.9, 0.97, tint("muted", 0.7), edge=0.5)
    box(a, 0.68, 1.72, 0.97, 1.13, tint("ink", 0.35))
    a.path([(0.7, 0.86), (1.7, 0.86)], color="accent", width=2.2)
    a.path([(0.85, 0.76), (1.55, 0.76)], color="accent", width=0.9, arrow="->")
    a.text((1.2, 0.72), "channel", pos="below", size="scriptsize", color="accent", halo=True)
    a.text((0.42, 0.75), "n", pos="center", size="footnotesize")
    a.text((1.97, 0.75), "n", pos="center", size="footnotesize")
    a.text((1.2, 0.3), "body, p", pos="center", size="footnotesize")
    a.text((1.48, 1.3), "oxide", pos="right", size="scriptsize", color="muted")
    a.path([(1.76, 1.24), (1.75, 0.99)], color="muted", width=0.5, arrow="->")
    for x, y, name in ((0.42, 0.9, "S"), (1.2, 1.13, "G"), (1.97, 0.9, "D")):
        a.path([(x, y), (x, 1.45)], color="ink", width=0.9)
        a.text((x, 1.45), name, pos="above", size="footnotesize")
    a.text((0.42, 0.47), "source", pos="center", size="scriptsize", color="muted")
    a.text((1.97, 0.47), "drain", pos="center", size="scriptsize", color="muted")
    a.caption = "a cut through the part"

    t = nmos(b, (0.75, 0.8), s=0.8, names=False)
    ph.wire(b, [(0.15, t["G"][1]), t["G"]])
    ph.wire(b, [t["D"], (t["D"][0], 1.45)])
    ph.wire(b, [t["S"], (t["S"][0], 0.15)])
    b.text((0.12, t["G"][1]), "G", pos="left", size="footnotesize")
    b.text((t["D"][0], 1.45), "D", pos="above", size="footnotesize")
    b.text((t["S"][0], 0.15), "S", pos="below", size="footnotesize")
    face = [(1.9, 0.75), (2.5, 0.75), (2.5, 1.25), (2.4, 1.38), (2.0, 1.38), (1.9, 1.25)]
    b.path(face, color=None, closed=True, fill=tint("ink", 0.7), layer=FILL)
    b.path(face, color="ink", width=0.7, closed=True)
    b.text((2.2, 1.06), "2N7000", pos="center", size="scriptsize")
    for x, name in ((2.0, "S"), (2.2, "G"), (2.4, "D")):
        b.path([(x, 0.75), (x, 0.3)], color="ink", width=1.0)
        b.text((x, 0.3), name, pos="below", size="footnotesize")
    b.caption = "the symbol and the legs"
