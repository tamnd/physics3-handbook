"""M1, Chapter 8, fig:i-rod-strips. A thin uniform rod of mass M and length L turns about an axis at right angles to
it through its centre. A short piece of length dx at the distance x from the axis has the mass (M/L) dx and brings
x^2 (M/L) dx to I. The sum from -L/2 to L/2 is M L^2 / 12."""

from phb.figlib import WIDE, figure, style, tint

ALT = ("A thin horizontal rod of length L with a vertical dashed axis through its centre. A short piece of the rod of "
       "length dx, at the distance x from the axis, is shaded. A brace marks x from the axis to the piece; the ends of "
       "the rod are at minus L over 2 and L over 2.")

L = 4.0
H = 0.16


@figure("m1-08-i-rod-strips", size=(WIDE, 1.7), alt=ALT)
def rod(c):
    c.polygon([(-L / 2, -H / 2), (L / 2, -H / 2), (L / 2, H / 2), (-L / 2, H / 2)], fill=tint("muted", 0.8),
              color="ink", width=style.VECTOR)
    x0, dx = 1.1, 0.18
    c.polygon([(x0, -H / 2), (x0 + dx, -H / 2), (x0 + dx, H / 2), (x0, H / 2)], fill=tint("accent", 0.35),
              color="accent", width=style.VECTOR)
    c.segment((0, -1.0), (0, 1.0), color="ink", width=style.CTRL, dash="dashed")
    c.text((0, 1.0), "axis", pos="above")
    c.brace((0, H / 2 + 0.08), (x0, H / 2 + 0.08), "x")
    c.label((x0 + dx / 2, -H / 2), r"\mathrm{d}x", pos="below", color="accent")
    c.label((-L / 2, -H / 2), r"-\tfrac{L}{2}", pos="below")
    c.label((L / 2, -H / 2), r"\tfrac{L}{2}", pos="below")
    c.label((x0 + dx + 0.9, 0.75), r"\mathrm{d}m = \tfrac{M}{L}\,\mathrm{d}x", pos="right", color="accent")
