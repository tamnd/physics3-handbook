"""Q1, Chapter 11, fig:dbw-tem. A transmission electron microscope, as a schematic, not to scale: the electron gun
at the top, a condenser lens that makes the beam parallel on the thin specimen, the objective lens that forms the
first enlarged image, and a projector lens that enlarges it again onto the screen or camera at the bottom. Each
magnetic lens is drawn as the cross-section of its coil on both sides of the column. The rays from one point of the
specimen that the objective accepts fill a cone of half-angle alpha, the aperture angle of ex:dbw-tem-limit.
"""

from phb.figlib import FULL, figure, style

ALT = ("A schematic, not to scale, of a vertical column. At the top, a box labelled electron gun. Below it, three "
       "pairs of small boxes on both sides of the column are labelled condenser lens, objective lens and projector "
       "lens. Rays from the gun spread, are made parallel by the condenser lens and pass a thin horizontal line "
       "labelled specimen. The objective lens brings them to a crossing, and they spread again through the "
       "projector lens onto a wide horizontal bar at the bottom labelled screen or camera. Two dashed lines from the "
       "middle of the specimen go to the edges of the objective lens. One of them makes an angle labelled alpha "
       "with a short dashed vertical line below the specimen.")

Y = {"gun": 3.7, "cond": 3.0, "spec": 2.45, "obj": 2.05, "cross": 1.55, "proj": 0.9, "screen": 0.0}


def lens(c, y, label):
    for s in (1, -1):
        c.polygon([(s * 0.6, y - 0.09), (s * 0.95, y - 0.09), (s * 0.95, y + 0.09), (s * 0.6, y + 0.09)],
                  fill="light", color="ink", width=style.CTRL)
    c.text((0.95, y), label, pos="right", size="footnotesize", gap=4)


@figure("q1-11-tem", size=(FULL, 2.9), alt=ALT)
def tem(c):
    c.polygon([(-0.25, Y["gun"]), (0.25, Y["gun"]), (0.25, Y["gun"] + 0.35), (-0.25, Y["gun"] + 0.35)],
              fill="light", color="ink", width=style.CTRL)
    c.text((0.25, Y["gun"] + 0.17), "electron gun", pos="right", size="footnotesize", gap=4)
    lens(c, Y["cond"], "condenser lens")
    lens(c, Y["obj"], "objective lens")
    lens(c, Y["proj"], "projector lens")
    c.segment((-0.5, Y["spec"]), (0.5, Y["spec"]), color="ink", width=1.8)
    c.text((0.5, Y["spec"]), "specimen", pos="right", size="footnotesize", gap=4)
    c.polygon([(-1.3, Y["screen"] - 0.08), (1.3, Y["screen"] - 0.08), (1.3, Y["screen"]), (-1.3, Y["screen"])],
              fill="light", color="ink", width=style.CTRL)
    c.text((1.3, Y["screen"] - 0.04), "screen or camera", pos="right", size="footnotesize", gap=4)
    for s in (1, -1):
        c.path([(0, Y["gun"]), (s * 0.3, Y["cond"]), (s * 0.3, Y["obj"]), (-s * 0.32, Y["proj"]),
                (-s * 1.2, Y["screen"])], color="accent", width=style.CTRL)
        c.segment((0, Y["spec"]), (s * 0.55, Y["obj"]), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, Y["spec"]), (0, Y["obj"]), color="muted", width=style.CONSTR, dash="dashed")
    c.angle((0, Y["spec"]), (0, Y["obj"]), (0.55, Y["obj"]), label=r"\alpha", r=16)
