# Figures

A figure of Physics 3.0 is a short Python program in `figs/<code>/`. The program draws with `phb.figlib`, the figure library of physics3-agent, and `phb figs` writes the picture beside the program. This page shows the physics helpers of the library, one example for each group with its picture, and the steps from a program to the PDF, the web pages and the Vietnamese picture. The full reference of the library is `docs/figures.md` of tamnd/physics3-agent, with a gallery of every helper.

The pictures on this page are the programs of `figs/Z0/`, the gallery of the physics kit. Copy from them.

## The helpers in short

The physics helpers are the module `phb.figlib.physics` of tamnd/physics3-agent. Import them with this line:

```python
from phb.figlib import physics as ph
```

A first figure, a block at rest on a slope with its weight and the normal force:

```python
"""M1, Chapter 4, fig:block-on-slope. A block at rest on a slope of 25 degrees."""

from phb.figlib import HALF, figure
from phb.figlib import physics as ph


@figure("m1-04-block-on-slope", size=(HALF, 1.6), alt="A block on a slope with its weight mg and the normal force N.")
def block_on_slope(c):
    s = ph.incline(c, base=3.6, angle=25)
    b = ph.block_on(c, s, 2.2)
    ph.force(c, b.center, (0, -1.4), "m g", kind="weight")
    ph.force(c, b.center, 1.4 * s.n, "N", kind="normal")
```

Each helper draws on a canvas in the units of the drawing and computes what it draws from its numbers: the tangent points of a rope on a pulley, the field lines by integration of the field, the fit by weighted least squares, the orbit from Kepler's equation. Use `assert` to check the numbers that the text gives, as the programs of `figs/Z0/` do.

## Set up

1. Run the `phb` that `EDITION` pins, with `uvx` as the README shows (`uvx --python 3.14 --from git+https://github.com/tamnd/physics3-agent@<agent_version> phb`). Do not install phb of main: it has checks that the pin does not have, and code that is in no release.
2. Put the program in `figs/<code>/`. Name the figure `<code lower case>-<chapter>-<name>`, for example `m1-12-kepler-ellipse`. A helper shared by the programs of one chapter goes in a file whose name starts with `_`, such as `figs/M1/_m1_12.py`.
3. Run `phb figs --volume M1`. It draws the figures that changed into `.cache/figs/M1/` for the build, and writes `figs/M1/<name>.svg` beside each program.
4. Look at the SVG. Fix labels that overlap, wrong scales and wrong numbers. A wrong figure is worse than no figure.
5. Run `phb figs --volume M1 --lang vi` for the Vietnamese pictures (see below), then `phb check --volume M1`.
6. Commit the program, its SVG, its sidecar and its `.vi.svg` together.

The text uses a figure with a figure block, as in `docs/content-format.md`: `::: figure fig:block-on-slope {fig=m1-04-block-on-slope width=0.5}`. The PDF and the web pages take the picture from the cache, and `phb figs` keeps the cache current: a figure is drawn again only when its program, its helpers or the library changes.

## The rules of a physics figure

- One accent. The main object (the force of the question, the curve, the orbit) is in the accent, the rust red A1381B of the site. The set-up and the rest are in ink and grey. The helpers do this by default.
- Labels are math, as `"m g"` or `r"\mathbf{F}_1"`. The library puts them in `$...$`. A label with words goes through the sidecar (see below), so no helper draws a word by itself.
- Units are upright in brackets on an axis: `plot_frame(..., x="t", xunit="s")` gives *t* (s).
- Each data set is a plot with error bars, and each fit says what it fits.
- Each figure has alt text: `@figure(..., alt="...")`.
- Sizes are in inches at print size: `FULL` (5.3), `WIDE` (4.25), `HALF` (2.6) and `MARGIN` (1.5) for the width, and at most 3.6 for the height.

## Vectors and forces

`force(c, p, v, label)` draws a force from `p` along `v` and gives back its tip. `components(c, p, v, labels, axis=0)` draws the two components along a tilted axis with dashed helper lines and gives back their sizes. `tip_to_tail(c, p, vs, labels, total=...)` draws vectors tip to tail and gives back the sum. `dimension(c, p, q, label)` marks a length. `coord_axes(c, origin, length, labels, angle)` draws small axes at any angle. `force(..., kind="weight")` gives the force the colour of its kind, the same in every figure of a volume: weight `series1`, friction `series2`, normal `series3`, tension and spring `series4`, drag `series5`, a push in ink (`ph.FORCES`). These are series colours, so a figure that uses them has nothing in the accent; the library does not allow both in one figure.

```python
ph.coord_axes(a, (0, 0), 2.4, labels=("x", "y"), color="muted")
fx, fy = ph.components(a, (0, 0), (2, 1.3), labels=("F_x", "F_y"))
ph.force(a, (0, 0), (2, 1.3), r"\mathbf{F}")
total = ph.tip_to_tail(b, (0, 0), [(1.6, 0.3), (0.4, 1.2), (-0.8, 0.5)],
                       [r"\mathbf{F}_1", r"\mathbf{F}_2", r"\mathbf{F}_3"], total=r"\mathbf{F}")
```

![Vectors: components, a sum, a length](../figs/Z0/z0-vectors.svg)

Program: `figs/Z0/z0-vectors.py`.

## Free-body diagrams

`free_body(c, forces, at, body="point" | "block" | "ball", net=None)` draws a body and its forces. Each force is `(vector, label)`, or `(vector, label, start)` for a force that does not start at the centre. It gives back the net force; with `net=` a label, it also draws the net force as a dashed grey arrow. `block`, `ball` and `particle` draw the bodies alone; `block` gives back a `Body` with `center`, `side("top")` and `corner("top left")`.

```python
ph.free_body(c, [((T * cos(t), T * sin(t)), "T"), ((0, -mg), "m g"), ((0, N), "N"), ((-f, 0), "f")],
             body="block", size=(0.9, 0.6), net=r"\mathbf{F}_{\mathrm{net}}")
```

![Free-body diagrams: at rest, pulled, hanging](../figs/Z0/z0-free-body.svg)

On a slope, split the weight with `components(..., axis=s.tilt)`:

```python
s = ph.incline(c, base=3.6, angle=25)
blk = ph.block_on(c, s, 2.2, 0.7, 0.45)
ph.components(c, blk.center, (0, -1.6), labels=(r"m g \sin\theta", r"m g \cos\theta"), axis=s.tilt)
ph.force(c, blk.center, (0, -1.6), "m g")
```

![A free-body diagram on an incline](../figs/Z0/z0-incline-forces.svg)

Programs: `figs/Z0/z0-free-body.py`, `figs/Z0/z0-incline-forces.py`.

## Set-ups: surfaces, springs, pulleys, ropes and inclines

`ground`, `ceiling`, `wall` and `surface` draw hatched surfaces. `spring(c, p, q, coils=7, label=)` draws a spring from `p` to `q`. `pulley(c, center, r, support=)` gives back a `Pulley`; `rope_over(c, pulley, p, q)` draws a rope from `p` over the pulley to `q` on its tangent points, and gives back the length of the rope. `rope(c, points)` draws a straight rope. `incline(c, foot, base, angle)` draws a wedge and gives back a `Slope` with the unit vectors `u` (up the slope) and `n` (out of it) and the angle `tilt`; `block_on(c, slope, at)` puts a block on it.

```python
s = ph.incline(a, base=3.0, angle=30)
blk = ph.block_on(a, s, 1.6, 0.7, 0.45, label="m")
ph.wall(b, 0, 0, 1.0, side="left")
ph.spring(b, (0, 0.3), (1.6, 0.3), label="k")
p = ph.pulley(c, (0, 1.9), 0.3, support=(0, 2.4))
length = ph.rope_over(c, p, m1.side("top"), m2.side("top"))
```

![Set-ups: an incline, a spring, a pulley](../figs/Z0/z0-setups.svg)

Program: `figs/Z0/z0-setups.py`.

## Fields of point charges

A charge is `(q, (x, y))`. `field_lines(c, charges, n=12, box=)` integrates the lines of the field from the positive charges, draws them with arrows and draws the charges (+ in the accent, - in ink). `equipotentials(c, charges, levels, box=)` draws dashed grey lines of equal potential (with k = 1). `field_at`, `potential_at` and `contour` give the numbers and the lines without a drawing.

```python
dipole = [(1, (-1, 0)), (-1, (1, 0))]
ph.equipotentials(a, dipole, [-1.2, -0.6, -0.25, 0.25, 0.6, 1.2], box=(-2.6, 2.6, -1.8, 1.8))
ph.field_lines(a, dipole, n=12, box=(-2.6, 2.6, -1.8, 1.8))
```

![Field lines and equipotentials of a dipole and of two equal charges](../figs/Z0/z0-fields.svg)

Program: `figs/Z0/z0-fields.py`.

## Circuits

Each part goes from `p` to `q` and has an optional label: `resistor` (a zigzag, or a box with `iec=True`), `capacitor`, `inductor`, `battery` (the long plate, +, faces `q`), `switch(closed=False)`, `meter(kind="V")`, `lamp`. `wire(c, points)` joins them, `junction` marks a node, and `current(c, p, q, "I")` puts the arrow of a current on a wire. `side=-1` puts a label on the other side.

```python
ph.battery(c, (0, 0), (0, 2), r"\mathcal{E}", side=1)
ph.switch(c, (0, 2), (1.5, 2), "S", side=1)
ph.resistor(c, (1.5, 2), (3, 2), "R")
ph.meter(c, (3, 2), (4.5, 2), "A")
ph.current(c, (4.5, 2), (4.5, 0), "I", t=0.2)
```

![A circuit](../figs/Z0/z0-circuit.svg)

Program: `figs/Z0/z0-circuit.py`.

## Plots: axes with units, error bars and a fit

Use a figure with `aspect="auto"`, so that each axis has its own scale. `plot_frame(c, x0, x1, y0, y1, x=, xunit=, y=, yunit=, xticks=, yticks=)` draws the axes with ticks, numbers, the names of the quantities with their units, and a light grid. `errorbars(c, xs, ys, yerr, xerr=None)` draws the points with their bars. `linear_fit(xs, ys, yerr)` fits a straight line by weighted least squares and gives back a `Fit` with `slope`, `intercept`, `slope_err`, `intercept_err`, `chi2` and `dof`; `fit_line(c, fit, x0, x1, label=)` draws it.

```python
fit = ph.linear_fit(load, ext, 0.3)
k, dk = 100 / fit.slope, 100 * fit.slope_err / fit.slope ** 2
ph.plot_frame(a, 0, 3.2, 0, 13, x="F", xunit="N", y="x", yunit="cm", xticks=[0, 1, 2, 3], yticks=[0, 4, 8, 12])
ph.fit_line(a, fit, 0.2, 3.1, label=rf"k = {k:.1f} \pm {dk:.1f}\ \mathrm{{N/m}}", at=0.55, pos="below right")
ph.errorbars(a, load, ext, 0.3)
```

![Data with a fit, and a computed curve](../figs/Z0/z0-data.svg)

Program: `figs/Z0/z0-data.py`. To plot the output of a simulation of `sims/`, read its CSV file with `ph.read_table(path)`, which gives a map from the name of each column to its numbers.

## A set-up and a plot on one canvas

`Frame(c, xr, yr, box=(x0, y0, x1, y1))` puts a plot of the data range `xr` by `yr` in a box of the drawing, so a set-up and its graph, or two plots with their own scales, share one canvas and one figure. Call the frame to map a data point into the drawing. `axes` draws the axes with units, ticks and a light grid, `curve` draws a function or a list of points, and `point`, `errorbars` and `fit_line` take data units. `cart` draws a body on two wheels at any angle and gives back its `Body`, `person` draws a stick person and gives back the hand, `cm_mark` draws the sign of a centre of mass, and `energy_bars` draws bars of energy (or momentum) with a dashed total.

```python
hand = ph.person(c, (0, 0), h=1.4, arm=-40, lean=0.1)
cart = ph.cart(c, (hand[0] + 0.6, 0), w=1.2, h=0.7, r=0.12, label="m")
ph.force(c, cart.corner("top left") + (0, 0.2), (0.8, 0), "F", kind="push")
f = ph.Frame(c, (0, 4), (0, 2), box=(3.2, 0.1, 5.8, 1.6))
f.axes("t", "v", "s", "m/s", xticks=range(5), yticks=(0, 1, 2))
f.curve(lambda t: A * t, 0, 4, label="v = a t", at=0.9)
f.errorbars(T, V, yerr=DV)
ph.energy_bars(c, (7.0, 0.1), [0.5, 1.0], labels=["K", "U"], colors=["accent", "muted"], total=1.5, total_label="E")
```

![A push on a cart, its speed, and energy bars](../figs/Z0/z0-cart-graph.svg)

Program: `figs/Z0/z0-cart-graph.py`.

## Orbits

`orbit(c, a, e, focus=(0, 0), angle=0, sun="S", labels=)` draws a Kepler ellipse with the Sun at a focus and gives back an `Orbit` with `point(nu)` (the point at the true anomaly `nu`, in degrees), `at_time(frac)` (the point at a fraction of the period, from Kepler's equation), `b`, `p`, the foci and the apsides. `semi_axes` marks `a` and `b`, and `swept_area(c, orbit, nu0, nu1)` shades the area that the radius sweeps and gives it back. `ellipse` draws any ellipse. `conic(p, e)` gives the points of any orbit about a focus, a circle, an ellipse, a parabola or a hyperbola (an open orbit up to `rmax`), and `projectile(v0, angle, h0)` gives the path of a ball with no air down to the ground.

```python
o = ph.orbit(a, a=1.5, e=0.6, sun="S", labels={"peri": "P", "apo": "A", "focus": "F'"})
ph.semi_axes(a, o)
```

![An ellipse, and equal areas in equal times](../figs/Z0/z0-orbits.svg)

Program: `figs/Z0/z0-orbits.py`.

```python
pts = ph.conic(1.0, e, rmax=2.6)
path = ph.projectile(10.0, 30)
```

![Conics about one focus, and the paths of a ball thrown at three angles](../figs/Z0/z0-conics.svg)

Program: `figs/Z0/z0-conics.py`.

## From the helpers of a chapter to the kit

The first chapters of M1 drew with helpers of their own in `figs/M1/_m1_*.py`. The kit has each of them, so a new program can use the kit, and an old one can move to it when its chapter changes:

| Helper of a chapter | In the kit |
| --- | --- |
| `Frame` with `axes`, `fn`, `pts`, `errbar`, `point` (`_m1_01`, `_m1_04`, `_m1_05`, `_m1_06`) | `ph.Frame` with `axes`, `fn`, `pts`, `errorbars`, `point`, `curve`, `fit_line` |
| `ground`, `wall`, `ceiling`, `slope_line`, `slope_ground` | `ph.ground`, `ph.wall`, `ph.ceiling`, `ph.surface(c, p, q)` |
| `block`, `box`, `block_on`, `wedge`, `slope_block` | `ph.block`, `ph.incline`, `ph.block_on` |
| `cart`, `ball`, `body_dot`, `dot`, `person`, `cm_mark` | `ph.cart`, `ph.ball`, `ph.particle`, `ph.person`, `ph.cm_mark` |
| `force` and the colours `WEIGHT`, `NORMAL`, `FRICTION`, `TENSION`, `DRAG`, `PUSH` (`_m1_04`) | `ph.force(..., kind="weight")` and `ph.FORCES` |
| `spring`, `pulley`, `rope` | `ph.spring`, `ph.pulley`, `ph.rope`, `ph.rope_over` |
| `bars` (`_m1_06`) | `ph.energy_bars` |
| `wfit`, `lfit` | `ph.linear_fit(xs, ys, yerr)` (weighted with `yerr`, else not) |
| `conic`, `ellipse`, `position`, `sector` (`_m1_12`) | `ph.conic`, `ph.orbit`, `Orbit.at_time`, `ph.swept_area` |
| `vacuum_path` (`_m1_02`) | `ph.projectile` |

A picture or a model that only one chapter needs (a car, a rocket, the data of a paper) stays in the helper of the chapter.

## The output of a simulation

A simulation in `sims/<code>/<name>/` writes CSV and JSON into its `out/` folder (`sims/README.md`). `ph.read_table(path)` reads a CSV file with a header row into a map from the name of each column to its numbers; lines that start with `#` are comments. Find the file from the folder of the program, and check the numbers that the text gives:

```python
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "orbit", "out")

drift = ph.read_table(os.path.join(OUT, "drift.csv"))
lo, hi = 1e9 * drift["de_min"], 1e9 * drift["de_max"]
ph.plot_frame(b, 0, 1000, -1, 11, x="", y=r"10^{9}\,\Delta E/|E_0|", xticks=[0, 250, 500, 750, 1000])
b.region(list(zip(drift["orbit"], hi)) + list(zip(drift["orbit"][::-1], lo[::-1])), k=0.75)
```

![One orbit of the two bodies, and the energy error of velocity Verlet in each of 1000 orbits](../figs/Z0/z0-orbit-drift.svg)

Program: `figs/Z0/z0-orbit-drift.py`, which reads the output of `sims/M1/orbit`. The cache of the figures follows the program and its helpers, not the data: after a new run of the simulation, draw the figure again with `phb figs --volume <code> --force` and commit the output and the picture together.

## The labels in Vietnamese

A program keeps its English labels. The Vietnamese labels of `figs/<code>/<name>.py` are in `i18n/vi/figs/<code>/<name>.yaml`, which maps each English label to its translation. Take the terms from `i18n/vi/glossary.yaml`.

```yaml
# The labels of figs/Z0/z0-free-body.py in Vietnamese.
(a)~at rest: (a)~đứng yên
(b)~pulled: (b)~bị kéo
(c)~hanging: (c)~treo
```

Write each label as `phb check --lang vi` prints it in I006, with its math as it is. `phb figs --volume M1 --lang vi` draws each figure that has a sidecar again with the translations and writes `figs/M1/<name>.vi.svg` beside the English picture. The Vietnamese PDF and web pages use this picture when there is one.

In the Vietnamese picture the decimal point of each number in a label becomes a decimal comma: `0.5` becomes 0,5 and `k = 25.0` becomes k = 25,0. The coordinates of the drawing do not change. A figure with numbers but no words needs a sidecar too, so that it gets the commas; a file with only its comment line is enough.
