"""F7, Chapter 1, fig:exr-rdp-toise, exercise exr:rdp-old-measures. The toise of the commission of the metre as a bar of
six feet, and one foot drawn larger as a scale of 144 lines (Delambre 1810, pp. 433 and 445; tbl:rdp-units). A sketch,
not to scale: the lower bar is the foot enlarged."""

from phb.figlib import figure

FEET = 6                 # feet in a toise
LINES = 144              # lines in a foot
assert FEET * LINES == 864
W = 4.0                  # inches for the toise, and for the enlarged foot
F = W / FEET             # one foot on the upper bar
Y_T, Y_F = 1.0, 0.0      # the heights of the two bars
H = 0.14                 # the height of a bar

ALT = ("Two horizontal bars. The upper bar is labelled one toise and is divided into six equal parts. The first part "
       "is shaded and labelled foot. Two thin lines run from its ends to the ends of a longer "
       "lower bar, labelled one foot, enlarged. The lower bar has a tick every 12 lines, with numbers 0, 36, 72, 108 "
       "and 144 under it and the word lines at its right end.")


@figure("f7-01-exr-toise", size=(4.6, 1.55), alt=ALT)
def toise(c):
    # the toise of six feet, the first foot shaded
    c.region([(0, Y_T), (F, Y_T), (F, Y_T + H), (0, Y_T + H)], color="accent", k=0.8)
    c.polygon([(0, Y_T), (W, Y_T), (W, Y_T + H), (0, Y_T + H)], color="ink", width=0.7)
    for k in range(1, FEET):
        c.segment((k * F, Y_T), (k * F, Y_T + H), color="ink", width=0.5)
    c.text((W / 2, Y_T + H + 0.06), "one toise", pos="above", gap=1)
    c.text((F / 2, Y_T - 0.04), "foot", pos="below", gap=1)
    # the first foot, enlarged
    c.helper((0, Y_T), (0, Y_F + H))
    c.helper((F, Y_T), (W, Y_F + H))
    c.polygon([(0, Y_F), (W, Y_F), (W, Y_F + H), (0, Y_F + H)], color="ink", width=0.7)
    for n in range(0, LINES + 1, 12):
        x = W * n / LINES
        c.segment((x, Y_F), (x, Y_F + (H if n % 36 == 0 else H / 2)), color="ink", width=0.5)
        if n % 36 == 0:
            c.label((x, Y_F), str(n), pos="below", gap=2.0)
    c.text((W + 0.08, Y_F + H / 2), "lines", pos="right", gap=1)
    c.text((W / 2, Y_F + H + 0.06), "one foot, enlarged", pos="above", gap=1)
    c.view(-0.2, W + 0.55, -0.32, Y_T + H + 0.3)
