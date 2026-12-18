"""Z0, the gallery of the physics kit (docs/figures.md): vectors. A force with its components, forces tip to tail,
and a length marked as in a drawing."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


@figure("z0-vectors", size=(FULL, 1.7), panels=3,
        alt="A force F with its components F_x and F_y; three forces tip to tail and their sum F; a block with its "
            "length marked.")
def vectors(a, b, c):
    ph.coord_axes(a, (0, 0), 2.4, labels=("x", "y"), color="muted")
    fx, fy = ph.components(a, (0, 0), (2, 1.3), labels=("F_x", "F_y"))
    ph.force(a, (0, 0), (2, 1.3), r"\mathbf{F}")
    a.angle((0, 0), (1, 0), (2, 1.3), r"\alpha", r=14)
    assert math.isclose(fx, 2) and math.isclose(fy, 1.3)
    a.caption = "components"
    total = ph.tip_to_tail(b, (0, 0), [(1.6, 0.3), (0.4, 1.2), (-0.8, 0.5)],
                           [r"\mathbf{F}_1", r"\mathbf{F}_2", r"\mathbf{F}_3"], total=r"\mathbf{F}")
    assert math.isclose(total[0], 1.2) and math.isclose(total[1], 2.0)
    b.caption = "a sum"
    body = ph.block(c, (0, 0.35), 1.4, 0.7, label="m")
    ph.ground(c, -1.2, 1.2)
    ph.dimension(c, body.corner("top left"), body.corner("top right"), r"\ell", offset=0.3)
    c.caption = "a length"
