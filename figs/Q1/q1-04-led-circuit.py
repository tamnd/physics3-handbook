"""Q1, Chapter 4, fig:pho-led-circuit. The circuit of lab:pho-led-planck: the 5 V pin of the board, a resistor R and
an LED to the ground pin; the input A0 reads the voltage V_b across the LED."""

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A circuit. A box on the left labelled board has three pins labelled 5 V, A0 and GND. A wire from the 5 V "
       "pin goes to a resistor labelled R and then to the top of an LED symbol, a triangle with a bar, with two "
       "small arrows that point away from it. The bottom of the LED goes back to the GND pin. A wire from the "
       "point between the resistor and the LED goes to the A0 pin, and a label V b is beside the LED. An arrow "
       "labelled I points down along the LED.")

BX, TOP, MID, BOT, LX = 0.0, 1.0, 0.0, -1.2, 3.0


@figure("q1-04-led-circuit", size=(3.2, 2.3), alt=ALT)
def led_circuit(c):
    c.polygon([(-1.0, -1.5), (BX, -1.5), (BX, 1.3), (-1.0, 1.3)], color="ink", width=style.VECTOR)
    c.text((-0.5, -0.3), "board", pos="center")
    for y, name in ((TOP, "5 V"), (MID, "A0"), (BOT, "GND")):
        c.point((BX, y), color="ink", r=1.8)
        c.text((BX, y), name, pos="left", size="footnotesize")
    ph.resistor(c, (BX, TOP), (1.8, TOP), label="R")
    ph.wire(c, [(1.8, TOP), (LX, TOP), (LX, 0.45)])
    ph.junction(c, (2.2, TOP))
    ph.wire(c, [(BX, MID), (2.2, MID), (2.2, TOP)])
    s = 0.28
    c.polygon([(LX - s, 0.45), (LX + s, 0.45), (LX, 0.45 - 1.6 * s)], color="ink", width=style.VECTOR)
    c.segment((LX - s, 0.45 - 1.6 * s), (LX + s, 0.45 - 1.6 * s), color="ink", width=style.VECTOR)
    for dy in (0.0, 0.22):
        c.arrow((LX + 0.3, 0.2 - dy), (LX + 0.6, 0.38 - dy), color="ink", width=style.CTRL)
    ph.wire(c, [(LX, 0.45 - 1.6 * s), (LX, BOT), (BX, BOT)])
    c.label((LX - 0.35, 0.2), r"V_\mathrm{b}", pos="left")
    c.arrow((LX + 0.25, -0.5), (LX + 0.25, -0.95), color="ink", width=style.VECTOR)
    c.label((LX + 0.25, -0.72), "I", pos="right")
