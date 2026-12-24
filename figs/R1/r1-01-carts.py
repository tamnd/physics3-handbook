"""R1, Chapter 1, fig:gal-carts and ex:gal-carts. One perfectly inelastic collision in two frames.

A 1.0 kg cart at 2.0 m/s hits a 2.0 kg cart at rest; they stick and move on at 2/3 m/s. (a) The frame of the track.
(b) A frame moving at 1.0 m/s: 1.0 and -1.0 m/s before, -1/3 m/s after. Bars at the right of each panel give the
momentum before and after: 2.0 kg m/s in (a), -1.0 kg m/s in (b), equal before and after in each.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M1, M2 = 1.0, 2.0
K = 0.45                          # drawing units per m/s of the arrows
B = 0.4                           # drawing units per kg m/s of the bars


def case(u1: float, u2: float):
    w = (M1 * u1 + M2 * u2) / (M1 + M2)
    return w, M1 * u1 + M2 * u2, (M1 + M2) * w


CASES = [(2.0, 0.0), (1.0, -1.0)]
assert round(case(*CASES[0])[0], 2) == 0.67 and round(case(*CASES[1])[0], 2) == -0.33
assert abs(case(*CASES[0])[1] - 2.0) < 1e-12 and abs(case(*CASES[1])[1] + 1.0) < 1e-12
assert all(abs(case(*u)[1] - case(*u)[2]) < 1e-12 for u in CASES)

ALT = ("Two panels, each with a row before and a row after a collision on a track. In the first, in the frame of "
       "the track, a cart of 1.0 kilogram at 2.0 metres per second moves toward a cart of 2.0 kilograms at rest, "
       "and after the collision the two move together at 0.67 metres per second. In the second, in a frame moving "
       "at 1.0 metre per second, the carts move at 1.0 and minus 1.0 metres per second before and together at minus "
       "0.33 after. Beside each panel two equal bars give the momentum before and after: 2.0 kilogram metres per "
       "second in the first panel, minus 1.0 in the second, pointing down.")


def velocity(c, p, u, txt, y):
    if abs(u) < 1e-12:
        c.text((p, y), "at rest", pos="center")
        return
    c.arrow((p, y), (p + K * u, y), color="accent", width=1.1)
    c.label((p + K * u / 2, y), txt, pos="above", color="accent")


def panel(c, u1, u2, labels):
    w, p0, p1 = case(u1, u2)
    for y in (0.0, -1.25):
        ph.ground(c, -0.2, 3.6, y)
    ph.cart(c, (0.5, 0.0), 0.6, 0.3, label=r"1.0\ \mathrm{kg}", color="muted")
    ph.cart(c, (2.2, 0.0), 0.9, 0.35, label=r"2.0\ \mathrm{kg}", color="muted")
    velocity(c, 0.5, u1, labels[0], 0.75)
    velocity(c, 2.2, u2, labels[1], 0.85)
    ph.cart(c, (1.5, -1.25), 0.6, 0.3, color="muted")
    ph.cart(c, (2.25, -1.25), 0.9, 0.35, color="muted")
    velocity(c, 1.9, w, labels[2], -0.4)
    c.text((-0.25, 0.2), "before", pos="left")
    c.text((-0.25, -1.05), "after", pos="left")
    # the bars of momentum
    base = -0.35
    c.segment((3.75, base), (5.15, base), color="ink", width=style.AXIS)
    for x, p, word in ((4.05, p0, "before"), (4.85, p1, "after")):
        c.polygon([(x - 0.13, base), (x + 0.13, base), (x + 0.13, base + B * p), (x - 0.13, base + B * p)],
                  color="ink", width=style.CONSTR, fill=tint("accent", 0.55))
        c.text((x, base + B * p if p < 0 else base), word, pos="below", size="footnotesize")
    c.label((4.45, base + B * max(p0, 0)), labels[3], pos="above")


@figure("r1-01-carts", size=(FULL, 2.3), panels=2, alt=ALT)
def carts(a, b):
    panel(a, *CASES[0], (r"2.0\ \mathrm{m/s}", "", r"0.67\ \mathrm{m/s}", r"p = 2.0\ \mathrm{kg\,m/s}"))
    a.caption = "frame of the track"
    panel(b, *CASES[1], (r"1.0\ \mathrm{m/s}", r"-1.0\ \mathrm{m/s}", r"-0.33\ \mathrm{m/s}",
                         r"p = -1.0\ \mathrm{kg\,m/s}"))
    b.caption = "frame moving at 1.0 m/s"
