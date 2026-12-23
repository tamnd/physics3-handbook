"""B1, Chapter 8, fig:srf-drop-size, Section 2 (gravity against the surface). Drops of water at 20 °C resting on
paraffin wax, with the contact angle 107° of tbl:srf-contact, from a largest radius of 0.1 mm to 10 cm. Each shape
is a sessile drop of the Young-Laplace equation with gravity (_b1_08.sessile), with the capillary length
l_c = 2.72 mm of _b1_08. Each drop is drawn at its own scale, with its own scale bar; the bar of the middle drop is
l_c itself. The puddle of 10 cm is drawn with a break in the middle, so that its two edges show at the scale of the
drop of 1 cm. The assert checks that the computed puddle is within 3 percent of the thickness 4.37 mm that
eq:srf-puddle gives for a puddle of any width much larger than l_c."""

from phb.figlib import figure

from _b1_08 import LC, drop_of_width, outline, puddle_thickness

ALT = ("Five drops of water on strips of wax, side by side, each with its own scale bar under it. The first, of "
       "radius 0.1 mm, is a nearly round bead. The second, of radius 1 mm, is a bead a little flattened. The third, "
       "of radius equal to the capillary length, sags into a dome; its scale bar is labelled l_c = 2.72 mm. The "
       "fourth, of radius 1 cm, is a flat cake with rounded edges. The fifth, a puddle of radius 10 cm, is drawn "
       "with a break in its middle; only its two edges show, flat on top and of the same thickness as the cake. "
       "The bars under the last two are 5 mm long.")

TH = 107.0
LCMM = LC * 1000
E = puddle_thickness(TH, LCMM)
# (radius in mm, half-width of the drawing in in, bar in mm, the label of the drop, the label of the bar)
DROPS = [(0.1, 0.30, 0.1, "$R = 0.1$ mm", "0.1 mm"),
         (1.0, 0.30, 1.0, "$R = 1$ mm", "1 mm"),
         (LCMM, 0.30, LCMM, r"$R = \ell_\mathrm{c}$", r"$\ell_\mathrm{c} = 2.72$ mm"),
         (10.0, 0.36, 5.0, "$R = 1$ cm", "5 mm")]
GAP = 0.2
PUD, PUD_S, EDGE = 100.0, 0.36 / 10.0, 13.0   # the puddle in mm, its scale (that of the drop of 1 cm), the edge shown


def strip(c, x0, x1):
    c.region([(x0, -0.07), (x1, -0.07), (x1, 0.0), (x0, 0.0)], color="muted", k=0.6)


def bar(c, x, length, label):
    c.segment((x - length / 2, -0.2), (x + length / 2, -0.2), color="ink", width=1.4)
    c.text((x, -0.2), label, pos="below")


@figure("b1-08-drop-size", size=(5.2, 1.55), alt=ALT)
def drop_size(c):
    x = 0.0
    for r, hw, b, lab, blab in DROPS:
        s = hw / r
        half = drop_of_width(r / LCMM, TH)
        cx = x + 0.38
        pts = [(cx + px * LCMM * s, pz * LCMM * s) for px, pz in outline(half)]
        strip(c, x, x + 0.76)
        c.region(pts, color="accent", k=0.8)
        c.curve(pts, color="accent", width=1.0)
        top = max(p[1] for p in pts)
        c.text((cx, max(top, 0.25)), lab, pos="above")
        bar(c, cx, b * s, blab)
        x += 0.76 + GAP

    half = drop_of_width(PUD / 2 / LCMM, TH)
    thick = max(z for _, z in half) * LCMM
    assert 0 < thick - E < 0.03 * E, thick    # 4.37 mm is the limit of a wide puddle; this one is 10 cm
    edge = [(px * LCMM, pz * LCMM) for px, pz in half if px * LCMM >= PUD / 2 - EDGE]
    w = EDGE * PUD_S
    x0 = x
    left = [(x0 + (PUD / 2 - px) * PUD_S, pz * PUD_S) for px, pz in edge]
    right = [(x0 + 2 * w + 0.22 - (PUD / 2 - px) * PUD_S, pz * PUD_S) for px, pz in edge]
    strip(c, x0, x0 + 2 * w + 0.22)
    for side in (left, right):
        c.region(side + [(side[0][0], 0.0)], color="accent", k=0.8)
        c.curve(side, color="accent", width=1.0)
    mid = x0 + w + 0.11
    for dx in (-0.06, 0.06):
        c.segment((mid + dx - 0.04, -0.12), (mid + dx + 0.04, 0.3), color="ink", width=0.8)
    c.text((mid, 0.3), "$R = 10$ cm", pos="above")
    bar(c, x0 + w / 2, 5.0 * PUD_S, "5 mm")
    c.view(-0.05, x0 + 2 * w + 0.27, -0.55, 0.95)
