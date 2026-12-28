"""M3, Chapter 3, fig:act-chain. The chain of @ex:act-chain, to scale: 1.0 m and 0.10 kg between nails 0.80 m apart
at one height. The catenary Y = b cosh(x/b) with b = 0.338 m (ink), sag 0.265 m; a parabola of the same length
(dashed), sag 0.270 m; and the level Y = 0 of zero tension, 0.604 m below the nails (dashed, grey)."""

import numpy as np

import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = kb.CHAIN_S
XS = np.linspace(-S, S, 201)
CAT = kb.B * np.cosh(XS / kb.B) - kb.LEVEL
PAR = kb.C * XS ** 2 - kb.C * S ** 2
assert abs(CAT.min() + kb.SAG) < 1e-12 and PAR.min() < CAT.min()
ALT = ("Two nails at the same height, with a chain hanging between them in a U shape. A solid curve and a dashed "
       "curve almost lie on top of each other; the dashed one sags a little lower in the middle. A horizontal "
       "dashed line further below, marked Y equals 0, shows the level where the tension would be zero. Marks give "
       "the distance between the nails and the sag.")


@figure("m3-03-chain", size=(0.6 * FULL, 2.6), alt=ALT)
def chain(c):
    c.view(-0.62, 0.62, -0.68, 0.14)
    c.segment((-S, 0.0), (S, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    for s in (-S, S):
        c.point((s, 0.0), color="ink", r=2.4)
    c.path(np.stack([XS, PAR], axis=1), color="muted", width=style.VECTOR, dash="dashed")
    c.path(np.stack([XS, CAT], axis=1), color="ink", width=style.VECTOR)
    c.segment((-0.5, -kb.LEVEL), (0.5, -kb.LEVEL), color="muted", width=style.CTRL, dash="dashed")
    c.label((0.5, -kb.LEVEL), r"Y = 0", pos="right", gap=3, color="mutedtext")
    ph.dimension(c, (-S, 0.07), (S, 0.07), rf"{2 * S:.2f}\,\mathrm{{m}}")
    ph.dimension(c, (0.0, 0.0), (0.0, -kb.SAG), rf"{kb.SAG:.3f}\,\mathrm{{m}}")
    c.text((-S, 0.0), "nail", pos="below left", gap=3)
