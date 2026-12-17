"""Z0, the gallery of the physics kit (docs/figures.md): the field lines and the equipotentials of a dipole and of
two equal charges. The lines come from the integration of the field, not from a drawing by hand."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

BOX = (-2.6, 2.6, -1.8, 1.8)


@figure("z0-fields", size=(FULL, 2.2), panels=2,
        alt="Field lines with arrows and dashed equipotential lines: from a positive to a negative charge, and "
            "from two equal positive charges.")
def fields(a, b):
    dipole = [(1, (-1, 0)), (-1, (1, 0))]
    ph.equipotentials(a, dipole, [-1.2, -0.6, -0.25, 0.25, 0.6, 1.2], box=BOX)
    lines = ph.field_lines(a, dipole, n=12, box=BOX)
    assert len(lines) == 12
    a.caption = "a dipole"
    two = [(1, (-1, 0)), (1, (1, 0))]
    ph.equipotentials(b, two, [1.6, 2.2, 3.0], box=BOX)
    ph.field_lines(b, two, n=12, box=BOX)
    b.caption = "two equal charges"
