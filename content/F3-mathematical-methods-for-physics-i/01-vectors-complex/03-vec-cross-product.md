---
title: The cross product
---

A spanner turns a nut best when you push at a right angle to the handle, at its end. Push along the handle, toward the nut, and nothing turns. The turning effect of a force about a point is its torque. For a force $\mathbf{F}$ that acts at the position $\mathbf{r}$ from the nut, at the angle $\theta$ to the handle, the size of the torque is
$$ \tau = rF\sin\theta . $$ {#eq:vec-torque-size}
Only the part $F\sin\theta$ at a right angle to the handle turns the nut (@fig:vec-spanner). A torque also has a direction: it turns the nut one way or the other, about the axis of the nut. The rule that makes a vector of this kind from two vectors is the cross product.

::: figure fig:vec-spanner {fig=f3-01-spanner width=1}
A pull of \qty{40}{N} on a spanner \qty{0.25}{m} long, at $90^\circ$, $60^\circ$ and $30^\circ$ to the handle. The thin arrow is the part $F\sin\theta$ at a right angle to the handle. The torque, out of the page, is 10.0, 8.66 and \qty{5.00}{N m}.
:::

## The definition

The cross product of $\mathbf{a}$ and $\mathbf{b}$ is the vector $\mathbf{a} \times \mathbf{b}$ with these two properties:

- its length is $\lvert \mathbf{a} \times \mathbf{b} \rvert = ab\sin\theta$, where $\theta$ is the angle between the two arrows, from $0^\circ$ to $180^\circ$;
- it is at a right angle to both $\mathbf{a}$ and $\mathbf{b}$, on the side that the right-hand rule gives.

The **right-hand rule** fixes the direction of a cross product: point the fingers of your right hand along $\mathbf{a}$ and curl them toward $\mathbf{b}$ through the smaller angle; your thumb then points along $\mathbf{a} \times \mathbf{b}$ (@fig:vec-right-hand). The same rule, with the hand held the other way, says: curl the fingers in the direction of a turn, and the thumb points along the axis of the turn. A left hand gives the opposite direction, so the rule must name the hand. The axes $x$, $y$ and $z$ of this book obey the same rule: curl the fingers from $x$ to $y$, and the thumb points along $z$. Axes of this kind are a right-handed set.

::: figure fig:vec-right-hand {fig=f3-01-right-hand width=0.9}
The right-hand rule. (a) The fingers point along $\mathbf{a}$ and curl toward $\mathbf{b}$; the thumb gives $\mathbf{a} \times \mathbf{b}$. (b) The axes of a right-handed set: $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$.
:::

The torque of a force about a point is the cross product
$$ \boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} , $$ {#eq:vec-torque}
with $\mathbf{r}$ from the point to the place where the force acts. Its length is @eq:vec-torque-size. Its direction is the axis about which the force turns the body, with the turn counterclockwise when the axis points at you. A spanner in the plane of the page that turns counterclockwise has its torque out of the page.

The length $ab\sin\theta$ has a picture. Draw $\mathbf{a}$ and $\mathbf{b}$ from one point, and complete the parallelogram. Its base is $a$ and its height is $b\sin\theta$, so its area is $ab\sin\theta$ (@fig:vec-cross-parallelogram). The cross product is a vector at a right angle to the parallelogram, with the area as its length. Physicists use this to give a flat surface a direction: the area vector, which E1 uses for the flux of a field.

::: figure fig:vec-cross-parallelogram {fig=f3-01-cross-parallelogram width=0.85 interactive=cross-drag}
The vectors $\mathbf{a}$ and $\mathbf{b}$ in the $xy$ plane and their parallelogram. The cross product $\mathbf{a} \times \mathbf{b}$ points along $z$, at a right angle to both, and its length is the area of the parallelogram. $\mathbf{b} \times \mathbf{a}$ has the same length and points the other way.
:::

## Rules of the cross product

Three rules follow from the definition. They are not the rules of products of numbers, and each one has a physical meaning.

1. *The order matters.* $\mathbf{b} \times \mathbf{a} = -\,\mathbf{a} \times \mathbf{b}$: curl from $\mathbf{b}$ to $\mathbf{a}$, and the thumb turns over.
2. *Parallel vectors give zero.* $\mathbf{a} \times \mathbf{a} = \mathbf{0}$, because $\sin 0^\circ = 0$. A force along the handle of a spanner, toward the nut or away from it, gives no torque.
3. *The product spreads over a sum.* $\mathbf{a} \times (\mathbf{b} + \mathbf{c}) = \mathbf{a} \times \mathbf{b} + \mathbf{a} \times \mathbf{c}$. So the torque of the sum of two forces at one point is the sum of their torques.

The proof of rule 3 is in math3:A1, Chapter 1. The cross product has no rule of grouping: $(\mathbf{a} \times \mathbf{b}) \times \mathbf{c}$ is in general not $\mathbf{a} \times (\mathbf{b} \times \mathbf{c})$. Try it with $\hat{\mathbf{x}}$, $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$.

## The cross product from components

The rules give the products of the unit vectors. Each one with itself gives zero. The others follow from $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$ by the cycle $x \to y \to z \to x$:
$$ \hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}} , \qquad \hat{\mathbf{y}} \times \hat{\mathbf{z}} = \hat{\mathbf{x}} , \qquad \hat{\mathbf{z}} \times \hat{\mathbf{x}} = \hat{\mathbf{y}} , $$ {#eq:vec-unit-cross}
and each product in the other order has the minus sign. Spread $\mathbf{a} \times \mathbf{b}$ over the nine pairs of terms. The three pairs of equal unit vectors give zero, and the other six give
$$ \mathbf{a} \times \mathbf{b} = (a_y b_z - a_z b_y)\,\hat{\mathbf{x}} + (a_z b_x - a_x b_z)\,\hat{\mathbf{y}} + (a_x b_y - a_y b_x)\,\hat{\mathbf{z}} . $$ {#eq:vec-cross-components}
The pattern helps you to remember it. The $x$ component uses only $y$ and $z$, in the order $y z$ minus $z y$; the next components follow by the cycle. Check the result with two dot products: $\mathbf{a} \cdot (\mathbf{a} \times \mathbf{b})$ and $\mathbf{b} \cdot (\mathbf{a} \times \mathbf{b})$ must both be zero.

For two vectors in the $xy$ plane, $a_z = b_z = 0$, and only the $z$ component is left: $\mathbf{a} \times \mathbf{b} = (a_x b_y - a_y b_x)\,\hat{\mathbf{z}}$. The sign says the direction of the turn from $\mathbf{a}$ to $\mathbf{b}$: positive for counterclockwise, negative for clockwise.

::: example ex:vec-spanner (The torque on a spanner)
A spanner \qty{0.25}{m} long points along $+x$ from the nut. You pull its end with \qty{40}{N} in the $xy$ plane, at $90^\circ$, $60^\circ$ and $30^\circ$ to the handle, counterclockwise from it. Find the torque each time.

*Estimate.* At a right angle the torque is $rF = (\qty{0.25}{m})(\qty{40}{N}) = \qty{10}{N m}$. A smaller angle gives less.

*Components.* $\mathbf{r} = (0.25,\ 0,\ 0)\ \mathrm{m}$ and $\mathbf{F} = (40\cos\theta,\ 40\sin\theta,\ 0)\ \mathrm{N}$. By @eq:vec-cross-components, only the $z$ component is left:
$$ \tau_z = r_x F_y - r_y F_x = (\qty{0.25}{m})(\qty{40}{N})\sin\theta = (\qty{10}{N m})\sin\theta . $$
This gives $\tau_z = \qty{10.0}{N m}$ at $90^\circ$, \qty{8.66}{N m} at $60^\circ$ and \qty{5.00}{N m} at $30^\circ$.

*Check.* The result is @eq:vec-torque-size. The torque is along $+z$, out of the page, and the pull turns the spanner counterclockwise, as the right-hand rule says. A pull at $30^\circ$ gives half the torque of a pull at $90^\circ$, because $\sin 30^\circ = \tfrac12$. The unit is $\mathrm{N\,m}$, the same as for work, but a torque is not an energy: it is a vector, and work is a number.
:::

## Other cross products of physics

The cross product turns up wherever a quantity depends on a turn or on a direction at a right angle. The angular momentum of a body about a point is $\mathbf{L} = \mathbf{r} \times \mathbf{p}$, with the momentum $\mathbf{p} = m\mathbf{v}$; @sec:vec-three-dimensions computes it for the Earth. The velocity of a point of a turning body is $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$. The magnetic force on a charge $q$ that moves with the velocity $\mathbf{v}$ in a magnetic field $\mathbf{B}$ is
$$ \mathbf{F} = q\,\mathbf{v} \times \mathbf{B} . $$ {#eq:vec-magnetic-force}
This force is at a right angle to the velocity at every instant. So it does no work, by @sec:vec-dot-product, and it changes only the direction of the motion. A charge that moves at a right angle to a uniform field goes round on a circle (@fig:vec-magnetic-force). E1, Chapter 7 uses this force for the motors, the mass spectrometers and the aurora; here it is an example of the rule.

::: figure fig:vec-magnetic-force {fig=f3-01-magnetic-force width=0.75}
A positive charge in a uniform magnetic field $\mathbf{B}$ into the page. At each point the force $q\,\mathbf{v} \times \mathbf{B}$ is at a right angle to the velocity and points to the centre of the circle. The charge goes round counterclockwise.
:::

::: check chk:vec-cross-product
1. Find $\mathbf{a} \times \mathbf{b}$ for $\mathbf{a} = (1,\ 2,\ 0)$ and $\mathbf{b} = (3,\ 1,\ 0)$. Is the turn from $\mathbf{a}$ to $\mathbf{b}$ clockwise or counterclockwise?
2. Find the area of the triangle with the corners $(0,\ 0,\ 0)$, $(2,\ 0,\ 0)$ and $(0,\ 3,\ 1)$, in metres.
3. A force of \qty{20}{N} along $-z$ acts at $\mathbf{r} = (0.50,\ 0,\ 0)\ \mathrm{m}$. Find the torque about the origin, and say about which axis it turns the body.
:::
