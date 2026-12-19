"""M1, Chapter 4, fig:summary-forces-table. A picture table of the six forces of the chapter.

Each cell has a small sketch with the force arrow in its colour, the name of the force and its law: the weight F_g = mg,
the normal force (no formula of its own: it comes from the second law), friction (static up to mu_s F_N, kinetic
mu_k F_N), the spring force F_x = -kx, the tension of a rope, and quadratic drag 1/2 C_D rho A v^2. The sketches are not
to scale.
"""

from _m1_04 import (BODY, DRAG, FRICTION, NORMAL, PUSH, TENSION, WEIGHT, block, ceiling, force, ground, spring,
                    wall)

from phb.figlib import FULL, figure, style

ALT = ("A table of six small pictures, one for each force of the chapter, with its arrow in its colour and its law. "
       "Weight: a block with an arrow down, F sub g equals m g. Normal force: a block on a floor with an arrow up from "
       "the floor, found from the second law. Friction: a block pushed to the right, with friction to the left, at "
       "most mu s times F sub N at rest and mu k times F sub N when it slides. Spring force: a block pulled away from "
       "a wall by a spring that pulls it back, F sub x equals minus k x. Tension: a block hanging from a rope, the rope "
       "pulls up with F sub T. Drag: a falling ball with drag up, one half C D rho A v squared.")

NAMES = ["weight", "normal force", "friction", "spring force", "tension", "drag"]
LAWS = ["F_g = mg", "F_N\\ \\text{from the second law}", "F_{f,s} \\le \\mu_s F_N,\\quad F_{f,k} = \\mu_k F_N", "F_x = -kx",
        "F_T\\ \\text{along the rope}", "F_D = \\tfrac12 C_\\mathrm{D}\\rho A v^2"]


def _caption(c, i):
    c.text((0, -1.05), NAMES[i], pos="center", size="small")
    c.label((0, -1.45), LAWS[i], pos="center", size="footnotesize")


@figure("m1-04-summary-forces-table", size=(FULL, 3.6), panels=6, cols=3, alt=ALT)
def forces_table(*cs):
    w, n, f, s, t, d = cs
    # weight
    block(w, (0, 0.55), 0.7, 0.45)
    force(w, (0, 0.55), (0, -0.95), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    _caption(w, 0)
    # normal force
    ground(n, -0.9, 0.9, 0)
    block(n, (0, 0.225), 0.7, 0.45)
    force(n, (0, 0), (0, 0.85), "\\mathbf{F}_N", color=NORMAL, pos="right")
    _caption(n, 1)
    # friction
    ground(f, -1.1, 1.1, 0)
    block(f, (0, 0.225), 0.7, 0.45)
    force(f, (0.35, 0.3), (0.55, 0), "\\mathbf{F}", color=PUSH, pos="above")
    force(f, (0, 0.0), (-0.75, 0), "\\mathbf{F}_f", color=FRICTION, pos="above")
    _caption(f, 2)
    # spring force
    wall(s, -1.1, -0.1, 0.8)
    spring(s, (-1.1, 0.35), (0.2, 0.35), coils=6, width=0.2)
    block(s, (0.5, 0.35), 0.6, 0.45)
    force(s, (0.5, 0.35), (-0.6, 0.0), None, color=TENSION)
    s.label((0.2, 0.62), "\\mathbf{F}_x", pos="above", color=TENSION)
    _caption(s, 3)
    # tension
    ceiling(t, -0.5, 0.5, 0.95)
    t.segment((0, 0.95), (0, 0.3), color="ink", width=style.VECTOR)
    block(t, (0, 0.08), 0.6, 0.45)
    force(t, (0.0, 0.3), (0, 0.55), "\\mathbf{F}_T", color=TENSION, pos="right")
    _caption(t, 4)
    # drag
    d.circle((0, 0.2), 0.22, fill=BODY, color="ink", width=style.VECTOR)
    force(d, (0, 0.42), (0, 0.5), "\\mathbf{F}_D", color=DRAG, pos="right")
    d.arrow((-0.6, 0.6), (-0.6, -0.1), color="ink", width=style.VECTOR, label="\\mathbf{v}", pos="left")
    _caption(d, 5)
