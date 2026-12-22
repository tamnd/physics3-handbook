"""F1, Chapter 5, fig:bpi-exr-ship. A ship of length L at the speed v, and a model of the same shape, 25 times
shorter, at the speed v_m in a towing tank, each with the waves of its bow. The two hulls are drawn to scale with each
other.
"""

from phb.figlib import FULL, figure

HULL = [(0.0, 0.0), (0.9, 0.0), (1.0, 0.12), (0.97, 0.18), (0.05, 0.18), (0.0, 0.1)]
DECK = [(0.25, 0.18), (0.25, 0.3), (0.55, 0.3), (0.55, 0.18)]

ALT = ("Two hulls of the same shape sail to the right on wavy lines of water. On the left a long ship, marked ship, "
       "with a double arrow under it marked L and an arrow ahead of it marked v. On the right a tiny copy, marked "
       "model, with an arrow ahead of it marked v m.")


def hull(c, x, y, s, name, speed, label_len):
    pts = [(x + s * a, y + s * b) for a, b in HULL]
    c.path(pts, color="ink", width=0.8, closed=True, fill="white")
    c.path([(x + s * a, y + s * b) for a, b in DECK], color="ink", width=0.6)
    wl = [(x - 0.2 + 0.05 * k, y + 0.05 * s + (0.02 if k % 2 else -0.02)) for k in range(int((s + 0.5) / 0.05))]
    c.path(wl, color="accent", width=0.6)
    c.arrow((x + s + 0.12, y + 0.08 * s), (x + s + 0.42, y + 0.08 * s), width=0.8)
    c.label((x + s + 0.42, y + 0.08 * s), speed, pos="right", gap=2)
    c.text((x + s / 2, y + 0.34 * s), name, pos="above", gap=3)
    if label_len:
        c.arrow((x, y - 0.12), (x + s, y - 0.12), both=True, width=0.5)
        c.label((x + s / 2, y - 0.12), "L", pos="below", gap=2)


@figure("f1-05-exr-ship", size=(FULL, 1.4), alt=ALT)
def exr_ship(c):
    hull(c, 0.2, 0.3, 3.2, "ship", "v", True)
    hull(c, 4.25, 0.3, 3.2 / 25, "model", r"v_\text{m}", False)
