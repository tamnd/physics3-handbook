"""M1, Chapter 5, fig:rocket-derivation. A rocket and its exhaust at t and at t + dt."""

from phb.figlib import FULL, figure, style, tint


ALT = ("Top: a rocket of mass m moves to the right at the speed v at time t. Bottom: at time t plus dt the rocket "
       "has mass m plus dm and speed v plus dv, and behind it a puff of gas of mass minus dm moves at v minus u. "
       "A dashed boundary holds the same particles in both pictures.")


def hrocket(c, x, y, L=2.6, h=0.5, color="accent"):
    """A rocket lying along the x axis with its tail at x and its axis at y, nose to the right."""
    body = [(x, y - h / 2), (x + 0.75 * L, y - h / 2), (x + L, y), (x + 0.75 * L, y + h / 2), (x, y + h / 2)]
    c.polygon(body, color=color, fill=tint(color, 0.75))
    for s in (-1, 1):
        c.polygon([(x, y + s * h / 2), (x - 0.15 * L, y + s * (h / 2 + 0.2)), (x + 0.22 * L, y + s * h / 2)],
                  color=color, fill=tint(color, 0.55))


@figure("m1-05-rocket-derivation", size=(FULL, 2.4), alt=ALT)
def deriv(c):
    c.rounded_rect(-1.8, 2.3, 7.2, 3.9, 0.3, color="muted", width=style.CTRL, dash="dashed")
    hrocket(c, 1.2, 3.1)
    c.label((2.3, 3.1), "m", pos="center")
    c.arrow((4.2, 3.1), (5.4, 3.1), color="ink", label="v", pos="above")
    c.label((-1.8, 3.9), "t", pos="above right")
    c.rounded_rect(-1.8, 0.0, 7.2, 1.6, 0.3, color="muted", width=style.CTRL, dash="dashed")
    hrocket(c, 2.0, 0.8)
    c.label((3.1, 0.8), "m + \\mathrm{d}m", pos="center")
    c.arrow((5.0, 0.8), (6.4, 0.8), color="ink", label="v + \\mathrm{d}v", pos="above")
    c.circle((0.0, 0.8), 0.32, color="muted", fill=tint("muted", 0.7))
    c.label((0.0, 1.12), "-\\mathrm{d}m", pos="above", gap=3)
    c.arrow((-0.4, 0.8), (-1.6, 0.8), color="ink", label="u", pos="above", at=0.5)
    c.label((0.0, 0.48), "v - u", pos="below", gap=3, color="ink")
    c.label((-1.8, 1.6), "t + \\mathrm{d}t", pos="above right")
