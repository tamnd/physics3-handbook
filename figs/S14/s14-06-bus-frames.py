"""S14, Chapter 6, fig:fst-bus-frames (the still of the interactive fst-bus-frames). A bus 12 m long at 12 m/s brakes
at 3.0 m/s^2; a toy cart with light, free wheels on its floor keeps its velocity (BUS of _s14_06a; ex:fst-cart-bus).
Rows at t = 0, 0.5 s and 1.0 s (BUS_TS). (a) The frame of the road: the bus at bus_x(t), the cart at cart_x(t); open
arrows for the velocity of the bus (above the roof, ink) and of the cart (accent). The dotted line through the cart is
straight: equal steps in equal times. (b) The frame of the bus: the bus stands still and the cart moves forward from
the middle by 0, 0.375 and 1.5 m, with its velocity relative to the bus (0, 1.5 and 3.0 m/s); the dotted line bends.
To scale in metres, but the cart is drawn larger than a real toy (1.0 m by 0.45 m) so that it shows. Velocities:
KV metres of arrow for each m/s.
"""

from _s14_06a import BUS_A, BUS_L, BUS_TS, BUS_V, bus, bus_x, cart_x, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 3.0             # the height of the bus
ROW = 4.6           # the distance between the rows
KV = 0.28           # metres of arrow for each m/s
CW, CH = 1.0, 0.45  # the cart, drawn larger than a real toy

ALT = ("Two panels, each with three rows at the times 0, 0.5 s and 1.0 s, a bus that brakes with a toy cart on its "
       "floor. (a) Seen from the road: the bus moves to the right by smaller and smaller steps, and its velocity arrow "
       "gets shorter. The cart moves by equal steps and its velocity arrow keeps its length, so it gets nearer to the "
       "front of the bus. (b) Seen from a seat: the bus stands still. The cart starts at rest in the middle and moves "
       "toward the front by larger and larger steps, with a growing velocity arrow.")


def toy(c, x, floor):
    """The cart with its rear at x on the floor."""
    r = 0.12
    c.path([(x, floor + 2 * r), (x + CW, floor + 2 * r), (x + CW, floor + CH), (x, floor + CH)], color="ink",
           width=style.CTRL, closed=True, fill="accent!25")
    for xx in (x + 0.22, x + CW - 0.22):
        c.circle((xx, floor + r), r, color="ink", width=style.CTRL, fill="white")


def row(c, y, x_bus, x_cart, v_bus, v_cart, road):
    """One row: the bus with its rear at x_bus, the cart with its middle at x_cart (both from the rear at t = 0)."""
    if road:
        ph.ground(c, -0.8, 23.3, y, gap=0.9, depth=0.6)
    else:
        c.path([(-0.8, y), (BUS_L + 0.8, y)], color="ink", width=ph.PART)
    floor = bus(c, x_bus, y, L=BUS_L, H=H, r=0.55, fill="muted!25", windows=False)
    toy(c, x_cart - CW / 2, floor)
    if v_cart > 0:
        p = x_cart + CW / 2 + 0.15
        open_arrow(c, (p, floor + 0.3), (p + KV * v_cart, floor + 0.3), w=0.12, head=min(0.7, 0.6 * KV * v_cart))
    if v_bus > 0:
        open_arrow(c, (x_bus + 0.5, y + H + 0.95), (x_bus + 0.5 + KV * v_bus, y + H + 0.95), color="ink", w=0.12,
                   head=0.7)
    return floor


@figure("s14-06-bus-frames", size=(5.2, 2.6), panels=2, ratios=(24.1, 13.6), alt=ALT)
def bus_frames(a, b):
    road_pts, seat_pts = [], []
    for k, t in enumerate(BUS_TS):
        y = -k * ROW
        vb = BUS_V - BUS_A * t
        f = row(a, y, bus_x(t), cart_x(t), vb, BUS_V, True)
        road_pts.append((cart_x(t), f + CH + 0.1))
        a.label((-0.8, y + H / 2), "t = 0" if t == 0 else rf"t = {t:.1f}\,\mathrm{{s}}", pos="left", gap=3)
        xs = cart_x(t) - bus_x(t)
        f = row(b, y, 0.0, xs, 0.0, BUS_V - vb, False)
        seat_pts.append((xs, f + CH + 0.1))
    for c, pts in ((a, road_pts), (b, seat_pts)):
        c.path(pts, color="accent", width=style.CONSTR, dash="dotted")
