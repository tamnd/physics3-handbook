---
title: Equipotentials and the gradient
---

A map of a mountain shows [contour lines]{.idx key="contour line"}, each at one height. Where the lines are close together the slope is steep, and water runs downhill across them at a right angle. A map of the potential works in the same way. In this section we draw such maps and read the field from them.

## Equipotentials

A surface on which the potential has one value is an **equipotential** surface. In a drawing in a plane we see the lines where the equipotential surfaces cut the plane, and we call these lines equipotentials too. We usually draw them at equal steps of $V$, as a map has contour lines at equal steps of height.

Move a charge $q$ by a small step $\mathrm{d}\mathbf{l}$ along an equipotential. Its potential does not change, so the field does no work on it: $q\mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0$. If $\mathbf{E} \neq \mathbf{0}$, the step is at a right angle to $\mathbf{E}$. So:

- The field is perpendicular to the equipotentials at every point.
- The field points from high potential to low potential, by @eq:pot-difference.
- Where the equipotentials at equal steps of $V$ are close together, the field is strong.

The field lines of Chapter 2 and the equipotentials therefore make a net of curves that cross at right angles. For a point charge, @eq:pot-point says that $V$ is constant where $r$ is constant: the equipotentials are spheres round the charge, and the field lines are the radial lines, @fig:pot-eq-point. Equal steps of $V$ give circles that crowd together near the charge, where the field is strong.

::: figure fig:pot-eq-point {fig=e1-04-eq-point width=0.8}
The equipotentials (dashed) and the field lines (solid) of a positive point charge. The equipotentials are drawn at $V = 1, 2, 3, 4, 5$ and 6 in units of $kq/r_0$, at the radii $r_0, r_0/2, r_0/3, \dots$. They crowd together near the charge.
:::

For two or more charges the equipotentials follow from @eq:pot-superposition, which a computer can evaluate on a fine grid and then join the points of equal $V$. @fig:pot-eq-dipole shows a dipole, and @fig:pot-eq-pair two equal positive charges and a pair $+2q$, $-q$.

::: figure fig:pot-eq-dipole {fig=e1-04-eq-dipole width=1}
The equipotentials (dashed) and the field lines (solid) of a dipole, computed from @eq:pot-superposition and from Coulomb's law. The equipotentials near each charge are almost circles. The plane midway between the charges is the equipotential $V = 0$, and the field crosses it at a right angle.
:::

::: figure fig:pot-eq-pair {fig=e1-04-eq-pair width=1 interactive=equipotential-pair}
(a) Two equal positive charges. Midway between them the field is zero, and the equipotential through that point crosses itself in the shape of an X. (b) Charges $+2q$ and $-q$. A closed equipotential, $V = 0$, surrounds $-q$. Far away the equipotentials become circles round the pair, as for one charge $+q$.
:::

Two [parallel plates]{.idx} with charges $+Q$ and $-Q$ make a simple and useful field, @fig:pot-eq-plates. Between the plates the equipotentials are planes parallel to the plates, at equal distances for equal steps of $V$, so the field there is uniform. Near the edges the equipotentials bulge out, and outside the plates the field is weak.

::: figure fig:pot-eq-plates {fig=e1-04-eq-plates width=1}
A cut through two long parallel plates with equal and opposite charges, computed from the potentials of many thin strips of charge. Between the plates the equipotentials (dashed) are straight and evenly spaced, and the field lines (solid) are straight: the field is uniform. At the edges the lines bow out, and a small part of the field leaks outside.
:::

## The field from the potential

The potential and the field carry the same information. @eq:pot-difference gives $V$ from $\mathbf{E}$. To go the other way, take a small step $\mathrm{d}\mathbf{l}$. By @eq:pot-difference the potential changes by
$$ \mathrm{d}V = -\mathbf{E}\cdot\mathrm{d}\mathbf{l} = -(E_x\,\mathrm{d}x + E_y\,\mathrm{d}y + E_z\,\mathrm{d}z) . $$
A step along the $x$ axis gives $E_x = -\partial V/\partial x$, and in the same way for $y$ and $z$. With the gradient of math3:N2, Chapter 4,
$$ \mathbf{E} = -\nabla V = -\left(\frac{\partial V}{\partial x}, \frac{\partial V}{\partial y}, \frac{\partial V}{\partial z}\right) . $$ {#eq:pot-gradient}
The gradient $\nabla V$ is the **potential gradient**. It points in the direction in which $V$ rises fastest, and its size is the rate of that rise. So the field points straight downhill on the map of $V$, and its size is the steepness of the slope. In one dimension, $E_x = -\mathrm{d}V/\mathrm{d}x$: the field is minus the slope of the graph of $V$.

@fig:pot-hill shows this on a map. The equipotentials are the contour lines of the hill $V(x, y)$. @fig:pot-gradient reads the field at one point $P$ of the map of a dipole, from the step $\Delta V$ between two lines and the distance $\Delta s$ between them.

::: figure fig:pot-hill {fig=e1-04-hill width=1}
(a) A hill as a contour map, with the arrows of $-\nabla h$, the direction in which water runs. (b) The potential of the charges $+q$ and $-q$ as a contour map in the same style, with the arrows of $\mathbf{E} = -\nabla V$ on a grid. The arrows cross the contour lines at right angles and are long where the lines crowd together.
:::

::: figure fig:pot-gradient {fig=e1-04-gradient width=0.8 interactive=gradient-drag}
The potential of a dipole as a contour map. At the point $P$, the arrow $-\nabla V$ is the field. It is perpendicular to the contour line through $P$, and its length is $\Delta V/\Delta s$, the step of $V$ between two contour lines divided by the distance $\Delta s$ between them.
:::

::: derivation der:pot-point-field (The field of a point charge from its potential)
Take $V = kq/r$ with $r = \sqrt{x^2 + y^2 + z^2}$. By the chain rule,
$$ \frac{\partial}{\partial x}\frac{1}{r} = -\frac{1}{r^2}\frac{\partial r}{\partial x} = -\frac{1}{r^2}\frac{x}{r} = -\frac{x}{r^3} , $$
and in the same way for $y$ and $z$. So $\nabla(1/r) = -\mathbf{r}/r^3$, and
$$ \mathbf{E} = -\nabla\frac{kq}{r} = \frac{kq\,\mathbf{r}}{r^3} = \frac{kq}{r^2}\,\hat{\mathbf{r}} , $$
the field of a point charge of @eq:efl-point.
:::

::: lean der:pot-point-field
Lean checks this derivation at each point with $x^2 + y^2 + z^2 > 0$. With $r = \sqrt{x^2 + y^2 + z^2}$, it shows that $kq/r$ has the partial derivatives $-kqx/r^3$, $-kqy/r^3$ and $-kqz/r^3$, so $-\nabla(kq/r) = kq\mathbf{r}/r^3$. It also shows that $kqx/r^3 = (kq/r^2)(x/r)$, which is the $x$ part of $(kq/r^2)\hat{\mathbf{r}}$.
:::

Three facts about $\mathbf{E} = -\nabla V$ are useful:

- Where $V$ is zero, $\mathbf{E}$ need not be zero. Midway between $+q$ and $-q$, $V = 0$, but $V$ falls steeply from $+q$ to $-q$ there, so the field is strong. This answers the second question of the Predict list.
- Where $\mathbf{E}$ is zero, $V$ need not be zero. Midway between two equal charges $+q$ at the distance $d$, $\mathbf{E} = \mathbf{0}$, but $V = 2kq/(d/2) = 4kq/d$.
- Inside a region where $V$ is constant, $\mathbf{E} = \mathbf{0}$.

## Uniform fields

Between two large parallel plates at the distance $d$, with the potential difference $\Delta V$ between them, the field is uniform (@def:efl-uniform-field). Take $x$ from the positive plate toward the negative one. Then $V$ falls along a straight line, $\mathrm{d}V/\mathrm{d}x = -\Delta V/d$, and
$$ E = \frac{\Delta V}{d} . $$ {#eq:pot-uniform}
The field points from the positive plate to the negative plate, @fig:pot-uniform-field.

::: example ex:pot-uniform (The field between two plates)
Two metal plates $\qty{1.0}{cm}$ apart are joined to the terminals of a $\qty{9.0}{V}$ battery. What is the field between them? What work does the field do on an electron that crosses from the negative plate to the positive plate?

By @eq:pot-uniform, $E = \qty{9.0}{V}/\qty{0.010}{m} = \qty{900}{V/m}$, from the positive plate toward the negative plate. The force on the electron, $-e\mathbf{E}$, points toward the positive plate, along its motion. The field does the positive work $W = -\Delta U = -(-e)(\qty{9.0}{V}) = \qty{9.0}{eV} = \qty{1.44e-18}{J}$ on the electron. This result does not depend on the distance between the plates.
:::

::: figure fig:pot-uniform-field {fig=e1-04-uniform-field width=1}
(a) Two plates \qty{1.0}{cm} apart joined to a \qty{9.0}{V} battery. The equipotentials (dashed) are planes at steps of \qty{1.5}{V}, and the field (arrows) points from the positive plate to the negative one. (b) The potential falls along a straight line from \qty{9.0}{V} to 0, with the slope $-\qty{900}{V/m}$. (c) The field $E_x = -\mathrm{d}V/\mathrm{d}x = \qty{900}{V/m}$ is the same at every point between the plates.
:::

::: example ex:pot-saddle (A field from a given potential)
Take two positive charges on the $x$ axis and two negative charges on the $y$ axis, all at the same distance from the centre. Near the centre the potential is close to $V = a(x^2 - y^2)$ with $a = \qty{200}{V/m^2}$. Find the field at the point $(\qty{0.10}{m}, \qty{0.20}{m})$.

By @eq:pot-gradient,
$$ E_x = -\frac{\partial V}{\partial x} = -2ax , \qquad E_y = -\frac{\partial V}{\partial y} = 2ay . $$
At the point, $E_x = -2 \times \qty{200}{V/m^2} \times \qty{0.10}{m} = \qty{-40}{V/m}$ and $E_y = \qty{80}{V/m}$, and the size of the field is $\sqrt{40^2 + 80^2}\ \mathrm{V/m} = \qty{89}{V/m}$. The field points away from the positive charges on the $x$ axis and toward the negative charges on the $y$ axis, as it should. The equipotentials are the hyperbolas $x^2 - y^2 = \text{constant}$, @fig:pot-saddle. The surface of $V$ has the shape of a saddle: the centre is a minimum along $x$ and a maximum along $y$, so a charge at the centre is not held in stable rest. Later in this chapter we show that the same is true of every potential in a region with no charge.
:::

::: figure fig:pot-saddle {fig=e1-04-saddle width=0.8}
The equipotentials of $V = a(x^2 - y^2)$ (dashed hyperbolas) and the field $\mathbf{E} = -\nabla V$ (arrows) near the centre of four charges, positive on the $x$ axis and negative on the $y$ axis. The point marks $(0.10, 0.20)$ m of @ex:pot-saddle.
:::

::: check chk:pot-equipotentials
1. Two equipotentials, at $\qty{20}{V}$ and $\qty{22}{V}$, are $\qty{4.0}{mm}$ apart near a point. Estimate the size of the field there, and say which way it points.
2. Can two equipotentials with different values cross? Why?
3. The potential along a line is $V(x) = \qty{5.0}{V/m^2} \times x^2$. Find $E_x$ at $x = \qty{2.0}{m}$.
:::
