"""E1, Chapter 5, fig:cap-predict. Two horizontal metal plates joined to a battery through a switch, with a sheet
of plastic that fills the lower half of the gap over the whole area of the plates. The battery's + terminal is
joined to the upper plate."""

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

ALT = ("Two horizontal metal plates, one above the other, joined by wires and a closed switch to a battery on the "
       "left; the upper plate is joined to the positive terminal. A tinted plastic sheet lies on the lower plate "
       "and fills the lower half of the gap.")


@figure("e1-05-predict", size=(WIDE, 1.9), alt=ALT)
def predict(c):
    c.view(-0.5, 5.6, -0.9, 2.3)
    xa, xb, yt, yb = 1.6, 5.0, 1.2, 0.0
    c.polygon([(xa, yb), (xb, yb), (xb, (yt + yb) / 2), (xa, (yt + yb) / 2)], fill=tint("accent", 0.82),
              color="muted", width=0.5)
    c.text(((xa + xb) / 2, 0.3), "plastic")
    c.segment((xa, yt), (xb, yt), color="accent", width=2.4)
    c.segment((xa, yb), (xb, yb), color="ink", width=2.4)
    c.label((xb, yt), r"+Q", pos="right", color="accent")
    c.label((xb, yb), r"-Q", pos="right")
    ph.wire(c, [(3.3, yt), (3.3, 1.9), (1.8, 1.9)])
    ph.switch(c, (1.0, 1.9), (1.8, 1.9), closed=True, label="S")
    ph.wire(c, [(1.0, 1.9), (0.2, 1.9), (0.2, 1.5)])
    ph.battery(c, (0.2, -0.3), (0.2, 1.5), label="V", side=1)
    ph.wire(c, [(0.2, -0.3), (0.2, -0.6), (3.3, -0.6), (3.3, yb)])
