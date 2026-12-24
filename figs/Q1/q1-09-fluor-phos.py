"""Q1, Chapter 9, fig:frh-fluor-phos. Two pictures of the levels of a glowing solid, not to scale. (a) Fluorescence:
a violet photon lifts an electron to an excited level, the electron gives a little energy to the solid as heat and
falls back at once, sending out a green photon of less energy. (b) Phosphorescence, the long glow of a sticker: the
excited electron is caught in a trap a little below the excited level, the heat of the room lifts it back after a
while, and only then does it fall and send out the green photon. The depth of about 0.65 eV is the value that
Van den Eeckhout, Smet and Poelman (2010) give as best for a glow at room temperature.
"""

from _q1_01 import wl_rgb

from phb.figlib import FULL, figure, style

ALT = ("Two level diagrams side by side. Panel a: a lower line labelled ground and an upper line labelled excited. A "
       "violet arrow goes up from ground to excited, labelled violet in. A short dashed arrow goes down a little "
       "below the excited line, labelled heat. A green arrow goes down from there to ground, labelled green out, at "
       "once. Panel b: the same two lines and, a little below the excited line, a short line labelled trap. The "
       "violet arrow goes up, a dashed arrow takes the electron down into the trap, a dashed arrow labelled heat "
       "lifts it back up, and then a green arrow goes down to ground, labelled green out, later. A small "
       "double arrow between the trap and the excited line is labelled 0.65 eV.")

VIOLET, GREEN = wl_rgb(405), "#1E9E1E"


@figure("q1-09-fluor-phos", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def fluor_phos(a, b):
    for c in (a, b):
        c.segment((0.3, 0.3), (3.7, 0.3), color="ink", width=style.CURVE)
        c.segment((0.3, 3.0), (3.7, 3.0), color="ink", width=style.CURVE)
        c.text((3.7, 0.3), "ground", pos="right", size="footnotesize", gap=3)
        c.text((3.7, 3.0), "excited", pos="right", size="footnotesize", gap=3)
        c.arrow((0.9, 0.3), (0.9, 3.0), color=VIOLET, width=style.VECTOR)
        c.text((0.9, 1.65), "violet in", pos="left", size="footnotesize", gap=3)
    a.arrow((1.3, 3.0), (2.0, 2.6), color="ink", width=style.CTRL, dash="dashed")
    a.text((1.65, 2.8), "heat", pos="below left", size="footnotesize", gap=2)
    a.segment((1.9, 2.6), (2.9, 2.6), color="muted", width=style.CTRL)
    a.arrow((2.5, 2.6), (2.5, 0.3), color=GREEN, width=style.VECTOR)
    a.text((2.5, 1.45), "green out", pos="right", size="footnotesize", gap=3)
    a.text((2.5, 1.1), "at once", pos="right", size="footnotesize", gap=3)
    a.caption = "fluorescence"
    b.arrow((1.1, 3.0), (1.55, 2.35), color="ink", width=style.CTRL, dash="dashed")
    b.segment((1.4, 2.35), (2.6, 2.35), color="ink", width=style.VECTOR)
    b.text((2.0, 2.35), "trap", pos="below", size="footnotesize", gap=3)
    b.path([(2.0, 2.35), (2.0, 3.0)], color="ink", width=style.CONSTR, arrow="<->")
    b.label((2.0, 3.0), r"0.65\ \mathrm{eV}", pos="above", size="footnotesize", gap=3.5)
    b.arrow((2.45, 2.35), (2.85, 3.0), color="series2", width=style.CTRL, dash="dashed")
    b.text((2.65, 2.67), "heat", pos="right", size="footnotesize", color="series2", gap=3)
    b.arrow((3.45, 3.0), (3.45, 0.3), color=GREEN, width=style.VECTOR)
    b.text((3.45, 1.45), "green out", pos="left", size="footnotesize", gap=3)
    b.text((3.45, 1.1), "later", pos="left", size="footnotesize", gap=3)
    b.caption = "phosphorescence"
