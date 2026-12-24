"""B1, Chapter 10, fig:col-metamer, Section 1 (two lights that look the same), ex:col-metamer. (a) A line at 580 nm
of power 1; (b) a line at 540 nm of power 0.586 and one at 630 nm of power 1.131 (MIX_A, MIX_B of _b1_10). Under
each, the responses of the L, M and S cones from data/B1/cone-fundamentals as bars: L 0.97 and M 0.65 in both
panels; S is 0.0001 in (a) and 0.003 in (b), too small to see. The lines stand on a wavelength axis from 500 to
660 nm, drawn 1.2 units tall for a power of 1; the bars are 1.4 units tall for a response of 1."""

from phb.figlib import figure

from _b1_10 import MIX_A, MIX_B, cones

ALT = ("Two panels. Each has, at the top, an axis of wavelength from 500 to 660 nanometres with thick vertical lines "
       "on it, and below, three bars labelled L, M and S. Panel a: one line at 580 nanometres labelled power 1. "
       "Panel b: a shorter line at 540 labelled 0.586 and a taller line at 630 labelled 1.131. In both panels the L "
       "bar is labelled 0.97, the M bar 0.65, and the S bar is too small to see.")

Y0 = 2.3


def x_of(lam):
    return (lam - 500) / 40.0


def responses(lines):
    return [sum(p * cones(l)[i] for l, p in lines) for i in range(3)]


def panel(c, lines, words):
    c.segment((0, Y0), (4, Y0), color="ink", width=0.8)
    for lam in (500, 550, 600, 650):
        c.tick((x_of(lam), Y0), (0, -1))
    for (lam, p), w in zip(lines, words):
        c.segment((x_of(lam), Y0), (x_of(lam), Y0 + 1.2 * p), color="accent", width=3.0)
        c.text((x_of(lam), Y0 + 1.2 * p), w, pos="above")
        c.label((x_of(lam), Y0), r"%d\,\mathrm{nm}" % lam, pos="below")
    for k, (name, v) in enumerate(zip("LMS", responses(lines))):
        x = 0.7 + 1.3 * k
        if v > 0.01:
            c.region([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, 1.4 * v), (x - 0.3, 1.4 * v)], color="accent", k=0.45)
            c.text((x, 1.4 * v), "%.2f" % v, pos="above")
        c.label((x, 0), name, pos="below")
    c.segment((0, 0), (3.6, 0), color="ink", width=0.8)
    c.view(-0.3, 4.3, -0.5, 4.1)


R_A = responses([(580, 1.0)])
R_B = responses([(540, MIX_A), (630, MIX_B)])
assert [round(v, 2) for v in R_A[:2]] == [round(v, 2) for v in R_B[:2]] == [0.97, 0.65]
assert R_A[2] < 0.001 and R_B[2] < 0.004


@figure("b1-10-metamer", size=(5.2, 2.6), panels=2, share=False, alt=ALT)
def metamer(a, b):
    panel(a, [(580, 1.0)], ["power 1"])
    a.caption = "one line"
    panel(b, [(540, MIX_A), (630, MIX_B)], ["%.3f" % MIX_A, "%.3f" % MIX_B])
    b.caption = "two lines"
