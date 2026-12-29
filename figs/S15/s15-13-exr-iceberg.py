"""S15, Chapter 13, fig:flu-exr-iceberg (exr:flu-iceberg). An iceberg in sea water, seen in cut. Ice has a density
of 917 kg/m^3 and sea water 1025 kg/m^3 (_s15_13c.py, from College Physics 2e, Table 11.1). The outline is drawn so
that the area of the cut above the water line is the part 1 - 917/1025 = 0.105 of the whole (IB_FR): the part
below is fixed, and the part above is stretched up or down until the areas fit. The figure gives no answer.
"""

from _s15_13a import water
from _s15_13c import IB_FR, RHO_ICE, RHO_SEA

from phb.figlib import figure, style

assert (f"{RHO_ICE:.0f}", f"{RHO_SEA:.0f}", f"{1 - IB_FR:.3f}") == ("917", "1025", "0.105")

BELOW = [(-0.55, 0.0), (-0.72, -0.28), (-0.62, -0.68), (-0.32, -0.95), (0.12, -1.0), (0.48, -0.82),
         (0.72, -0.45), (0.6, 0.0)]                       # from the left end of the water line, down and round
ABOVE0 = [(0.6, 0.0), (0.36, 0.2), (0.1, 0.32), (-0.14, 0.22), (-0.4, 0.13), (-0.55, 0.0)]


def area(pts):
    """The area inside a closed outline (the shoelace sum)."""
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))) / 2


K = (1 - IB_FR) / IB_FR * area(BELOW) / area(ABOVE0)      # the stretch of the part above
ABOVE = [(x, K * y) for x, y in ABOVE0]
OUTLINE = BELOW + ABOVE[1:-1]
assert abs(area(ABOVE) / area(OUTLINE) - (1 - IB_FR)) < 1e-12

ICE = rf"{RHO_ICE:.0f}\ \mathrm{{kg/m^3}}"
SEA = rf"{RHO_SEA:.0f}\ \mathrm{{kg/m^3}}"
assert (ICE, SEA) == (r"917\ \mathrm{kg/m^3}", r"1025\ \mathrm{kg/m^3}")

ALT = ("An iceberg floats in sea water, seen in cut. A small part of the white ice stands above the water line, and "
       "most of it is below. The ice is labelled ice, 917 kg/m^3. The water beside it is labelled sea water, "
       "1025 kg/m^3.")


@figure("s15-13-exr-iceberg", size=(3.2, 1.7), alt=ALT)
def iceberg(c):
    water(c, -1.45, 1.75, -1.12, 0.0)
    c.path(OUTLINE, color="ink", width=style.VECTOR, closed=True, fill="white")
    c.text((0.0, -0.3), "ice", pos="center")
    c.label((0.0, -0.52), ICE, pos="center")
    c.text((1.25, -0.62), "sea water", pos="center")
    c.label((1.25, -0.84), SEA, pos="center")
    c.view(-1.45, 1.75, -1.12, 0.5)
