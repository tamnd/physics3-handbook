"""M1, Chapter 4, fig:exr-box-push. The figure of exr:box-at-rest.

A box of 25 kg on a level floor, pushed to the right by a horizontal force F. With mu_s = 0.45 the largest static
friction is 110.4 N; a push of 80 N does not move the box, and a push of 150 N gives a = 3.06 m/s^2 with mu_k = 0.30.
"""

from _m1_04 import PUSH, block, force, ground

from phb.figlib import HALF, figure

ALT = ("A box on a level floor. An arrow labelled F pushes it horizontally to the right from its left side. The box "
       "is marked 25 kilograms.")


@figure("m1-04-exr-box-push", size=(HALF, 1.3), alt=ALT)
def box_push(c):
    ground(c, -1.6, 1.8, 0)
    block(c, (0.4, 0.45), 1.2, 0.9, label="25\\,\\mathrm{kg}")
    force(c, (-1.4, 0.45), (1.0, 0), "\\mathbf{F}", color=PUSH, pos="above", at=0.5)
