"""S15, Chapter 4, fig:cen-stores (sec:cen-energy-forms). A box diagram of the stores and transfers of a cyclist who
rides up a hill and brakes on the way down, with no numbers. Each rounded box is a store (the thermal stores in the
colour of E_th from BAR_COLORS); each arrow is a change of store or a transfer. Top row: the chemical energy of the
rider, and the kinetic and gravitational potential energy of the rider, the bike and the Earth, joined by the arrow of
the work of the muscles. Bottom row: the thermal energy of the body, of the air and of the brakes. The chemical store
feeds the thermal energy of the body (the muscles warm up), friction in the brakes turns kinetic and potential energy
into thermal energy of the brakes, and heating carries thermal energy from the warm body and the warm brakes into the
cooler air. Drawn with store_box of _s15_04b.py.
"""

from _s15_04b import store_box

from phb.figlib import figure, style

BW, BH, BT = 1.45, 0.46, 0.62  # the size of a box (BT: the height of a box of the top row)
X0, X1, X2 = 0.0, 2.05, 4.1    # the three columns
Y1, Y0 = 1.05, 0.0             # the two rows

ALT = ("Five rounded boxes joined by arrows. Top left: chemical energy of the rider. Top right: kinetic and "
       "gravitational energy of the rider, the bike and the Earth. An arrow from the first to the second is marked "
       "work of the muscles. Bottom row, three tinted boxes: thermal energy of the body on the left, of the air in "
       "the middle and of the brakes on the right. An arrow goes down from the chemical energy to the thermal energy "
       "of the body, marked muscles warm. An arrow goes down from the kinetic and gravitational energy to the thermal "
       "energy of the brakes, marked friction. Two arrows marked heating run from the body and from the brakes into "
       "the air.")


def arrow(c, p, q):
    c.arrow(p, q, color="ink", width=style.VECTOR)


@figure("s15-04-stores", size=(5.2, 2.1), alt=ALT)
def stores(c):
    store_box(c, (X0, Y1), BW, BT, ("chemical energy", "of the rider"))
    store_box(c, (X2, Y1), BW, BT, ("kinetic and", "gravitational energy", "of rider, bike, Earth"))
    store_box(c, (X0, Y0), BW, BH, ("thermal energy", "of the body"), key="Eth")
    store_box(c, (X1, Y0), BW, BH, ("thermal energy", "of the air"), key="Eth")
    store_box(c, (X2, Y0), BW, BH, ("thermal energy", "of the brakes"), key="Eth")
    h = BW / 2 + 0.06
    arrow(c, (X0 + h, Y1), (X2 - h, Y1))
    c.text(((X0 + X2) / 2, Y1 + 0.05), "work of the muscles", pos="above")
    v = BH / 2 + 0.05
    arrow(c, (X0, Y1 - BT / 2 - 0.05), (X0, Y0 + v))
    c.text((X0 + 0.06, (Y0 + Y1) / 2), "muscles warm", pos="right")
    arrow(c, (X2, Y1 - BT / 2 - 0.05), (X2, Y0 + v))
    c.text((X2 - 0.06, (Y0 + Y1) / 2), "friction", pos="left")
    # the two heating arrows run under the boxes, from the body and from the brakes up into the air
    yb, yl = Y0 - v, Y0 - BH / 2 - 0.24
    for xa, xb in ((X0, X1 - 0.25), (X2, X1 + 0.25)):
        c.path([(xa, yb), (xa, yl), (xb, yl)], color="ink", width=style.VECTOR)
        arrow(c, (xb, yl), (xb, yb))
        c.text(((xa + xb) / 2, yl - 0.04), "heating", pos="below")
