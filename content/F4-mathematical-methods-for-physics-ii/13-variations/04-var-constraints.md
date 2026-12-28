---
title: Constraints
---

A chain \qty{2.0}{m} long hangs from two nails \qty{1.5}{m} apart. It settles where its potential energy is least, but not among all curves between the nails. A longer curve could hang lower and have less energy, but the chain cannot take it, because its length is fixed. The chain makes one functional stationary while a second functional keeps a fixed value. This section shows how to handle that, first for ordinary functions and then for functionals.

## Multipliers for functions

A drink can holds \qty{330}{mL}. Which radius $r$ and height $h$ use the least metal? The area of metal is $A = 2\pi r^2 + 2\pi rh$, and the volume $V = \pi r^2 h$ must stay at \qty{330}{cm^3}.

Picture the plane of $r$ and $h$ (@fig:var-multiplier). The cans of the right volume lie on one curve, $V(r, h) = \qty{330}{cm^3}$. The contours of $A$ cross the plane. Walk along the volume curve: where a contour of $A$ crosses it, a step along the curve changes $A$, so that point is not the best. At the best point the contour of $A$ only touches the curve. Two curves that touch have parallel normals, and the normals are the gradients. So there is one number $\lambda$ with

$$ \nabla A = \lambda\,\nabla V , \qquad V(r, h) = V_0 . $$ {#eq:var-multiplier-function}

The number $\lambda$ is the *Lagrange multiplier*. There are three equations for the three unknowns $r$, $h$ and $\lambda$. For the can the parts of the gradient give $4\pi r + 2\pi h = 2\pi\lambda rh$ and $2\pi r = \lambda\pi r^2$. The second says $\lambda = 2/r$, and then the first says $h = 2r$. The best can is as tall as it is wide.

::: figure fig:var-multiplier {fig=f4-13-multiplier width=0.8}
The best drink can. The contours of the area of metal $A$, in \unit{cm^2}, in the plane of the radius $r$ and the height $h$. The curve marks the cans that hold \qty{330}{cm^3}. A contour touches it at $r = \qty{3.74}{cm}$, $h = \qty{7.49}{cm}$, where the area is \qty{264}{cm^2}; there the two gradients are parallel (arrows). The axes have different scales, so the arrows are drawn at right angles to the curves on the page, and only their common direction counts. The dot at $r = \qty{3.3}{cm}$ is a can of the usual width.
:::

With $V = \qty{330}{cm^3}$, $2\pi r^3 = V$ gives $r = \qty{3.74}{cm}$, $h = \qty{7.49}{cm}$ and $A = 6\pi r^2 = \qty{264}{cm^2}$. A can of the usual radius, \qty{3.3}{cm}, must be \qty{9.65}{cm} tall to hold as much, and needs \qty{268}{cm^2}, only $1.5$ percent more. Near the best point the area changes only to second order, as near any stationary point. Real cans are taller still, because their ends are made of thicker metal than their walls.

The multiplier has a meaning of its own. Let the volume grow by $\mathrm{d}V$. The best area grows by $\mathrm{d}A = \nabla A\cdot\mathrm{d}\mathbf{r} = \lambda\,\nabla V\cdot\mathrm{d}\mathbf{r} = \lambda\,\mathrm{d}V$, so $\lambda$ is the rate at which the best value changes with the constraint. For the can, $\lambda = 2/r = \qty{0.53}{cm^{-1}}$: each extra millilitre costs \qty{0.53}{cm^2} of metal. The proof that @eq:var-multiplier-function holds whenever $\nabla V \neq 0$ belongs to Math 3.0 (math3:N2).

## Multipliers for functionals

Now let a functional $J[y] = \int F(x, y, y')\,\mathrm{d}x$ be stationary among the paths that give a second functional a fixed value, $K[y] = \int G(x, y, y')\,\mathrm{d}x = K_0$. A single change $\varepsilon\eta$ will not do, since it would usually change $K$. Use two changes at once:

$$ y_{\varepsilon} = y + \varepsilon_1\eta_1 + \varepsilon_2\eta_2 , $$

both $\eta$ zero at the ends. Then $J$ and $K$ become ordinary functions of $\varepsilon_1$ and $\varepsilon_2$, and the path $y$ is the best point at $\varepsilon_1 = \varepsilon_2 = 0$ on the curve $K = K_0$. The rule for functions gives one number $\lambda$ with $\partial J/\partial\varepsilon_i = \lambda\,\partial K/\partial\varepsilon_i$ for $i = 1, 2$. By @eq:var-first-variation each derivative is an integral against $\eta_i$:

$$ \int \Bigl[\Bigl(\frac{\partial F}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'}\Bigr) - \lambda\Bigl(\frac{\partial G}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial G}{\partial y'}\Bigr)\Bigr]\,\eta_i\,\mathrm{d}x = 0 . $$

Keep $\eta_2$ fixed, one change that does alter $K$. Then $\lambda$ is fixed by $\eta_2$, and the equation for $i = 1$ holds for every $\eta_1$. The bracket must vanish at every $x$, as in @sec:var-euler-lagrange. This is the Euler-Lagrange equation of $F - \lambda G$:

$$ J - \lambda K \ \text{is stationary, with} \ K[y] = K_0 . $$ {#eq:var-multiplier}

For a constraint on a whole integral, $\lambda$ is one number for the whole path, not a function of $x$. The steps fail only if every change leaves $K$ unchanged at first order, that is, if $y$ is itself a stationary path of $K$. A chain pulled straight between its nails is such a case: the straight line is the shortest path, and no bend changes its length to first order.

## The hanging chain

Let the chain have mass $\mu$ per length and hang at the height $z(x)$, with $x$ from the middle. Its potential energy is @eq:var-chain-energy, and its length is $\int\sqrt{1 + z'^2}\,\mathrm{d}x = \ell$. By @eq:var-multiplier,

$$ F - \lambda G = (\mu g z - \lambda)\sqrt{1 + z'^2} = \mu g\,Z\sqrt{1 + Z'^2} , \qquad Z = z - \frac{\lambda}{\mu g} . $$

The multiplier only shifts the level from which the height is measured. The integrand has no $x$, so the shortcut @eq:var-first-integral-x gives $Z\sqrt{1 + Z'^2} - Z Z'^2/\sqrt{1 + Z'^2} = Z/\sqrt{1 + Z'^2} = a$, a constant. Then $Z' = \sqrt{Z^2/a^2 - 1}$, and the chain is the curve of the fourth question of @chk:var-ready,

$$ Z = a\cosh\frac{x}{a} , $$ {#eq:var-catenary}

a *catenary*, from the Latin for chain. The constant $a$ is the radius of curvature at the lowest point. The length and the nails fix $a$; then $\lambda$ follows from the height of the nails. What $a$ and $\lambda$ mean for the tension in the chain is told in M3, Chapter 3.

::: example ex:var-chain (A chain between two nails)
*Problem.* A chain \qty{2.0}{m} long hangs from two nails at the same height, \qty{1.5}{m} apart. Find the constant $a$, the sag and the angle of the chain at the nails. Compare with a parabola of the same length.

*Estimate.* If the chain were two straight pieces, each \qty{1.0}{m} long over \qty{0.75}{m}, it would sag $\sqrt{1.0^2 - 0.75^2} = \qty{0.66}{m}$. A curve of the same length sags less.

*Solution.* The length of @eq:var-catenary from $x = -0.75$ to $0.75$ in metres is $2a\sinh(0.75/a) = 2.0$. Put $u = 0.75/a$: the equation becomes $\sinh u = \tfrac43 u$, with no closed solution. The left side is smaller at $u = 1$ ($1.175 < 1.333$) and larger at $u = 2$ ($3.63 > 2.67$). Halving the interval gives $u = 1.3512$, so $a = \qty{0.555}{m}$. The sag is

$$ a\cosh u - a = 0.555\times(2.063 - 1)\ \unit{m} = \qty{0.589}{m} . $$

The slope at a nail is $\sinh u = 1.802$, an angle of $61.0^\circ$ above the level. A parabola $z = kx^2$ of the same length needs $k = \qty{1.066}{m^{-1}}$, found by the same halving. It sags \qty{0.600}{m}, and leaves the nails at $58.0^\circ$.

*Check.* The sag \qty{0.589}{m} is less than the \qty{0.66}{m} of the straight pieces. Put the numbers back: $2\times 0.555\times\sinh 1.3512 = 2.000$. The parabola is wrong by \qty{1.1}{cm} at the middle and by $3^\circ$ at the nails, enough to see on a photograph.
:::

@fig:var-chain draws both. The parabola is flatter near the nails and sags lower in the middle. Galileo thought a hanging chain was nearly a parabola [@galileo1638], and for a shallow chain the two agree: for small $x/a$, $a\cosh(x/a) \approx a + x^2/(2a)$.

::: figure fig:var-chain {fig=f4-13-chain width=0.8 interactive=var-chain}
The chain of @ex:var-chain to scale. The catenary $a\cosh(x/a)$ with $a = \qty{0.555}{m}$ hangs between nails \qty{1.5}{m} apart and sags \qty{0.589}{m}. A parabola of the same length (dashed) sags \qty{0.600}{m}. In the moving figure, set the length of the chain, the distance between the nails and the height of one nail.
:::

## The isoperimetric problem

Tie a loop of thread \qty{20}{cm} long, lay it on a soap film in a wire frame, and break the film inside the loop with a dry pin. The film outside pulls the thread outward on every side, and the loop springs into a circle. The film shrinks to the least area it can, so the hole inside the loop takes the largest area that a loop of that length can enclose. Which closed curve of a given length encloses the most area? That is the *isoperimetric problem*, from the Greek for equal perimeter.

Take a piece of the loop as a graph $y(x)$, with the hole below it. The area under the piece is $\int y\,\mathrm{d}x$, and its length is $\int\sqrt{1 + y'^2}\,\mathrm{d}x$. By @eq:var-multiplier, make $\int(y - \lambda\sqrt{1 + y'^2})\,\mathrm{d}x$ stationary. Here $\partial F/\partial y = 1$ and $\partial F/\partial y' = -\lambda y'/\sqrt{1 + y'^2}$, so the Euler-Lagrange equation is

$$ 1 + \lambda\,\frac{\mathrm{d}}{\mathrm{d}x}\frac{y'}{\sqrt{1 + y'^2}} = 1 + \lambda\,\frac{y''}{(1 + y'^2)^{3/2}} = 0 . $$

The fraction $y''/(1 + y'^2)^{3/2}$ is the curvature of the graph. The equation says that it equals $-1/\lambda$ at every point: each piece of the loop bends like a circle of radius $\lambda$. A closed curve that bends the same amount everywhere is a circle. The loop of \qty{20}{cm} has the radius $r = \qty{20}{cm}/2\pi = \qty{3.18}{cm}$ and encloses $\pi r^2 = \qty{31.8}{cm^2}$. A square loop of the same thread would enclose \qty{25}{cm^2}.

The multiplier is again the rate at which the best value changes with the constraint. For a circle $A = \ell^2/4\pi$, so $\mathrm{d}A/\mathrm{d}\ell = \ell/2\pi = r = \lambda$, the radius. The film gives this rate a force. A soap film has two surfaces, each with the surface tension $\gamma$, so the energy of the film is $2\gamma$ times its area. Lengthening the thread by $\mathrm{d}\ell$ removes $\lambda\,\mathrm{d}\ell$ of film and frees the energy $2\gamma\lambda\,\mathrm{d}\ell$. That is the work of the tension in the thread, so the tension is $2\gamma\lambda = 2\gamma r$. With $\gamma = \qty{0.025}{N/m}$ for soapy water, the loop pulls with $2\times\qty{0.025}{N/m}\times\qty{0.0318}{m} = \qty{1.6}{mN}$ (@fig:var-loop).

::: figure fig:var-loop {fig=f4-13-loop width=1}
A loop of thread on a soap film. (a) Before the film inside is broken the loop lies slack. (b) After, the film outside pulls it into a circle of radius \qty{3.18}{cm}, the largest area for its \qty{20}{cm} length. The arrows mark the pull of the film, $2\gamma$ on each unit of length. (c) The areas a \qty{20}{cm} loop encloses as a square, a regular hexagon and a circle.
:::

::: check chk:var-constraints
1. With a multiplier, find the point of the line $x + 2y = 5$ nearest the origin. Show that $\lambda$ is the rate at which the least $x^2 + y^2$ changes with the $5$.
2. Show that $Z = a\cosh(x/a)$ satisfies $Z/\sqrt{1 + Z'^2} = a$.
3. Why is the multiplier of the chain one number and not a function of $x$?
:::
