"""E1, Chapter 5, fig:cap-opening. Left: the flash circuit of a disposable camera, as a block diagram. A cell of
1.5 V feeds a step-up circuit (an oscillator and a small transformer), which charges the capacitor C to about 330 V;
the switch then joins C to the flash tube. Right: the foil capacitor of the lab, in a side view drawn thicker than
life: two sheets of kitchen foil with paper between them, pressed by a book, and joined to a multimeter."""

from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two drawings side by side. Left: a circuit. A 1.5 volt cell feeds a box marked step-up circuit. The box "
       "charges a capacitor C to 330 volts, and a switch joins the capacitor to a flash tube. Right: a side view of "
       "a stack on a table: a sheet of foil, some sheets of paper, a second sheet of foil, and a heavy book on top. "
       "A wire from each foil goes to a multimeter.")


@figure("e1-05-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    c.view(-0.4, 11.6, -0.2, 2.5)
    top, bot = 1.7, 0.5
    # the cell and the step-up circuit
    ph.battery(c, (0.3, bot), (0.3, top), label=r"1.5\,\mathrm{V}", side=1)
    ph.wire(c, [(0.3, top), (1.1, top)])
    ph.wire(c, [(0.3, bot), (1.1, bot)])
    c.rounded_rect(1.1, 0.3, 2.5, 1.9, 0.08, color="ink", width=0.8)
    c.text((1.8, 1.27), "step-up")
    c.text((1.8, 0.93), "circuit")
    ph.wire(c, [(2.5, top), (3.6, top)])
    ph.wire(c, [(2.5, bot), (4.9, bot)])
    ph.capacitor(c, (3.2, top), (3.2, bot), label=r"C", side=-1)
    c.label((3.42, 1.1), r"330\,\mathrm{V}", pos="right")
    ph.junction(c, (3.2, top))
    ph.junction(c, (3.2, bot))
    ph.switch(c, (3.6, top), (4.5, top), closed=False)
    ph.wire(c, [(4.5, top), (4.9, top)])
    ph.lamp(c, (4.9, top), (4.9, bot), side=-1)
    c.text((4.9, 0.08), "flash tube")

    # the foil capacitor
    x0, x1 = 6.7, 9.7
    c.polygon([(x0 - 0.4, 0.2), (x1 + 0.7, 0.2), (x1 + 0.7, 0.26), (x0 - 0.4, 0.26)],
              fill=tint("muted", 0.7), color="muted", width=0.5)
    c.segment((x0, 0.34), (x1 + 0.5, 0.34), color="accent", width=1.6)
    c.polygon([(x0 + 0.1, 0.38), (x1, 0.38), (x1, 0.62), (x0 + 0.1, 0.62)], fill=tint("muted", 0.92),
              color="muted", width=0.5)
    for y in (0.44, 0.50, 0.56):
        c.segment((x0 + 0.1, y), (x1, y), color="muted", width=0.3)
    c.segment((x0 - 0.5, 0.66), (x1, 0.66), color="ink", width=1.6)
    c.rounded_rect(x0 + 0.3, 0.72, x1 - 0.3, 1.35, 0.06, color="ink", width=0.8, fill=tint("accent", 0.85))
    c.text(((x0 + x1) / 2, 1.03), "book")
    c.text((x0 + 0.05, 0.47), "paper", pos="left")
    c.text((x1 + 0.55, 0.34), "foil", pos="right")
    ph.wire(c, [(x0 - 0.5, 0.66), (x0 - 0.5, 1.95), (x0 + 0.9, 1.95)])
    ph.wire(c, [(x1 + 0.5, 0.34), (x1 + 0.5, 1.95), (x1 - 0.9, 1.95)])
    ph.meter(c, (x0 + 0.9, 1.95), (x1 - 0.9, 1.95), kind="C", r=0.25)
    c.text(((x0 + x1) / 2, 2.35), "multimeter")
