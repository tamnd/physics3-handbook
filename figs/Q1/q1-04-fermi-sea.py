"""Q1, Chapter 4, fig:pho-fermi-sea. The electrons of a metal fill the levels up to the top of a sea, a scheme not
to scale. phi is the energy from the top of the sea to the space outside. Two photons of the same energy h nu: one
lifts an electron from the top, which leaves with K_max; one lifts an electron from the depth delta, which leaves
with K_max - delta."""

from phb.figlib import WIDE, figure, style

PHI, HNU, DELTA = 1.6, 2.4, 0.5
assert HNU - PHI > DELTA > 0

ALT = ("An energy scheme. A tall box open at the top stands for the metal; its lower part is shaded up to a "
       "horizontal line labelled top of the sea. A dashed line higher up, labelled outside, marks the energy in "
       "the vacuum near the metal, at the height phi above the top of the sea. Two vertical arrows of the same "
       "length, both labelled h nu, start inside the sea: the left one from the top of the sea, the right one "
       "from a depth delta below it. The left arrow ends higher above the dashed line, by K max; the right arrow "
       "ends lower, by K max minus delta.")


@figure("q1-04-fermi-sea", size=(WIDE, 2.8), alt=ALT)
def fermi_sea(c):
    c.region([(-1.6, -1.4), (1.0, -1.4), (1.0, 0), (-1.6, 0)], color="muted", k=0.75)
    c.path([(-1.6, PHI - 0.4), (-1.6, -1.4), (1.0, -1.4), (1.0, PHI - 0.4)], color="ink", width=style.VECTOR)
    c.segment((-1.6, 0), (1.0, 0), color="ink", width=style.VECTOR)
    c.text((-1.6, 0), "top of the sea", pos="left")
    c.segment((-1.6, PHI), (2.6, PHI), color="ink", width=style.CTRL, dash="dashed")
    c.text((-1.6, PHI), "outside", pos="left")
    for x, y0, name in ((-0.9, 0.0, r"K_\mathrm{max}"), (0.3, -DELTA, r"K_\mathrm{max} - \delta")):
        c.point((x, y0), color="ink", r=2.0)
        c.arrow((x, y0), (x, y0 + HNU), color="accent", width=style.CURVE, label=r"h\nu", at=0.35, pos="left")
        c.point((x, y0 + HNU), color="ink", r=2.0)
    c.brace((1.3, PHI), (1.3, 0.0), r"\phi")
    c.brace((-0.65, HNU), (-0.65, PHI), r"K_\mathrm{max}")
    c.brace((0.55, HNU - DELTA), (0.55, PHI), r"K_\mathrm{max} - \delta")
    c.brace((0.55, 0.0), (0.55, -DELTA), r"\delta")
