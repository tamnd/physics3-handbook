"""E3, Chapter 4, fig:opi-airy-cones. To scale, in um on the retina: the cones at the centre of the fovea, a hexagonal
pattern with centres CONE = 2.4 um apart, drawn as circles of radius 1.1 um. On top, the images of two points of light
0.77' apart, at the Rayleigh limit of a pupil of 3 mm at 550 nm: two Airy discs of radius EYE_RA = 3.7 um (the first
dark ring) whose centres lie EYE_RA apart (_e3_04b, asserted). The tint of each disc follows the Airy pattern
(airy_disc), so the two add where they overlap.
"""

from _e3_04b import CONE, EYE_RA, W, airy_disc, cones, hex_centres, scale_bar
from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1, Y0, Y1 = -8.6, 8.6, -4.2, 4.2
R_CONE = 1.1
assert round(EYE_RA, 1) == 3.7 and 2 * R_CONE < CONE

ALT = ("To scale, a patch of the retina about 17 micrometres wide at the centre of the fovea. The cones are small "
       "circles in a hexagonal pattern, their centres 2.4 micrometres apart. On top lie the images of two points of "
       "light, two round glows that are darkest at their centres. The first dark ring of each has a radius of 3.7 "
       "micrometres, and the centre of each image lies on the dark ring of the other, 3.7 micrometres apart: the "
       "Rayleigh limit. Each image covers about one and a half cones in radius. A scale bar shows 5 micrometres.")


@figure("e3-04-airy-cones", size=(W(0.8), 2.75), alt=ALT)
def airy_cones(c):
    pts = hex_centres(X0 + R_CONE, X1 - R_CONE, Y0, Y1, CONE, origin=(-EYE_RA / 2, 0.0))
    cones(c, pts, R_CONE)
    centres = [(-EYE_RA / 2, 0.0), (EYE_RA / 2, 0.0)]
    for p in centres:
        airy_disc(c, p, EYE_RA)
        c.point(p, r=1.6, color="accent")
    # the distance between the centres and the radius of the right disc, above the patch
    yd = Y1 + R_CONE + 0.6
    xs = [centres[0][0], centres[1][0], centres[1][0] + EYE_RA]
    for x in xs:
        c.segment((x, 0.0), (x, yd + 0.25), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (xs[0], yd), (xs[1], yd), r"3.7\ \text{µm}", offset=1e-9, ext=False)
    ph.dimension(c, (xs[1], yd), (xs[2], yd), r"3.7\ \text{µm}", offset=1e-9, ext=False)
    # the pitch of the cones, under the lowest row
    y_low = min(q[1] for q in pts)
    q0 = min((q for q in pts if abs(q[1] - y_low) < 1e-9), key=lambda q: q[0])
    yp = Y0 - R_CONE - 0.6
    for x in (q0[0], q0[0] + CONE):
        c.segment((x, y_low), (x, yp - 0.25), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (q0[0], yp), (q0[0] + CONE, yp), r"2.4\ \text{µm}", offset=-1e-9, ext=False)
    c.text((X0 + 0.2, Y1 + R_CONE + 0.1), "cones", pos="above right")
    scale_bar(c, X1 - 5.4, Y0 - R_CONE - 0.6, 5.0, r"5\ \text{µm}")
