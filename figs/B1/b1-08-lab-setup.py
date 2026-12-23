"""B1, Chapter 8, fig:srf-lab-setup, Section 6 (lab: water between glass plates). The set-up seen from above, in cm,
to scale except for the gaps between the plates. Left: two glass plates 18 cm long (and 13 cm high) stand in a tray
of coloured water; they touch along their left edge, and a coin of diameter 2.3 cm holds them apart at x0 = 10 cm.
A ruler stands upright behind them, and the phone faces them from 30 cm in front. Right: the same plates held
parallel by stacks of playing cards at both edges. The gap is drawn 1.2 cm wide at the coin and between the
parallel plates, where it is 1.5 mm and 0.30 to 1.20 mm."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two drawings seen from above. Left: a shaded tray, labelled tray of coloured water, holds two plates "
       "drawn as lines that meet at the left and open to the right. A small block between them, labelled coin, "
       "sits at a distance marked x0 = 10 cm from the touching edge. A short bar behind the plates is labelled "
       "ruler. Far below, a dark bar labelled phone faces the plates, with a dashed arrow from it towards them, "
       "and a double arrow at the right marks its distance from the plates, 30 cm. Right: a second shaded tray "
       "holds the two plates as parallel lines, with a small block between them at each end, labelled cards.")

L, X0, DIST = 18.0, 10.0, 30.0          # cm: the length of the plates, the coin, the phone
GAP = 1.2                               # the gap at the coin as drawn, in cm
COIN = 2.3                              # the diameter of the coin, in cm
XR = 30.0                               # the left end of the plates in the right drawing


def back(x):
    """The back plate of the wedge: the gap grows in proportion to x."""
    return GAP * x / X0


def tray(c, x0):
    c.region([(x0 - 3, -6), (x0 + L + 3, -6), (x0 + L + 3, 6), (x0 - 3, 6)], color="accent", k=0.85)
    c.polygon([(x0 - 3, -6), (x0 + L + 3, -6), (x0 + L + 3, 6), (x0 - 3, 6)], color="ink", width=0.8)


@figure("b1-08-lab-setup", size=(5.0, 3.5), alt=ALT)
def lab_setup(c):
    tray(c, 0)
    c.segment((0, 0), (L, 0), color="ink", width=1.4)
    c.segment((0, 0), (L, back(L)), color="ink", width=1.4)
    c.polygon([(X0 - COIN / 2, 0), (X0 + COIN / 2, 0), (X0 + COIN / 2, back(X0 + COIN / 2)),
               (X0 - COIN / 2, back(X0 - COIN / 2))], fill="muted", color="ink", width=0.6)
    c.text((X0, back(X0) + 0.6), "coin", pos="above")
    c.polygon([(14.5, 3.6), (17.5, 3.6), (17.5, 4.0), (14.5, 4.0)], fill="white", color="ink", width=0.8)
    c.text((16.0, 4.0), "ruler", pos="above")
    ph.dimension(c, (X0, -2.4), (0, -2.4), None)
    c.label((X0 / 2, -2.4), r"x_0 = 10\,\mathrm{cm}", pos="below")
    c.segment((X0, -0.2), (X0, -2.6), color="muted", width=0.4)
    c.segment((0, -0.2), (0, -2.6), color="muted", width=0.4)
    c.polygon([(L / 2 - 3.5, -DIST - 0.8), (L / 2 + 3.5, -DIST - 0.8), (L / 2 + 3.5, -DIST), (L / 2 - 3.5, -DIST)],
              fill="ink", color="ink", width=0.8)
    c.text((L / 2, -DIST - 0.8), "phone", pos="below")
    c.arrow((L / 2, -DIST + 0.6), (L / 2, -9.5), color="muted", width=0.6, dash="dashed")
    c.text((-3, -6), "tray of coloured water", pos="below right")
    ph.dimension(c, (L + 5, -DIST), (L + 5, 0), None)
    c.segment((L / 2 + 3.8, -DIST), (L + 5.6, -DIST), color="muted", width=0.4)
    c.segment((L + 0.3, 0), (L + 5.6, 0), color="muted", width=0.4)
    c.text((L + 5, -DIST / 2), "30 cm", pos="right")

    tray(c, XR)
    for y in (0, GAP):
        c.segment((XR, y), (XR + L, y), color="ink", width=1.4)
    for x in (XR, XR + L - 1.2):
        c.polygon([(x, 0), (x + 1.2, 0), (x + 1.2, GAP), (x, GAP)], fill="muted", color="ink", width=0.6)
    c.text((XR + 0.6, GAP + 0.5), "cards", pos="above right")
    c.text((XR + L - 0.6, GAP + 0.5), "cards", pos="above left")
    c.view(-4, XR + L + 4, -DIST - 3.2, 7)
