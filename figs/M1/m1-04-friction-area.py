"""M1, Chapter 4, fig:friction-area. The same brick on its large face and on its narrow face.

The brick has weight 20 N and mu_k = 0.35 on the board, so a spring scale that pulls it at constant speed reads 7.0 N on
either face. On the narrow face the load presses on a smaller area, so each spot of contact is pressed harder and
grows; the real area of contact, and with it the friction, stays about the same.
"""

from _m1_04 import FRICTION, TENSION, block, force, ground, spring

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Left: a brick lying on its large face on a board, pulled to the right by a spring scale; the "
       "friction arrow to the left is labelled 7.0 newtons. Right: the same brick standing on its narrow face, pulled "
       "in the same way; the friction arrow is again 7.0 newtons.")


@figure("m1-04-friction-area", size=(FULL, 1.5), panels=2, alt=ALT)
def area(a, b):
    for c, (w, h) in ((a, (2.0, 0.6)), (b, (0.8, 1.5))):
        ground(c, -1.6, 3.2, 0)
        block(c, (0, h / 2), w, h)
        x = w / 2
        spring(c, (x, h / 2), (x + 1.2, h / 2), coils=5, width=0.18, color="series4")
        c.segment((x + 1.2, h / 2), (x + 1.5, h / 2), color="ink", width=style.VECTOR)
        force(c, (x + 1.5, h / 2), (0.9, 0), "\\mathbf{F}_T", color=TENSION, pos="above")
        force(c, (0, 0.1), (-1.5, 0), "F_f = 7.0\\,\\mathrm{N}", color=FRICTION, pos="left")
