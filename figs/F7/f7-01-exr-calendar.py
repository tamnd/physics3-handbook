"""F7, Chapter 1, fig:exr-rdp-calendar, exercise exr:rdp-floreal. Three months of the year 7 of the French Republic,
floréal, prairial and messidor, the eighth, ninth and tenth months, each of 30 days in three décades of ten. The
report on the metre is dated 11 floréal year 7 (Delambre 1810, p. 433), and the first platinum metre went to the
Archives on 4 messidor year 7, which the book writes as 22 June 1799 (p. 693)."""

from phb.figlib import figure

MONTHS = ["floréal", "prairial", "messidor"]
DAYS = 30
D = 4.2 / (len(MONTHS) * DAYS)     # inches for a day
H = 0.16


def X(month, day):
    """The left edge of a day: month 0, 1 or 2, day 1 to 30."""
    return D * (month * DAYS + day - 1)


ALT = ("A horizontal strip divided into three months of 30 days, labelled floréal, prairial and messidor, with a "
       "thin tick every ten days. A mark on day 11 of floréal is labelled report on the metre, and a question mark "
       "stands under it. A mark on day 4 of messidor is labelled metre to the Archives, 22 June 1799.")


@figure("f7-01-exr-calendar", size=(4.6, 1.3), alt=ALT)
def calendar(c):
    W = X(len(MONTHS) - 1, DAYS + 1)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=0.7)
    for m, name in enumerate(MONTHS):
        x0 = X(m, 1)
        if m:
            c.segment((x0, 0), (x0, H), color="ink", width=0.7)
        for d in (11, 21):
            c.segment((X(m, d), 0), (X(m, d), H / 2), color="ink", width=0.4)
        c.text((x0 + 15 * D, H + 0.05), name, pos="above", gap=1)
    for (m, d), words, under in (((0, 11), "report on the metre", "?"), ((2, 4), "metre to the Archives", "22 June 1799")):
        x = X(m, d) + D / 2
        c.region([(X(m, d), 0), (X(m, d) + D, 0), (X(m, d) + D, H), (X(m, d), H)], color="accent", k=0.2)
        c.segment((x, 0), (x, -0.12), color="accent", width=0.6)
        c.text((x, -0.13), words, pos="below", gap=1, color="accent")
        c.text((x, -0.36), under, pos="below", gap=1)
    c.view(-0.1, W + 0.1, -0.62, H + 0.3)
