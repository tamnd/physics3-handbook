"""M1, Chapter 6, fig:km-and-krel. Cart A of 1.0 kg moves at 4.0 m/s toward cart B of 3.0 kg at rest. (a) In the
lab the centre of mass moves at v_cm = 1.0 m/s. (b) Seen from the centre of mass, A moves at +3.0 m/s and B at
-1.0 m/s. (c) The bars: K = 8.0 J = K_cm + K_rel = 2.0 J + 6.0 J (ex:k-cm-rel)."""

from _m1_06 import bars, box, ground

from phb.figlib import FULL, figure, style

MA, MB, VA, VB = 1.0, 3.0, 4.0, 0.0
VCM = (MA * VA + MB * VB) / (MA + MB)
K = 0.5 * MA * VA ** 2 + 0.5 * MB * VB ** 2
KCM = 0.5 * (MA + MB) * VCM ** 2
KREL = 0.5 * MA * (VA - VCM) ** 2 + 0.5 * MB * (VB - VCM) ** 2
assert (VCM, K, KCM, KREL) == (1.0, 8.0, 2.0, 6.0)

ALT = ("(a) Two carts on a track: a small cart of 1.0 kg on the left with an arrow of 4.0 m/s to the right, and a "
       "large cart of 3.0 kg on the right at rest. A mark between them, nearer the large cart, is the centre of mass, "
       "with an arrow of 1.0 m/s. (b) The same carts seen from the centre of mass: the small cart moves right at "
       "3.0 m/s and the large cart left at 1.0 m/s. (c) Three energy bars: K of 8.0 J equals K_cm of 2.0 J plus "
       "K_rel of 6.0 J.")


def carts(c, y, va, vb, vcm, k=0.25):
    ground(c, 0.0, 5.2, y)
    xa, xb = 1.0, 3.6
    box(c, xa, y, 0.6, 0.4, label=r"A")
    box(c, xb, y, 1.0, 0.5, label=r"B")
    xc = (MA * xa + MB * xb) / (MA + MB)
    for x, v, h in ((xa, va, 0.4), (xb, vb, 0.5)):
        if v:
            c.arrow((x, y + h + 0.18), (x + k * v, y + h + 0.18), color="ink", width=style.CURVE,
                    label=rf"{abs(v):.1f}\ \mathrm{{m/s}}", pos="above")
        else:
            c.text((x, y + h + 0.18), "at rest", pos="above", size="footnotesize")
    c.point((xc, y + 0.2), r=2.2)
    c.label((xc, y + 0.2), r"\mathrm{cm}", pos="above", size="footnotesize", gap=3)
    if vcm:
        c.arrow((xc, y + 0.2), (xc + k * vcm, y + 0.2), color="muted", width=style.CURVE)


@figure("m1-06-km-and-krel", size=(FULL, 2.9), alt=ALT)
def frames(c):
    carts(c, 2.4, VA, VB, VCM)
    c.text((-0.2, 3.9), "(a)", pos="right")
    c.text((0.3, 3.9), "in the lab", pos="right", size="footnotesize")
    carts(c, 0.3, VA - VCM, VB - VCM, 0.0)
    c.text((-0.2, 1.8), "(b)", pos="right")
    c.text((0.3, 1.8), "seen from the centre of mass", pos="right", size="footnotesize")
    s = 0.4
    end = bars(c, 6.4, 0.3, [K, KCM, KREL], ["series1", "series2", "series3"],
               ["K", r"K_\mathrm{cm}", r"K_\text{rel}"], s, w=0.5, gap=0.3)
    for i, v in enumerate((K, KCM, KREL)):
        c.label((6.4 + 0.25 + 0.8 * i, 0.3 + s * v), rf"{v:.1f}\ \mathrm{{J}}", pos="above", size="footnotesize")
    c.text((5.9, 3.9), "(c)", pos="right")
