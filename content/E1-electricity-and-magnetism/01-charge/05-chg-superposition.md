---
title: Superposition
---

A charge rarely feels only one other charge. The balloon on the wall feels the charges of billions of molecules, and the drop of Millikan feels the charges on both plates. What is the force from many charges at once?

## The vector sum

Experiment gives a short answer. Each pair of charges acts as if the other charges were not there, and the force on a charge is the vector sum of the forces from each of the others.

::: law law:chg-superposition (Superposition of electric forces) {lean="none: an empirical law; the evidence is that the predictions of the vector sum agree with every measurement"}
The force on a charge $q$ from the charges $q_1, q_2, \dots, q_N$ is the vector sum of the forces that each of them exerts by itself:

$$
\mathbf{F} = \sum_{i=1}^{N} \mathbf{F}_i = \sum_{i=1}^{N} k \frac{q q_i}{r_i^2} \, \hat{\mathbf{r}}_i,
$$ {#eq:chg-superposition}

where $r_i$ is the distance from $q_i$ to $q$, and $\hat{\mathbf{r}}_i$ is the unit vector from $q_i$ to $q$.
:::

This is the **superposition principle**. It is a law of nature, not a rule of logic: there could be a world where the force between two charges changes when a third one is near. In our world it does not, to the precision of all experiments with ordinary charges. Because the force on $q$ is a sum of terms that are each proportional to one charge $q_i$, doubling every $q_i$ doubles the force, and the force is linear in the charges. @fig:chg-superposition adds two forces tip to tail.

::: figure fig:chg-superposition {fig=e1-01-superposition width=1 interactive=superposition-drag alt="Three charges: q1 positive at the lower left, q2 negative at the lower right, and the test charge q above them. On q, the force F1 from q1 points away from q1, and the force F2 from q2 points towards q2. F2 is also drawn again from the tip of F1, and the sum F runs from q to the tip of the second copy. A dashed parallelogram completes the picture."}
Superposition. The force $\mathbf{F}_1$ from the positive $q_1$ pushes $q$ away, and the force $\mathbf{F}_2$ from the negative $q_2$ pulls it. The net force $\mathbf{F}$ is their vector sum, tip to tail.
:::

To use @eq:chg-superposition, follow four steps. Draw the charges and pick axes. Draw each force on $q$ as an arrow, with the direction from the signs. Compute the size of each force with @eq:chg-coulomb-magnitude. Then add the components. The examples below each follow these steps, with a vector diagram for each force.

::: example ex:chg-right-angle (Two forces at a right angle)
A charge $q_1 = +\qty{2.0}{µC}$ is at the origin. A charge $q_2 = \qty{-3.0}{µC}$ is at $x = \qty{0.30}{m}$ on the $x$ axis, and $q_3 = +\qty{5.0}{µC}$ is at $y = \qty{0.40}{m}$ on the $y$ axis. Find the force on $q_1$.

The charge $q_2$ has the opposite sign, so it pulls $q_1$ towards it, in the $+x$ direction. The charge $q_3$ has the same sign, so it pushes $q_1$ away, in the $-y$ direction, @fig:chg-right-angle. The sizes are

$$
F_2 = k\frac{|q_1 q_2|}{r^2} = \qty{8.99e9}{N m^2/C^2} \times \frac{(\qty{2.0e-6}{C})(\qty{3.0e-6}{C})}{(\qty{0.30}{m})^2} = \qty{0.60}{N},
$$

$$
F_3 = \qty{8.99e9}{N m^2/C^2} \times \frac{(\qty{2.0e-6}{C})(\qty{5.0e-6}{C})}{(\qty{0.40}{m})^2} = \qty{0.56}{N}.
$$

<!-- phb:allow N001 the force is a vector in components, and phb reads only one number -->
So $\mathbf{F} = (\qty{0.60}{N}, -\qty{0.56}{N})$. Its size is $\sqrt{0.60^2 + 0.56^2} \ \mathrm{N} = \qty{0.82}{N}$, and it points $\arctan(0.56/0.60) = 43^\circ$ below the $+x$ axis.
:::

::: figure fig:chg-right-angle {fig=e1-01-right-angle width=1 alt="Axes with q1 at the origin, q2 negative on the x axis at 0.30 m and q3 positive on the y axis at 0.40 m. On q1, F2 of 0.60 N points along plus x and F3 of 0.56 N points along minus y. Their sum F of 0.82 N points 43 degrees below the x axis, with a dashed rectangle."}
The vector diagram of @ex:chg-right-angle. The two forces on $q_1$ are at a right angle, and their sum is the diagonal of the rectangle.
:::

## Equilibrium on a line

::: example ex:chg-line-equilibrium (The point of no force)
<!-- phb:allow N001 d is the name of the distance that the sentence gives, not a result -->
A charge $q_1 = +\qty{4.0}{µC}$ is at $x = 0$ and a charge $q_2 = +\qty{1.0}{µC}$ is at $x = d = \qty{0.30}{m}$. Where on the $x$ axis does a third charge $q$ feel no force?

Outside the two charges, both forces on $q$ point the same way, so they cannot cancel. Between them, the two forces point in opposite directions, @fig:chg-line-equilibrium. At a point $x$ between them, they cancel when

$$
k\frac{q q_1}{x^2} = k\frac{q q_2}{(d - x)^2}.
$$

The charge $q$ and the constant $k$ cancel, so the answer does not depend on the third charge. Take the square root of both sides: $\sqrt{q_1}\,(d - x) = \sqrt{q_2}\,x$, so

<!-- phb:allow U003 d is the distance between the charges, not a differential -->
$$
x = \frac{d}{1 + \sqrt{q_2/q_1}}.
$$ {#eq:chg-line-equilibrium}

Here $\sqrt{q_2/q_1} = 1/2$, and $x = (\qty{0.30}{m})/(3/2) = \qty{0.20}{m}$. The point is nearer to the smaller charge, as it must be: the weaker charge needs a shorter distance to match the stronger one.
:::

::: figure fig:chg-line-equilibrium {fig=e1-01-line-equilibrium width=1 alt="Upper panel: q1 of 4 microcoulombs at x equal 0 and q2 of 1 microcoulomb at x equal 0.30 m, with a small positive test charge at 0.20 m where two equal and opposite arrows meet. Lower panel: the x component of the force on a positive test charge of 1 microcoulomb against x from 0.03 to 0.27 m. The curve falls from large positive values, crosses zero at x equal 0.20 m, and goes to large negative values near q2."}
(a) The charges of @ex:chg-line-equilibrium and the point of no force. (b) The $x$ component of the force on a test charge of $\qty{1}{µC}$ between them. It crosses zero at $x = \qty{0.20}{m}$.
:::

Is the balance stable? For a positive $q$, move it a little towards $q_2$: the push of $q_2$ grows and the push of $q_1$ shrinks, so $q$ is pushed back. Along the line the balance is stable, as the falling curve of @fig:chg-line-equilibrium shows. But move $q$ a little off the line, and both pushes get a part away from the line: the balance is not stable in that direction.

## Symmetry

::: example ex:chg-square (Four charges on a square)
Four equal charges $q = +\qty{1.0}{µC}$ sit at the corners of a square with side $a = \qty{0.10}{m}$. Find the force on one of them.

Take the charge at the corner $(a, a)$, with the others at $(0, 0)$, $(a, 0)$ and $(0, a)$, @fig:chg-square. The two neighbours push along the sides, each with

<!-- phb:allow N001 k is the Coulomb constant of the section, 8.99e9 N m^2/C^2, and q and a have their values in the example statement -->
$$
F_\mathrm{s} = k\frac{q^2}{a^2} = \qty{0.899}{N}.
$$

<!-- phb:allow N001 k is the Coulomb constant of the section, 8.99e9 N m^2/C^2, and q and a have their values in the example statement -->
The charge across the diagonal is at distance $\sqrt{2}\,a$, and pushes along the diagonal with $F_\mathrm{d} = k q^2 / (2a^2) = \qty{0.449}{N}$. By symmetry the net force points along the diagonal, away from the centre. The two side forces each give $F_\mathrm{s}/\sqrt{2}$ along it, so

$$
F = \sqrt{2}\, F_\mathrm{s} + F_\mathrm{d} = \left( \sqrt{2} + \frac{1}{2} \right) k \frac{q^2}{a^2} = \qty{1.72}{N}.
$$
:::

::: figure fig:chg-square {fig=e1-01-square width=1 alt="A square with four positive charges at its corners. At the upper right corner, two arrows of 0.899 N point right and up along the sides, and an arrow of 0.449 N points along the diagonal away from the centre. The sum of 1.72 N points along the diagonal, outward."}
The forces on one corner of the square. By symmetry the sum lies along the diagonal.
:::

Symmetry saves work. Before you compute, ask which parts of the forces must cancel. In @ex:chg-square, the arrangement does not change when you reflect it in the diagonal through the corner, so the net force cannot point to either side of that diagonal.

::: example ex:chg-ring (A ring of charges)
$N \ge 2$ equal charges $q$ sit evenly on a ring of radius $R$ in the $xy$ plane, with its centre at the origin. A charge $Q$ is on the axis of the ring at height $z$. Find the force on $Q$.

Each ring charge is at distance $\sqrt{R^2 + z^2}$ from $Q$, so each pushes with the same size $k qQ/(R^2 + z^2)$, along the line from the ring charge to $Q$, @fig:chg-ring. Each force has a part along the axis and a part sideways, away from the axis. When $N$ is even, each ring charge has a partner on the other side of the ring, and their sideways parts cancel. When $N$ is odd, the sideways parts still add to zero, by the symmetry of a turn of the ring by $360^\circ/N$. The axial part of each force is its size times $z / \sqrt{R^2 + z^2}$. So

$$
F_z = N k \frac{qQ\,z}{(R^2 + z^2)^{3/2}}.
$$ {#eq:chg-ring}

At the centre, $z = 0$, the force is zero. Far away, for $z \gg R$, $F_z \approx k (Nq) Q / z^2$: from far, the ring acts like one point charge $Nq$. In between, the force has a largest value, which @exr:chg-ring-max finds.
:::

::: figure fig:chg-ring {fig=e1-01-ring width=1 alt="Left: a ring of eight positive charges seen at a slant, with a charge Q on the axis above the centre. The forces from two opposite ring charges are drawn, each split into an axial part and a sideways part; the sideways parts cancel. Right: the axial force on Q against z over R, from 0 to 4. It rises from zero, peaks at z equal R over the square root of 2, and falls; a dashed curve shows the point charge law, which it meets at large z."}
(a) A ring of charges and a charge $Q$ on its axis. The sideways parts of opposite forces cancel. (b) The axial force @eq:chg-ring in units of $kNqQ/R^2$, against $z/R$. The dashed curve is the force of one point charge $Nq$ at the centre.
:::

::: check chk:chg-superposition
1. In @ex:chg-right-angle, the charge $q_3$ is replaced by $\qty{-5.0}{µC}$. Which component of the force changes, and how?
2. In @ex:chg-line-equilibrium, both charges are made ten times larger. Where is the point of no force now?
3. In @ex:chg-square, what is the net force on a fifth charge at the centre of the square?
:::
