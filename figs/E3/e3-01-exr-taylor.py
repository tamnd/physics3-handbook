"""E3, Chapter 1, fig:lit-exr-taylor (exr:lit-taylor). Taylor's experiment of 1909, drawn after his description
[taylor1909]: a gas flame, a narrow slit, screens of smoked glass, a needle and a photographic plate in a long box,
about 1 m from the slit to the plate. Not to scale.
"""

from phb.figlib import FULL, figure, style

ALT = ("A long dark box drawn from the side, about 1 metre long. At its left end a lamp shines through a narrow slit. "
       "Just inside the box are three screens of smoked glass, drawn grey. Light spreads from the slit along the box "
       "to a needle near the middle and on to a photographic plate at the right end, where the shadow of the needle "
       "shows fringes.")


@figure("e3-01-exr-taylor", size=(FULL - 0.1, 1.6), alt=ALT)
def taylor(c):
    c.view(-1.4, 10.6, -1.6, 1.5)
    c.polygon([(0.0, -1.0), (10.0, -1.0), (10.0, 1.0), (0.0, 1.0)], fill="white", color="ink", width=style.VECTOR)
    c.circle((-0.8, 0.0), 0.3, color="ink", fill="white")
    c.region([(-0.5, 0.15), (0.0, 0.05), (0.0, -0.05), (-0.5, -0.15)], color="accent", k=0.6)
    c.segment((0.0, 0.08), (0.0, 1.0), color="ink", width=2.0)
    c.segment((0.0, -0.08), (0.0, -1.0), color="ink", width=2.0)
    for x in (0.6, 0.9, 1.2):
        c.polygon([(x, -0.6), (x + 0.12, -0.6), (x + 0.12, 0.6), (x, 0.6)], fill="muted", color="ink",
                  width=style.CTRL)
    c.region([(0.0, 0.0), (9.9, 0.75), (9.9, -0.75)], color="accent", k=0.8)
    c.segment((5.5, 0.0), (5.5, 0.35), color="ink", width=1.6)
    c.segment((9.9, -0.9), (9.9, 0.9), color="ink", width=2.4)
    c.text((-0.8, -0.3), "lamp", pos="below")
    c.text((0.0, 1.0), "slit", pos="above")
    c.text((1.1, -0.62), "smoked glass", pos="below")
    c.text((5.5, 0.35), "needle", pos="above")
    c.text((9.9, 1.08), "plate", pos="above")
    c.segment((0.0, -1.3), (10.0, -1.3), color="muted", width=style.CONSTR)
    c.label((5.0, -1.3), r"\approx 1\ \mathrm{m}", pos="below")
