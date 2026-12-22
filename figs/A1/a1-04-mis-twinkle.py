"""A1, Chapter 4, fig:tel-mis-twinkle. Why stars twinkle and planets twinkle less (mis:tel-twinkle). The air holds
cells of slightly different temperature, from centimetres to a metre or so across, that the wind blows along
(fraknoi2022, Section 6.2). Each cell bends a beam of light a little. (a) A star is so far away that its light
reaches the eye as one thin beam; as the cells move, the beam is bent onto the eye (solid) and then off it (dashed),
and the star seems to flicker. (b) A planet shows a small disc: beams from different points of the disc cross
different cells, and while some miss the eye others reach it, so the total changes much less. Not to scale.
"""

from _a1_04 import not_to_scale
from phb.figlib import WIDE, figure, style, tint

TOP, CELL_LO, CELL_HI, EYE = 3.0, 1.0, 2.0, (0.0, 0.0)
CELLS = [(-1.1, 1.25, 0.26), (-0.55, 1.7, 0.24), (0.0, 1.3, 0.28), (0.55, 1.72, 0.25), (1.1, 1.28, 0.24),
         (-0.85, 1.95, 0.18), (0.3, 1.95, 0.18), (0.85, 1.0, 0.2), (-0.3, 0.95, 0.18)]

ALT = ("Two panels, not to scale. Each has a layer of round cells of air in the middle and an eye at the bottom. "
       "(a) A star, drawn as a point at the top, sends one thin beam down through the cells. The beam is bent at "
       "each cell: a solid beam reaches the eye, and a dashed beam, a moment later, misses it to the right. (b) A "
       "planet, drawn as a small disc at the top, sends five beams from different points of its disc. Each beam is "
       "bent a different way by the cells; four reach the eye and one misses it.")


def scene(c):
    for x, y, r in CELLS:
        c.circle((x, y), r, color="muted", width=style.CONSTR, fill=tint("muted", 0.82))
    c.text((1.45, 1.5), "moving cells of air", pos="right", gap=2, color="mutedtext")
    c.circle(EYE, 0.09, color="ink", width=style.VECTOR, fill="white")
    c.text(EYE, "eye", pos="left", gap=5)
    not_to_scale(c, (0.0, -0.3), pos="below")


def beam(c, x0, kinks, end, dash="solid"):
    pts = [(x0, TOP), (x0 + kinks[0], CELL_HI), (x0 + kinks[1], CELL_LO), end]
    c.path(pts, color="accent", width=style.CTRL, dash=dash)


@figure("a1-04-mis-twinkle", size=(WIDE, 2.5), panels=2, alt=ALT)
def mis_twinkle(a, b):
    scene(a)
    a.point((0.0, TOP), r=2.2)
    a.text((0.0, TOP), "star", pos="above", gap=4)
    beam(a, 0.0, (-0.3, 0.25), EYE)
    beam(a, 0.0, (0.25, 0.75), (1.0, 0.0), dash="dashed")
    a.caption = "a star: one thin beam"

    scene(b)
    b.circle((0.0, TOP + 0.05), 0.16, color="ink", width=style.VECTOR, fill="white")
    b.text((0.0, TOP + 0.2), "planet", pos="above", gap=3)
    for x0, k, end in ((-0.12, (-0.55, -0.4), EYE), (-0.06, (0.2, 0.45), EYE), (0.0, (-0.25, 0.15), EYE),
                       (0.06, (0.55, 0.3), EYE), (0.12, (0.35, 0.8), (1.0, 0.0))):
        beam(b, x0, k, end, dash="solid" if end == EYE else "dashed")
    b.caption = "a planet: many beams"
