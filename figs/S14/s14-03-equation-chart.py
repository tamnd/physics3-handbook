"""S14, Chapter 3, fig:acc-equation-chart. Which equation of constant acceleration has which quantities.

Each row is one of the four equations of sec:acc-equations; a dot means that the quantity of the column is in it.
Each equation has four of the five quantities v0, v, a, t and Δx, and the empty cell shows the one it leaves out.
"""

from phb.figlib import figure, style

COLS = [r"v_0", "v", "a", "t", r"\Delta x"]
ROWS = [
    (r"v = v_0 + at", {0, 1, 2, 3}),
    (r"\Delta x = \frac{1}{2}(v_0 + v)\,t", {0, 1, 3, 4}),
    (r"\Delta x = v_0 t + \frac{1}{2}a t^2", {0, 2, 3, 4}),
    (r"v^2 = v_0^2 + 2a\,\Delta x", {0, 1, 2, 4}),
]
assert all(len(s) == 4 for _, s in ROWS) and [min(set(range(5)) - s) for _, s in ROWS] == [4, 2, 1, 3]

ALT = ("A chart with four rows and five columns. The columns are headed v0, v, a, t and Δx. The rows are the "
       "equations v = v0 + at, Δx = (v0 + v) t / 2, Δx = v0 t + a t² / 2 and v² = v0² + 2a Δx, written at the left. "
       "Each row has four dots and one empty cell: the first row has no dot under Δx, the second none under a, the "
       "third none under v and the fourth none under t.")


@figure("s14-03-equation-chart", size=(4.6, 2.1), alt=ALT)
def chart(c):
    dx, dy = 0.62, 0.5
    n = len(ROWS)
    for j, name in enumerate(COLS):
        c.label((j * dx, 0.45), name, pos="center")
    for i, (eq, have) in enumerate(ROWS):
        y = -i * dy
        c.label((-0.4, y), eq, pos="left", gap=0)
        for j in range(len(COLS)):
            if j in have:
                c.circle((j * dx, y), 0.09, color=None, fill="accent")
            else:
                c.circle((j * dx, y), 0.09, color="muted", width=style.CTRL)
    left, right = -3.3, (len(COLS) - 0.5) * dx
    for i in range(n + 1):
        y = 0.25 - i * dy
        c.path([(left, y), (right, y)], color="light" if 0 < i < n else "muted", width=style.GRID)
