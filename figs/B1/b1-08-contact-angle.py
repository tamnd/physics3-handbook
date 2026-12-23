"""B1, Chapter 8, fig:srf-contact-angle, Section 3 (the contact angle). Water on three solids, not to scale, with the
contact angle measured through the liquid. (a) Clean glass: the water spreads in a thin layer, with the angle near
0°. (b) Paraffin wax: a drop with theta_c = 107° (tbl:srf-contact), the sessile shape of _b1_08 at the radius l_c.
(c) A waxy leaf with small bumps: the drop rests on the tips of the bumps, with air between them; the shape is drawn
with 160°, an angle above 150°."""

import math

from phb.figlib import figure

from _b1_08 import drop_of_width, outline

ALT = ("Three drawings of water on a solid, side by side. (a) Glass: the water lies as a thin, flat layer whose "
       "edge thins out to the glass, and the angle at its edge is labelled theta_c near 0°. (b) Paraffin wax: a "
       "drop sits up like a bead; at its right edge an arc inside the drop marks the angle between the wax and the "
       "surface of the water, labelled theta_c = 107°. (c) Waxy leaf: the surface has a row of small round bumps, "
       "and a nearly round drop rests on their tips, with air in the gaps under it, labelled air between the "
       "bumps; the angle is labelled theta_c above 150°.")


def solid(c, x0, x1):
    c.region([(x0, -0.18), (x1, -0.18), (x1, 0.0), (x0, 0.0)], color="muted", k=0.6)
    c.segment((x0, 0.0), (x1, 0.0), color="ink", width=0.9)


@figure("b1-08-contact-angle", size=(5.2, 1.5), panels=3, alt=ALT)
def contact_angle(a, b, d):
    solid(a, -1.25, 1.25)
    layer = [(x, 0.07 if abs(x) <= 0.5 else 0.035 * (1 + math.cos(math.pi * (abs(x) - 0.5) / 0.5)))
             for x in [k / 40 - 1 for k in range(81)]]
    a.region(layer, color="accent", k=0.8)
    a.curve(layer, color="accent", width=1.0)
    a.label((0.95, 0.06), r"\theta_\mathrm{c} \approx 0^\circ", pos="above")
    a.caption = "glass"
    a.view(-1.3, 1.3, -0.25, 1.25)

    solid(b, -1.25, 1.25)
    pts = outline(drop_of_width(0.75, 107.0, 1.0))
    b.region(pts, color="accent", k=0.8)
    b.curve(pts, color="accent", width=1.0)
    right = pts[-1]
    b.angle(right, (right[0] + math.cos(math.radians(73)), math.sin(math.radians(73))), (right[0] - 1, 0.0),
            r=12)
    b.label((right[0] + 0.05, 0.12), r"\theta_\mathrm{c} = 107^\circ", pos="right")
    b.caption = "paraffin wax"
    b.view(-1.3, 1.3, -0.25, 1.25)

    for k in range(-6, 7):
        x = 0.18 * k
        d.region([(x - 0.06, -0.18), (x - 0.06, 0.0)] + [(x + 0.06 * math.cos(t), 0.06 * math.sin(t))
                 for t in [math.pi * (1 - j / 12) for j in range(13)]] + [(x + 0.06, -0.18)], color="muted", k=0.6)
        d.arc((x, 0.0), 0.06, 0, 180, color="ink", width=0.7)
    d.region([(-1.25, -0.18), (1.25, -0.18), (1.25, -0.05), (-1.25, -0.05)], color="muted", k=0.6)
    pts = [(x - 0.36, z + 0.06) for x, z in outline(drop_of_width(0.55, 160.0, 1.0))]
    d.region(pts, color="accent", k=0.8)
    d.curve(pts, color="accent", width=1.0)
    xm = max(x for x, _ in pts)
    d.label((xm + 0.06, 0.3), r"\theta_\mathrm{c} > 150^\circ", pos="right")
    d.text((0.0, -0.18), "air between the bumps", pos="below")
    d.caption = "waxy leaf"
    d.view(-1.3, 1.3, -0.25, 1.25)
