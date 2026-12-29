"""F7, Chapter 1, fig:exr-rdp-thermometers, exercise exr:rdp-growing-metre. The two readings of Borda and Brisson for
the provisional metre (Delambre 1810, p. 685): at 10 degrees of Réaumur, or 12.5 centigrade, it had 3 feet 11.46
lines, and at 13.8 degrees of Réaumur, or 17.25 centigrade, 3 feet 11.5 lines. The two scales are drawn so that equal
temperatures stand at equal heights, with centigrade = 5/4 Réaumur (eq:rdp-reaumur)."""

from phb.figlib import figure

R_TOP = 16.0                       # the top of the Réaumur scale, degrees
K = 0.12                           # inches for a degree of Réaumur
READ = [(10.0, 12.5, "3 feet 11.46 lines"), (13.8, 17.25, "3 feet 11 lines ½")]
assert all(abs(c - 1.25 * r) < 1e-12 for r, c, _ in READ)
XR, XC = 0.0, 1.1                  # the two scales


def y(reaumur):
    return K * reaumur


ALT = ("Two vertical thermometer scales side by side. The left one is labelled Réaumur and runs from 0 to 16, the "
       "right one is labelled centigrade and runs from 0 to 20, with equal temperatures at equal heights. Two dashed "
       "lines join 10 on the left to 12.5 on the right, and 13.8 on the left to 17.25 on the right, each with an "
       "accent dot at both ends. Beside them the length of the provisional metre is written: 3 feet 11.46 lines at "
       "the lower line and 3 feet 11 lines and a half at the upper one.")


@figure("f7-01-exr-thermometers", size=(3.4, 2.3), alt=ALT)
def thermometers(c):
    c.segment((XR, 0), (XR, y(R_TOP)), color="ink", width=0.7)
    c.segment((XC, 0), (XC, y(R_TOP)), color="ink", width=0.7)
    for r in range(0, int(R_TOP) + 1, 2):
        c.tick((XR, y(r)), (1, 0), length=3.0 if r % 4 == 0 else 1.5)
        if r % 4 == 0:
            c.label((XR, y(r)), str(r), pos="left", gap=2.5)
    for g in range(0, 21, 5):
        c.tick((XC, y(g / 1.25)), (-1, 0), length=3.0 if g % 10 == 0 else 1.5)
        c.label((XC, y(g / 1.25)), str(g), pos="right", gap=2.5)
    c.text((XR, y(R_TOP) + 0.08), "Réaumur", pos="above", gap=1)
    c.text((XC, y(R_TOP) + 0.08), "centigrade", pos="above", gap=1)
    for r, g, words in READ:
        c.segment((XR, y(r)), (XC, y(g / 1.25)), color="muted", width=0.5, dash="dashed")
        c.point((XR, y(r)), color="accent", r=2.2)
        c.point((XC, y(g / 1.25)), color="accent", r=2.2)
        c.text((XC + 0.32, y(r)), words, pos="right", gap=1)
    c.view(-0.4, XC + 1.75, -0.15, y(R_TOP) + 0.35)
