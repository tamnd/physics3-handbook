"""M1, Chapter 4, fig:friction-vs-push. The friction force on a block against the push of a hand (the static state of
the moving figure friction-vs-push).

The block has weight 20 N on a level floor with mu_s = 0.50 and mu_k = 0.35. While the block stays at rest, the static
friction equals the push, up to mu_s F_N = 10 N. Past that push the block slips, and the friction drops to the kinetic
level mu_k F_N = 7 N whatever the push. In the moving figure the reader raises the push.
"""

from _m1_04 import FRICTION, NORMAL, PUSH, WEIGHT, Frame, block, force, ground

from phb.figlib import FULL, figure, style

W, MUS, MUK = 20.0, 0.50, 0.35
FS, FK = MUS * W, MUK * W
assert (FS, round(FK, 9)) == (10.0, 7.0)

ALT = ("Left: a block on a floor with four forces: the push of a hand to the right, the friction to the left, the "
       "weight down and the normal force up. Right: a graph of the friction force against the push, both from 0 to "
       "16 newtons. The friction rises along the line friction equals push up to 10 newtons, the most that static "
       "friction can give. Then it drops at once to 7 newtons and stays there as the push grows; the block slides.")


@figure("m1-04-friction-vs-push", size=(FULL, 2.4), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def friction_push(a, b):
    ground(a, -1.8, 1.8, 0)
    block(a, (0, 0.4), 1.2, 0.8)
    force(a, (-1.6, 0.4), (1.0, 0), "\\mathbf{F}", color=PUSH, pos="above", at=0.5)
    force(a, (0.0, 0.1), (-1.1, 0), "\\mathbf{F}_f", color=FRICTION, pos="left")
    force(a, (0.15, 0.4), (0, -1.2), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(a, (-0.15, 0.4), (0, 1.2), "\\mathbf{F}_N", color=NORMAL, pos="left")

    f = Frame(b, (0, 16), (0, 12), (0, 0, 7.0, 4.2))
    f.axes(xlabel="F\\,(\\mathrm{N})", ylabel="F_f\\,(\\mathrm{N})", xticks=[0, 4, 8, 12, 16], yticks=[0, 4, 8, 12])
    b.curve([f(0, 0), f(FS, FS)], color=FRICTION)
    b.segment(f(FS, FS), f(FS, FK), color=FRICTION, width=style.CTRL, dash="dashed")
    b.curve([f(FS, FK), f(16, FK)], color=FRICTION)
    b.point(f(FS, FS), color=FRICTION, r=2.0)
    b.helper(f(0, FS), f(FS, FS))
    b.label(f(0, FS), "\\mu_s F_N", pos="left", size="footnotesize")
    b.label(f(16, FK), "\\mu_k F_N", pos="above left", size="footnotesize")
    b.text(f(4.5, 8.5), "at rest", pos="center", size="footnotesize")
    b.text(f(13, 4.5), "slides", pos="center", size="footnotesize")
