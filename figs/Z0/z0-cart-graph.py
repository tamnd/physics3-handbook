"""Z0, the gallery of the physics kit (docs/figures.md): a set-up and a plot on one canvas. A person pushes a cart, a
Frame beside it plots the speed of the cart with error bars and the model v = a t, and two energy bars end the row."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

A = 0.45                                         # m/s^2, the acceleration of the model
T = [0.5, 1.5, 2.5, 3.5]                         # s, the times of the readings
V = [0.25, 0.66, 1.15, 1.55]                     # m/s, the speeds read from the track
DV = 0.1                                         # m/s, the uncertainty of one reading


@figure("z0-cart-graph", size=(FULL, 2.0),
        alt="A stick person pushes a cart of mass m with a force F. Beside it, a graph of the speed v in metres per "
            "second against the time t in seconds: four points with error bars on the line v = a t. At the right, "
            "two bars K and U under a dashed line E.")
def cart_graph(c):
    assert all(abs(v - A * t) < 2 * DV for t, v in zip(T, V))     # the model goes through each error bar
    ph.ground(c, -0.5, 2.4)
    hand = ph.person(c, (0, 0), h=1.4, arm=-40, lean=0.1)
    cart = ph.cart(c, (hand[0] + 0.6, 0), w=1.2, h=0.7, r=0.12, label="m")
    ph.force(c, cart.corner("top left") + (0, 0.2), (0.8, 0), "F", kind="push")
    ph.cm_mark(c, cart.center + (0.35, -0.12), r=0.08)
    f = ph.Frame(c, (0, 4), (0, 2), box=(3.2, 0.1, 5.8, 1.6))
    f.axes("t", "v", "s", "m/s", xticks=range(5), yticks=(0, 1, 2))
    f.curve(lambda t: A * t, 0, 4, label="v = a t", at=0.9)
    f.errorbars(T, V, yerr=DV)
    ph.energy_bars(c, (7.0, 0.1), [0.5, 1.0], labels=["K", "U"], colors=["accent", "muted"], total=1.5,
                   total_label="E")
