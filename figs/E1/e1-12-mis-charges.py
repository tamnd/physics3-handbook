"""E1, Chapter 12, fig:mxw-mis-charges, for mis:mxw-displacement-charges. What the total current is made of, in
three places, in percent. A copper wire at 50 Hz: charges move, and the changing field adds 4.7e-17 of it
(est:mxw-copper), too small to draw. The gap of a capacitor in air: no charge crosses, the whole current is the
changing field eps0 dE/dt. A gap filled with paper (kappa = 2.69, ex:mxw-dielectric-gap): 1/kappa = 37 percent is
the changing field and 63 percent is the polarization current of bound charges."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

KAPPA = 2.69
ROWS = ((r"\text{copper wire}", 100.0, 0.0), (r"\text{paper gap}", 100 * (1 - 1 / KAPPA), 100 / KAPPA),
        (r"\text{air gap}", 0.0, 100.0))

ALT = ("Three horizontal bars of 100 percent each, split into the part carried by moving charges, in grey, and "
       "the part that is a changing electric field, in the accent colour. The copper wire is all moving charges. "
       "The air gap of a capacitor is all changing field. The paper gap is 63 percent moving bound charges and 37 "
       "percent changing field.")


@figure("e1-12-mis-charges", size=(WIDE, 1.7), alt=ALT)
def mis_charges(c):
    f = ph.Frame(c, (0, 100), (0.4, 3.6), box=(0, 0, 4.4, 1.6))
    f.axes(r"\text{share}", "", xunit=r"\%", xticks=[0, 50, 100], yticks=[3, 2, 1],
           yticklabels=[r[0] for r in ROWS], grid=False)
    for k, (_, moving, field) in enumerate(ROWS):
        y = 3 - k
        if moving > 0:
            c.region([f(0, y - 0.3), f(moving, y - 0.3), f(moving, y + 0.3), f(0, y + 0.3)], color="ink", k=0.8,
                     edge="ink")
            c.text(f(moving / 2, y), "charges move", size="footnotesize")
        if field > 0:
            c.region([f(moving, y - 0.3), f(100, y - 0.3), f(100, y + 0.3), f(moving, y + 0.3)], color="accent",
                     k=0.6, edge="accent")
            c.text(f(moving + field / 2, y), "field changes", size="footnotesize")
