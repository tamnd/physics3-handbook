"""M2, Chapter 11, fig:wsp-doppler-signs. The signs of the Doppler formula f' = f (v + v_obs)/(v - v_src): the source
S and the observer O on one line, each speed measured relative to the air and positive when it points toward the
other one."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A source S on the left and an observer O on the right on one line. An arrow v src from S points right, "
       "toward O, and an arrow v obs from O points left, toward S. The words say that each speed is positive "
       "toward the other and is measured relative to the air.")


@figure("m2-11-doppler-signs", size=(WIDE, 0.95), alt=ALT)
def signs(c):
    c.path([(-0.4, 0), (5.4, 0)], color="muted", width=style.CONSTR, dash="dashed")
    ph.particle(c, (0, 0), "S", pos="below", color="accent")
    ph.particle(c, (5, 0), "O", pos="below")
    c.arrow((0, 0), (1.1, 0), color="accent", width=1.2, label="v_\\mathrm{src} > 0", pos="above")
    c.arrow((5, 0), (3.9, 0), color="ink", width=1.2, label="v_\\mathrm{obs} > 0", pos="above")
    c.text((2.5, -0.15), "air at rest", pos="below", color="mutedtext")
