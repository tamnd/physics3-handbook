"""B1, Chapter 9, fig:mus-bottle, Section 3 (a bottle as a Helmholtz resonator, eq:mus-helmholtz). A bottle in
section: the plug of air in the neck, of cross section A and length L_n, moves in and out (double arrow), and the
air of the body, of volume V, is the spring that pushes it back (drawn as a spring under the plug). Some water lies
at the bottom; pouring in more makes V smaller. Not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A bottle in section with a wide body and a narrow neck, and a little water at the bottom. The air in the "
       "neck is shaded as a plug, with a double arrow beside it pointing up and down. A spring hangs from the "
       "bottom of the plug into the body. The neck is labelled A across its width and L_n along its length, and "
       "the body is labelled V.")

BW, BH = 2.4, 2.2          # the body
NW, NH = 0.5, 1.1          # the neck
SH = 0.45                  # the shoulder
WATER = 0.35


@figure("b1-09-bottle", size=(3.2, 2.9), alt=ALT)
def bottle(c):
    x0, x1 = -BW / 2, BW / 2
    n0, n1 = -NW / 2, NW / 2
    top = BH + SH
    c.region([(x0, 0.0), (x1, 0.0), (x1, WATER), (x0, WATER)], color="accent", k=0.8)
    c.region([(n0, top), (n1, top), (n1, top + NH), (n0, top + NH)], color="accent", k=0.45)
    c.polyline([(n0, top + NH), (n0, top), (x0, BH), (x0, 0.0), (x1, 0.0), (x1, BH), (n1, top), (n1, top + NH)],
               color="ink", width=1.4)
    ph.spring(c, (0.0, top), (0.0, 0.9), coils=6, width=0.3, color="muted")
    c.arrow((n1 + 0.3, top + 0.2), (n1 + 0.3, top + NH - 0.2), color="ink", width=1.0, both=True)
    ph.dimension(c, (n0 - 0.3, top), (n0 - 0.3, top + NH))
    c.label((n0 - 0.3, top + NH / 2), r"L_\mathrm{n}", pos="left")
    ph.dimension(c, (n0, top + NH + 0.2), (n1, top + NH + 0.2))
    c.label((0.0, top + NH + 0.2), "A", pos="above")
    c.label((x0 + 0.45, BH / 2 + 0.2), "V", pos="center")
    c.text((x1 - 0.1, WATER / 2), "water", pos="left")
    c.view(x0 - 0.2, x1 + 0.2, -0.15, top + NH + 0.6)
