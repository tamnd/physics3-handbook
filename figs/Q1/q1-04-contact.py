"""Q1, Chapter 4, fig:pho-contact. The energies of a phototube with two different metals, a scheme not to scale: the
emitter held at the potential P with respect to the collector has the top of its sea lower by eP; the photon must lift
an electron from the top of the emitter to the energy outside the collector, so h nu = phi_C + eP at the end of the
current, eq:pho-millikan-line."""

from phb.figlib import FULL, figure, style

ALT = ("An energy scheme with two metals side by side, the emitter on the left and the collector on the right, "
       "separated by a gap of vacuum. Each metal is a shaded block up to the top of its sea; the top of the "
       "emitter is drawn lower than the top of the collector by e P. Above each block a dashed line marks the "
       "energy outside the metal, at the height phi E above the emitter and phi C above the collector. A "
       "vertical arrow labelled h nu rises from the top of the emitter to the level outside the collector. A "
       "double arrow on the far right marks the difference e P between the two tops.")

BOT, TOP_E, TOP_C = -1.2, -0.6, 0.0       # the bottom of the blocks and the tops of the two seas
PHI_E, PHI_C = 1.0, 1.6                   # the work functions, in the units of the drawing
EX0, EX1, CX0, CX1 = 0.0, 2.2, 3.8, 6.0   # the emitter and the collector


@figure("q1-04-contact", size=(FULL, 2.2), alt=ALT)
def contact(c):
    for x0, x1, top in ((EX0, EX1, TOP_E), (CX0, CX1, TOP_C)):
        c.region([(x0, BOT), (x1, BOT), (x1, top), (x0, top)], color="accent", k=style.REGION_STRONG)
        c.segment((x0, top), (x1, top), color="accent", width=style.CURVE)
    c.segment((EX0, TOP_E + PHI_E), (EX1, TOP_E + PHI_E), color="ink", width=style.CTRL, dash="dashed")
    c.segment((CX0, TOP_C + PHI_C), (CX1, TOP_C + PHI_C), color="ink", width=style.CTRL, dash="dashed")
    c.text((1.1, BOT), "emitter", pos="below")
    c.text((4.9, BOT), "collector", pos="below")
    c.text((3.0, BOT), "vacuum", pos="below")
    c.arrow((0.35, TOP_E), (0.35, TOP_E + PHI_E), both=True, width=style.CTRL)
    c.label((0.35, TOP_E + PHI_E / 2), r"\phi_\mathrm{E}", pos="right")
    c.arrow((5.3, TOP_C), (5.3, TOP_C + PHI_C), both=True, width=style.CTRL)
    c.label((5.3, TOP_C + PHI_C / 2), r"\phi_\mathrm{C}", pos="right")
    c.helper((1.5, TOP_C + PHI_C), (CX0, TOP_C + PHI_C))
    c.arrow((1.5, TOP_E), (1.5, TOP_C + PHI_C), color="accent", width=style.VECTOR)
    c.label((1.5, 0.05), r"h\nu", pos="right", color="accent")
    c.point((1.5, TOP_E), color="accent", r=2.0)
    c.helper((EX1, TOP_E), (6.75, TOP_E))
    c.helper((CX1, TOP_C), (6.75, TOP_C))
    c.arrow((6.6, TOP_E), (6.6, TOP_C), both=True, width=style.CTRL)
    c.label((6.6, (TOP_E + TOP_C) / 2), "eP", pos="right")
