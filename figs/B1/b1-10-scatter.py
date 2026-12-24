"""B1, Chapter 10, fig:col-scatter, Section 2 (scattering by molecules), eq:col-rayleigh. (a) The power scattered
by a small molecule, (550 nm / lambda)^4, 2.23 at 450 nm and 0.38 at 700 nm. (b) The spectrum above the air from
data/B1/solar-g173 (etr, averaged over bins of 5 nm) and the same times (550 nm / lambda)^4, both scaled to 1 at
550 nm (the bin 547.5-552.5 nm): a model of the light scattered once by clean air."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import SUN

ALT = ("Two graphs against the wavelength from 380 to 750 nanometres. Graph a: a curve falls from about 4.4 at 380 "
       "to about 0.3 at 750, with dots at 450, labelled 2.23, and at 700, labelled 0.38. Graph b: a curve labelled "
       "sunlight stays between about 0.5 and 1.1 across the range. A curve labelled scattered starts near 2.2 at "
       "380, peaks above 3 near 400, and falls to about 0.2 at 750. Both curves pass through 1 at 550.")


def rel(lam):
    return (550.0 / lam) ** 4


def binned(lo=380, hi=750, step=5):
    out = []
    x = lo
    while x < hi:
        vals = [r[1] for r in SUN if x <= r[0] < x + step]
        out.append((x + step / 2, sum(vals) / len(vals)))
        x += step
    return out


ETR = binned()
E550 = [v for x, v in ETR if x == 552.5][0]
assert round(rel(450), 2) == 2.23 and round(rel(700), 2) == 0.38


@figure("b1-10-scatter", size=(5.3, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def scatter(a, b):
    ph.plot_frame(a, 380, 760, 0, 4.8, x=r"\lambda", xunit="nm", y="", xticks=[400, 500, 600, 700],
                  yticks=[0, 1, 2, 3, 4], grid=True)
    a.curve([(l, rel(l)) for l in range(380, 751, 5)], color="accent", width=1.2)
    a.point((450, rel(450)), "2.23", pos="above right")
    a.point((700, rel(700)), "0.38", pos="above")
    a.caption = "scattering by a molecule"
    ph.plot_frame(b, 380, 760, 0, 4.8, x=r"\lambda", xunit="nm", y="", xticks=[400, 500, 600, 700],
                  yticks=[0, 1, 2, 3, 4], grid=True)
    b.curve([(x, v / E550) for x, v in ETR], color="ink", width=1.0)
    b.curve([(x, v / E550 * rel(x)) for x, v in ETR], color="accent", width=1.2)
    b.text((640, 1.0), "sunlight", pos="above right", halo=True)
    b.text((470, 3.0), "scattered", pos="above right", halo=True)
    b.caption = "the light of the sky"
