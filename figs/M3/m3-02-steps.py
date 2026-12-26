"""M3, Chapter 2, fig:lag-steps. A diagram of what each way to the equations of motion keeps: Newton's laws, then
d'Alembert's principle, then Lagrange's equations, with the step between each pair named over the arrow."""

from phb.figlib import FULL, figure, style

ALT = ("Three boxes in a row, joined by arrows. The first box, Newton's laws, says 3 N equations, with the forces "
       "of constraint as unknowns. Over the arrow to the second box: drop the forces of constraint. The second "
       "box, d'Alembert's principle, says n equations, with the accelerations of the particles. Over the arrow to "
       "the third box: inertia through K. The third box, Lagrange's equations, says n equations from one "
       "function, L equals K minus U.")

BOXES = (("Newton's laws", r"$3N$ equations", "forces of constraint", "as unknowns"),
         ("d'Alembert's principle", r"$n$ equations", "accelerations", "of the particles"),
         ("Lagrange's equations", r"$n$ equations", "from one function", r"$\mathcal{L} = K - U$"))
STEPS = ("drop the forces of constraint", "inertia through $K$")


@figure("m3-02-steps", size=(FULL, 1.55), alt=ALT)
def steps(c):
    c.view(0.0, 10.5, -0.05, 2.25)
    w, gap, h = 3.1, 0.6, 1.62
    for i, lines in enumerate(BOXES):
        x0 = i * (w + gap)
        c.rounded_rect(x0, 0.0, x0 + w, h, 0.12, color="accent" if i == 2 else "ink", width=style.VECTOR)
        for j, line in enumerate(lines):
            c.text((x0 + w / 2, h - 0.3 - 0.36 * j), line, pos="center")
        if i < 2:
            c.arrow((x0 + w + 0.08, h / 2), (x0 + w + gap - 0.08, h / 2), color="ink")
            c.text((x0 + w + gap / 2, h + 0.32), STEPS[i], pos="center")
