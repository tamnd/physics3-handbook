"""S14, Chapter 7, fig:snd-balance-push. Two ways to find a mass, no numbers. (a) A pan balance, level, with the body
on the left pan and three standard masses on the right pan. (b) The same body on a level surface with no friction:
a known net force pulls it (accent), and its acceleration is measured (thin arrow); m = F_net / a.
"""

from _s14_03a import acc_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW = 0.26          # the body

ALT = ("Two panels. (a) A pan balance with a level beam. A block marked m sits on the left pan, and three small "
       "standard masses stand on the right pan. (b) The same block on a level surface, with a solid arrow to the "
       "right marked F net and above it a thin arrow to the right marked a. Under the block: m = F net / a.")


def pan(c, x, y):
    """A pan hung from the end of the beam at (x, beam height) by two strings, its middle at (x, y)."""
    c.path([(x - 0.3, y + 0.02), (x - 0.25, y - 0.04), (x + 0.25, y - 0.04), (x + 0.3, y + 0.02)], color="ink",
           width=style.VECTOR)
    for s in (-1, 1):
        c.path([(x, 1.2), (x + s * 0.28, y + 0.02)], color="ink", width=style.CTRL)


@figure("s14-07-balance-push", size=(5.2, 2.0), panels=2, alt=ALT)
def balance_push(a, b):
    # (a) the balance
    a.rounded_rect(-0.35, 0.0, 0.35, 0.08, 0.02, color="ink", width=style.VECTOR, fill="muted!45")
    a.path([(0.0, 0.08), (0.0, 1.2)], color="ink", width=style.VECTOR)
    a.path([(-0.9, 1.2), (0.9, 1.2)], color="ink", width=style.VECTOR)
    a.path([(-0.06, 1.12), (0.0, 1.22), (0.06, 1.12)], color="ink", width=style.CTRL, closed=True, fill="ink")
    pan(a, -0.9, 0.4)
    pan(a, 0.9, 0.4)
    ph.block(a, (-0.9, 0.36 + BW / 2), BW, BW, label="m", fill="muted")
    for x in (0.76, 0.9, 1.04):
        a.rounded_rect(x - 0.05, 0.36, x + 0.05, 0.52, 0.02, color="ink", width=style.CTRL, fill="ink!45")
        a.circle((x, 0.55), 0.025, color="ink", width=style.CTRL, fill="ink!45")
    a.text((0.9, 0.3), "standard masses", pos="below", gap=3)

    # (b) the push
    ph.ground(b, -0.9, 1.6, 0.0)
    m = (0.0, BW / 2)
    ph.block(b, m, BW, BW, label="m", fill="muted")
    ph.force(b, (BW / 2, BW / 2), (0.8, 0.0), r"\mathbf{F}_\text{net}", pos="above")
    acc_arrow(b, (0.0, 0.75), (0.6, 0.75), label=r"\mathbf{a}", pos="right")
    b.label((0.0, -0.05), r"m = F_\text{net} / a", pos="below", gap=6)
