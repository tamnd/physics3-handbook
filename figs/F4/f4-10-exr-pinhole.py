"""F4, Chapter 10, fig:bsl-exr-pinhole. The pinhole of exr:bsl-pinhole, not to scale.

A laser (a box) at the left sends a narrow beam (accent) to a sheet of foil with a small hole. Past the hole the
light spreads in a cone (thin accent lines) to a wall 2.5 m away, where the first dark ring is 3.9 cm across (a
double arrow on the wall). The spread is drawn far wider than it is. A double arrow below gives the distance.
"""

from phb.figlib import FULL, figure, style, tint

FOIL, WALL, HALF = -0.9, 2.6, 0.55

ALT = ("A box at the left, the laser, sends a thin beam to the right onto a vertical sheet of foil with a tiny "
       "hole in it. Beyond the hole two thin lines open out to a vertical wall at the right, where a double arrow "
       "marks the dark ring as 3.9 centimetres across. A double arrow below the drawing gives the 2.5 metres "
       "from the foil to the wall.")


@figure("f4-10-exr-pinhole", size=(FULL, 1.5), alt=ALT)
def exr_pinhole(c):
    c.view(-2.75, 3.6, -1.05, 0.95)
    c.rounded_rect(-2.6, -0.12, -1.8, 0.12, 0.04, color="ink", width=style.VECTOR, fill=tint("ink", 0.85))
    c.text((-2.2, 0.12), "laser", pos="above", size="small")
    c.path([(-1.8, 0), (FOIL, 0)], color="accent", width=style.CURVE)
    c.path([(FOIL, 0.03), (FOIL, 0.8)], color="ink", width=style.CURVE * 1.6)
    c.path([(FOIL, -0.8), (FOIL, -0.03)], color="ink", width=style.CURVE * 1.6)
    c.text((FOIL, 0.8), "foil", pos="above", size="small")
    for s in (1, -1):
        c.path([(FOIL, 0), (WALL, s * HALF)], color="accent", width=style.CTRL)
    c.path([(WALL, -0.85), (WALL, 0.85)], color="ink", width=style.CURVE * 1.6)
    c.text((WALL, 0.85), "wall", pos="above", size="small")
    c.arrow((WALL + 0.15, -HALF), (WALL + 0.15, HALF), color="muted", width=style.CONSTR, both=True)
    c.label((WALL + 0.15, 0), "3.9\\,\\mathrm{cm}", pos="right", size="small", gap=2)
    c.arrow((FOIL, -0.95), (WALL, -0.95), color="muted", width=style.CONSTR, both=True)
    c.label(((FOIL + WALL) / 2, -0.95), "2.5\\,\\mathrm{m}", pos="above", size="small", gap=2)
