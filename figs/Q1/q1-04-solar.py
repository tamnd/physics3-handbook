"""Q1, Chapter 4, fig:pho-solar. The spectrum of the Sun above the air (ASTM E-490, data/Q1/solar-am0) and the parts
that a cell of silicon (E_g = 1.12 eV, lambda_g = 1107 nm) can use: left of the gap each photon delivers only E_g, so
the delivered part is the spectrum times lambda/lambda_g, and the rest is heat; right of the gap the light passes
through. The sums give the ultimate efficiency 0.436 of ex:pho-silicon-limit."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_03 import e490  # noqa: E402
from _q1_04b import HC  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the spectral irradiance of sunlight above the air, in watts per square metre per micrometre, "
       "from 0 to 2200, against wavelength from 0.2 to 2.5 micrometres. The curve rises steeply to a peak near "
       "0.45 micrometres and falls slowly to the right. A vertical dashed line at 1.107 micrometres is labelled "
       "silicon gap. Left of the line, the area under the curve is split by a second curve, lower than the first, "
       "into a lower part labelled delivered and an upper part labelled heat. Right of the line, the area under "
       "the curve is labelled passes through.")

LG = HC / 1.12 / 1000           # um, the threshold of silicon
DATA = e490()


def cut(hi: float) -> list[tuple[float, float]]:
    """The table up to the wavelength hi, with the last point interpolated at hi."""
    out = [(x, y) for x, y in DATA if x < hi]
    (x1, y1), (x2, y2) = out[-1], next((x, y) for x, y in DATA if x >= hi)
    return out + [(hi, y1 + (y2 - y1) * (hi - x1) / (x2 - x1))]


def trap(pts) -> float:
    return sum((y1 + y2) / 2 * (x2 - x1) for (x1, y1), (x2, y2) in zip(pts, pts[1:], strict=False))


LEFT = cut(LG)
P = trap(DATA)
SHARES = (trap([(x, y * x / LG) for x, y in LEFT]) / P, 1 - trap(LEFT) / P)
assert f"{LG:.3f}" == "1.107" and f"{P:.0f}" == "1366"
assert f"{SHARES[0]:.3f}" == "0.436" and f"{SHARES[1]:.3f}" == "0.254", SHARES
assert f"{1 - sum(SHARES):.3f}" == "0.310"


@figure("q1-04-solar", size=(FULL, 2.6), alt=ALT)
def solar(c):
    g = ph.Frame(c, (0.2, 2.5), (0, 2200), box=(0, 0, 5.0, 2.4))
    g.axes(r"\lambda\;(\mu\mathrm{m})", r"E_\lambda\;(\mathrm{W\,m^{-2}}\,\mu\mathrm{m}^{-1})",
           xticks=[0.2, 0.5, 1, 1.5, 2, 2.5],
           yticks=[0, 500, 1000, 1500, 2000])
    left = [(x, y) for x, y in LEFT if x >= 0.2]
    right = [(LG, LEFT[-1][1])] + [(x, y) for x, y in DATA if LG < x <= 2.5]
    low = [(x, y * x / LG) for x, y in left]
    c.region([g(0.2, 0)] + [g(x, y) for x, y in low] + [g(LG, 0)], color="accent", k=style.REGION_STRONG)
    c.region([g(x, y) for x, y in left] + [g(x, y) for x, y in reversed(low)], color="accent")
    c.region([g(LG, 0)] + [g(x, y) for x, y in right] + [g(2.5, 0)], color="muted")
    g.curve(([x for x, _ in left + right[1:]], [y for _, y in left + right[1:]]), color="accent")
    g.curve(([x for x, _ in low], [y for _, y in low]), color="accent", width=style.VECTOR)
    c.segment(g(LG, 0), g(LG, 2200), color="ink", width=style.CTRL, dash="dashed")
    c.text(g(LG, 2200), "silicon gap", pos="right")
    c.text(g(0.72, 450), "delivered", pos="center")
    c.text(g(0.92, 1200), "heat", pos="center")
    c.text(g(1.75, 380), "passes through", pos="center")
