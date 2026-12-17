"""M1, front matter, fig:m1-chapter-anatomy. The parts of a chapter of 34 pages, as one bar.

The pages come from docs/plan/volumes/M1.md, section 2.3: 2 for the opening, 3 for the lab, 1 for the
misconceptions, 1 for the summary, 3 for the problems, 4 for the solutions and 1 for the notes; the sections take
the rest.
"""

from phb.figlib import FULL, figure, tint

TOTAL = 34
PARTS = [("opening", 2), ("sections", 0), ("lab", 3), ("misconceptions", 1), ("summary", 1), ("problems", 3),
         ("solutions", 4), ("notes", 1)]
PARTS[1] = ("sections", TOTAL - sum(p for _, p in PARTS))
assert PARTS[1][1] == 19 and sum(p for _, p in PARTS) == TOTAL

ALT = ("A horizontal bar of 34 pages cut into eight parts: the opening, 2 pages; the sections, 19 pages; the lab, "
       "3; the misconceptions, 1; the summary, 1; the problems, 3; the solutions, 4; and the notes, 1.")

H = 1.0
ABOVE = {"misconceptions": 1.5, "problems": 0.45, "notes": 0.45}     # the length of each leader
BELOW = {"opening": 0.45, "lab": 0.45, "summary": 1.5, "solutions": 0.45}


@figure("m1-00-chapter-anatomy", size=(FULL, 1.7), alt=ALT)
def anatomy(c):
    x = 0.0
    for i, (name, pages) in enumerate(PARTS):
        fill = tint("accent", 0.6) if name == "sections" else tint("accent", 0.88 if i % 2 else 0.78)
        c.polygon([(x, 0), (x + pages, 0), (x + pages, H), (x, H)], fill=fill, color="white", width=0.8)
        mid = x + pages / 2
        if name == "sections":
            c.text((mid, H / 2), "the sections, with checks after each one: 19 pages")
        elif name in ABOVE:
            h = H + ABOVE[name]
            c.segment((mid, H), (mid, h), color="muted", width=0.4)
            c.text((mid, h), f"{name} {pages}", pos="above", size="small")
        else:
            h = -BELOW[name]
            c.segment((mid, 0), (mid, h), color="muted", width=0.4)
            c.text((mid, h), f"{name} {pages}", pos="below", size="small")
        x += pages
    c.view(-1.2, TOTAL + 1.2, -2.5, 3.5)
