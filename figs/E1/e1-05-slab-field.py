"""E1, Chapter 5, fig:cap-slab-field. A slab with kappa = 3 lies on the lower plate and fills the lower two thirds
of the gap. (a) The free charges: nine + signs on the upper plate (+sigma) and nine - signs on the lower plate
(-sigma); the bound charges: six - signs on the top face of the slab and six + signs along its bottom face, since
sigma_b = (1 - 1/kappa) sigma = 2 sigma/3. (b) The field along a vertical line across the gap, drawn against the
height on the same scale as (a), positive when it points down, in units of E0 = sigma/eps0: E0 of the free charges
in the whole gap (dashed), -E_b = -2 E0/3 of the bound charges only in the slab (dotted), and the sum (solid): E0 in
the air, E0/3 in the slab."""

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two parts. Left: two horizontal plates, nine plus signs on the upper one and nine minus signs on the lower "
       "one. A tinted slab lies on the lower plate and fills two thirds of the gap, with six minus signs along its "
       "top face and six plus signs along its bottom face. Right: a graph of the field across the gap, with the "
       "height up and the field across. A dashed line at E0 runs through the whole gap. A dotted line at minus two "
       "thirds E0 runs only through the slab. A solid line, their sum, is at E0 in the air and at one third E0 in "
       "the slab.")

BLUE = "ink"
H, S = 2.4, 1.6          # the gap and the top of the slab, units of the drawing


def _signs(c, x0, x1, y, n, sign, pos):
    for i in range(n):
        x = x0 + (i + 0.5) * (x1 - x0) / n
        c.label((x, y), sign, pos=pos, color="accent" if sign == "+" else "ink", size="footnotesize", tick=True,
                gap=1.2)


@figure("e1-05-slab-field", size=(FULL, 2.3), alt=ALT)
def slab_field(c):
    xa, xb = 0.0, 3.0
    c.polygon([(xa, 0), (xb, 0), (xb, S), (xa, S)], fill=tint("accent", 0.85), color="muted", width=0.5)
    c.segment((xa, H), (xb, H), color="accent", width=2.4)
    c.segment((xa, 0), (xb, 0), color="ink", width=2.4)
    _signs(c, xa, xb, H, 9, "+", "above")
    _signs(c, xa, xb, 0, 9, "-", "below")
    _signs(c, xa, xb, S, 6, "-", "below")
    _signs(c, xa, xb, 0.02, 6, "+", "above")
    c.label((xa, H), r"+\sigma", pos="left", color="accent")
    c.label((xa, 0), r"-\sigma", pos="left")
    c.label((xb, S), r"-\sigma_\mathrm{b}", pos="right")
    c.label((xb, 0.25), r"+\sigma_\mathrm{b}", pos="right")
    c.label((1.5, 0.8), r"\kappa = 3", pos="center")
    c.text((-0.9, H + 0.45), "(a)", pos="right")
    # (b) the field across the gap
    f = ph.Frame(c, (-0.8, 1.3), (-0.12, 1.0), box=(4.9, -0.12 * H, 8.9, H))
    c.polygon([f(-0.8, 0), f(1.3, 0), f(1.3, 2 / 3), f(-0.8, 2 / 3)], fill=tint("accent", 0.85), color=None)
    for y in (0, 1):
        c.path([f(-0.8, y), f(1.3, y)], color="muted", width=0.6)
    f.axes("E", "", xticks=[-2 / 3, 0, 1 / 3, 1], xticklabels=[r"-\tfrac23E_0", "0", r"\tfrac13E_0", "E_0"],
           yticks=[], grid=False, yat=0, xat=-0.12)
    c.path([f(1, 0), f(1, 1)], color="ink", width=0.8, dash="dashed")
    c.path([f(-2 / 3, 0), f(-2 / 3, 2 / 3)], color=BLUE, width=1.0, dash="dotted")
    c.path([f(1, 1), f(1, 2 / 3), f(1 / 3, 2 / 3), f(1 / 3, 0)], color="accent", width=1.4)
    c.label(f(1, 0.3), "E_0", pos="right")
    c.label(f(-2 / 3, 0.3), r"-E_\mathrm{b}", pos="left", color=BLUE)
    c.label(f(1 / 3, 0.3), "E", pos="left", color="accent")
    c.text((4.3, H + 0.45), "(b)", pos="right")
