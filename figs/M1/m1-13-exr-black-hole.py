"""M1, Chapter 13, problem figure fig:exr-black-hole. An astronaut 2.0 m tall falls feet first toward a black hole of
10 solar masses; the feet are at r = 1000 km from its centre. Not to scale."""

from phb.figlib import WIDE, figure, style

ALT = ("A black dot, the black hole, on the left. Far to the right, an astronaut lies along the line to the black "
       "hole, feet toward it. A brace marks the distance r from the centre of the black hole to the feet and another "
       "the height of 2 metres from the feet to the head. Not to scale.")


@figure("m1-13-exr-black-hole", size=(WIDE, 1.3), alt=ALT)
def hole(c):
    c.circle((0, 0), 0.22, color="ink", width=style.VECTOR, fill="ink")
    x0 = 5.0
    c.circle((x0 + 1.55, 0.0), 0.16, color="ink", width=style.VECTOR, fill="white")
    c.segment((x0 + 0.5, 0.0), (x0 + 1.39, 0.0), color="ink", width=style.CURVE)
    c.segment((x0 + 0.5, 0.0), (x0, 0.15), color="ink", width=style.CURVE)
    c.segment((x0 + 0.5, 0.0), (x0, -0.15), color="ink", width=style.CURVE)
    c.segment((x0 + 1.2, 0.0), (x0 + 0.85, 0.3), color="ink", width=style.CURVE)
    c.segment((x0 + 1.2, 0.0), (x0 + 0.85, -0.3), color="ink", width=style.CURVE)
    c.brace((x0, -0.45), (0.0, -0.45), "r = 1000\\ \\mathrm{km}")
    c.brace((x0 + 1.71, 0.45), (x0, 0.45), "2.0\\ \\mathrm{m}")
    c.text((0.0, 0.5), "black hole", pos="center")
    c.text((3.0, 0.35), "not to scale", color="mutedtext")
    c.helper((0.25, 0.0), (x0 - 0.1, 0.0))
