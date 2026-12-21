"""M2, front matter, fig:m2-chapter-parts. The ten parts of each chapter in the order of the text
(docs/plan/40-the-chapter.md): five before and with the sections in the first row, five after them in the second. The
sections and the lab, where the physics is taught and measured, are tinted.
"""

from phb.figlib import FULL, figure, tint

PARTS = ["1 Opening", "2 Goals", "3 Are you ready?", "4 Predict", "5 Sections",
         "6 Lab", "7 Misconceptions", "8 Summary", "9 Problems", "10 Notes"]
TINTED = {"5 Sections", "6 Lab"}
assert len(PARTS) == 10 and TINTED <= set(PARTS)
W, H, GX, GY = 3.85, 0.8, 0.4, 0.7

ALT = ("Ten boxes in two rows of five, joined by arrows in reading order. The first row is Opening, Goals, Are you "
       "ready?, Predict and Sections. An arrow goes down from Sections to the second row: Lab, Misconceptions, "
       "Summary, Problems and Notes. The boxes Sections and Lab are tinted.")


def box(i):
    row, col = divmod(i, 5)
    x0 = col * (W + GX)
    y0 = -row * (H + GY)
    return x0, y0, x0 + W, y0 + H


@figure("m2-front-chapter-parts", size=(FULL, 1.0), alt=ALT)
def chapter_parts(c):
    for i, name in enumerate(PARTS):
        x0, y0, x1, y1 = box(i)
        hot = name in TINTED
        c.rounded_rect(x0, y0, x1, y1, 0.12, color="accent" if hot else "ink", width=0.6,
                       fill=tint("accent", 0.88) if hot else "white")
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), name)
    for i in range(9):
        a, b = box(i), box(i + 1)
        if i == 4:
            xa = (a[0] + a[2]) / 2
            xb = (b[0] + b[2]) / 2
            ym = (a[1] + b[3]) / 2
            c.path([(xa, a[1] - 0.05), (xa, ym), (xb, ym), (xb, b[3] + 0.05)], arrow="->", width=0.6)
        else:
            y = (a[1] + a[3]) / 2
            c.arrow((a[2] + 0.06, y), (b[0] - 0.06, y), width=0.6)
