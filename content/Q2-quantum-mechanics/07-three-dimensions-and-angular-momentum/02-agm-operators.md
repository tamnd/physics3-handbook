---
title: Angular momentum as an operator
---

A carbon monoxide molecule drifts through empty space and turns. Nothing pushes it, so its angular momentum must stay as it is. In mechanics this was the arrow $\mathbf{L} = \mathbf{r} \times \mathbf{p}$ of @eq:angular-momentum, with three components that you could look up at any time (@fig:agm-arrow). What becomes of this arrow when $\mathbf{r}$ and $\mathbf{p}$ are operators? You will see that you can no longer have all of it.

## Three operators

Put the operators into the cross product, component by component:
$$ \hat{L}_x = \hat{y}\hat{p}_z - \hat{z}\hat{p}_y , \qquad \hat{L}_y = \hat{z}\hat{p}_x - \hat{x}\hat{p}_z , \qquad \hat{L}_z = \hat{x}\hat{p}_y - \hat{y}\hat{p}_x . $$ {#eq:agm-components}
You need to remember only one of them. Replace $x$ by $y$, $y$ by $z$ and $z$ by $x$, and you get the next one.

::: figure fig:agm-arrow {fig=q2-07-arrow width=1}
The angular momentum in mechanics. (a) A particle at $\mathbf{r}$ with the momentum $\mathbf{p}$ runs around a centre. The arrow $\mathbf{L}$ stands upright on the plane of the path. (b) The arrow has three components, one along each axis.
:::

In Chapter 6 the order of place and momentum made trouble. Here it does not. Each product has the place of one direction and the momentum of another one, and these commute (@sec:cmt-compatible). So @eq:agm-components has only one meaning, and all three operators are Hermitian.

The unit of an angular momentum is $\mathrm{J\,s}$. That is also the unit of $\hbar$. So for the first time nature gives us a ready measure for a quantity, with no mass and no length in it. A bicycle wheel that turns once in a second has about $\qty{1}{J.s}$, or $10^{34}\,\hbar$. An atom has a few.

Let the operator act on some functions. With the partial derivatives
$$ \hat{L}_z = -i\hbar\left(x\,\frac{\partial}{\partial y} - y\,\frac{\partial}{\partial x}\right) . $$ {#eq:agm-lz}

::: example ex:agm-three-functions (Which functions have a sharp $L_z$?)
Let $f(r)$ be any function of the distance $r = \sqrt{x^2 + y^2 + z^2}$ from the centre. Apply $\hat{L}_z$ to $f$, $zf$, $xf$ and $(x + iy)f$.

*The function $f(r)$.* Since $\partial r/\partial x = x/r$, the derivatives are $\partial f/\partial x = f'x/r$ and $\partial f/\partial y = f'y/r$. The bracket is $xyf'/r - yxf'/r = 0$. So $\hat{L}_z f = 0$. The value is sharp, and it is zero. By the product rule a factor $f(r)$ also passes through $\hat{L}_z$ untouched.

*The function $zf$.* There is no $x$ and no $y$ in the factor $z$. So $\hat{L}_z\,(zf) = 0$, sharp again.

*The function $xf$.* Now $\partial x/\partial x = 1$, and $\hat{L}_z\,(xf) = i\hbar\,yf$. This is not a number times $xf$. So $L_z$ is not sharp. In the same way $\hat{L}_z\,(yf) = -i\hbar\,xf$.

*The function $(x + iy)f$.* Add the last two results, the second one with the factor $i$:
$$ \hat{L}_z\,(x + iy)f = (i\hbar\,y + \hbar\,x)f = \hbar\,(x + iy)f . $$
The value is sharp, and it is $+\hbar$. With $x - iy$ you get $-\hbar$.

*Back to $xf$.* Since $x = \frac12(x + iy) + \frac12(x - iy)$, this state holds both values in equal parts. A measurement gives $+\hbar$ or $-\hbar$, each in half of all cases.
:::

## The components do not commute

Can $L_x$ and $L_y$ be sharp together? The commutator tells us. We only need the rule for products and $[\hat{z}, \hat{p}_z] = i\hbar$.

::: derivation der:agm-commutator (The commutator of two components)
Write out both operators:
$$ [\hat{L}_x, \hat{L}_y] = \bigl[\hat{y}\hat{p}_z - \hat{z}\hat{p}_y ,\; \hat{z}\hat{p}_x - \hat{x}\hat{p}_z\bigr] . $$
This makes four commutators. Go through them one by one.

*First with first.* In $[\hat{y}\hat{p}_z, \hat{z}\hat{p}_x]$ only $\hat{p}_z$ and $\hat{z}$ belong to the same direction. The others can move out, and $\hat{y}\,[\hat{p}_z, \hat{z}]\,\hat{p}_x = -i\hbar\,\hat{y}\hat{p}_x$ is left.

*First with second.* In $[\hat{y}\hat{p}_z, \hat{x}\hat{p}_z]$ everything commutes. It is zero. *Second with first.* $[\hat{z}\hat{p}_y, \hat{z}\hat{p}_x]$ is zero for the same reason.

*Second with second.* The two minus signs make a plus, and $[\hat{z}\hat{p}_y, \hat{x}\hat{p}_z] = \hat{x}\,[\hat{z}, \hat{p}_z]\,\hat{p}_y = i\hbar\,\hat{x}\hat{p}_y$.

The sum is $i\hbar\,(\hat{x}\hat{p}_y - \hat{y}\hat{p}_x)$, and the bracket is $\hat{L}_z$.
:::

The other two follow if you move the letters on by one place:
$$ [\hat{L}_x, \hat{L}_y] = i\hbar\,\hat{L}_z , \qquad [\hat{L}_y, \hat{L}_z] = i\hbar\,\hat{L}_x , \qquad [\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y . $$ {#eq:agm-algebra}
These three lines are the heart of the chapter. The whole next section uses nothing else.

::: example ex:agm-lz-lx (The last commutator in full)
Check $[\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y$ in another way.

*Pieces.* First take $\hat{L}_z$ with a place and with a momentum. In $[\hat{x}\hat{p}_y - \hat{y}\hat{p}_x, \hat{y}]$ only $\hat{p}_y$ and $\hat{y}$ meet:
$$ [\hat{L}_z, \hat{y}] = -i\hbar\,\hat{x} , \qquad [\hat{L}_z, \hat{x}] = i\hbar\,\hat{y} , \qquad [\hat{L}_z, \hat{z}] = 0 . $$ {#eq:agm-lz-place}
The momenta behave in the same way: $[\hat{L}_z, \hat{p}_y] = -i\hbar\,\hat{p}_x$, $[\hat{L}_z, \hat{p}_x] = i\hbar\,\hat{p}_y$ and $[\hat{L}_z, \hat{p}_z] = 0$.

*Together.* In $\hat{L}_x = \hat{y}\hat{p}_z - \hat{z}\hat{p}_y$ the operator $\hat{L}_z$ meets $\hat{y}$ in the first product and $\hat{p}_y$ in the second one:
$$ [\hat{L}_z, \hat{L}_x] = -i\hbar\,\hat{x}\hat{p}_z + i\hbar\,\hat{z}\hat{p}_x = i\hbar\,(\hat{z}\hat{p}_x - \hat{x}\hat{p}_z) = i\hbar\,\hat{L}_y . $$
:::

## The reason: two small turns

In Section 1 of Chapter 6 you turned a book and tipped it, and the order mattered (@fig:cmt-book). This is the same fact as @eq:agm-algebra, and here is why.

The momentum was the operator of a small move (@eq:cmt-small-move). The angular momentum is the operator of a small turn. Turn a wave function by the small angle $\varepsilon$ about the axis $z$. The value at $(x, y)$ is now the one that stood at $(x + \varepsilon y,\; y - \varepsilon x)$ before. For a small $\varepsilon$ the derivatives tell us the change:
$$ \psi_\mathrm{new} = \psi + \varepsilon\left(y\,\frac{\partial\psi}{\partial x} - x\,\frac{\partial\psi}{\partial y}\right) = \left(1 - \frac{i\varepsilon}{\hbar}\hat{L}_z\right)\psi . $$ {#eq:agm-small-turn}

Now make two small turns by the same angle, one about $x$ and one about $y$, in both orders. When you subtract the two results, the ones and the single turns drop out. What is left is $-\varepsilon^2/\hbar^2$ times the commutator, and with @eq:agm-algebra this is
$$ -\frac{\varepsilon^2}{\hbar^2}\,[\hat{L}_x, \hat{L}_y] = -\frac{i\,\varepsilon^2}{\hbar}\,\hat{L}_z . $$ {#eq:agm-two-turns}
Compare with @eq:agm-small-turn. The two orders differ by a turn about the third axis, and its angle is $\varepsilon^2$.

You can test this with a card. For turns of $10°$, which is $0.1745$ in radians, $\varepsilon^2$ is $0.0305$, or $1.75°$. An exact calculation gives $1.74°$. For $30°$ the two cards differ by $15.4°$, and @fig:agm-turns shows that you can see it. For $1°$ it is only a sixtieth of a degree. The smaller the turns, the less the order matters.

::: figure fig:agm-turns {fig=q2-07-turns width=1}
A card after two turns of $30°$, one about the axis $x$ and one about the axis $y$. The axes stay fixed in space. (a) First about $x$. (b) First about $y$. (c) Both results on top of each other. A turn of $15.4°$, nearly about the axis $z$, leads from one to the other.
:::

So the commutators of the angular momentum are not a strange rule for small things. They are the geometry of turns in space, multiplied by $\hbar$. They would be the same for a potato.

## What can be sharp together

No two components are compatible. But look at the square of the whole arrow,
$$ \hat{L}^2 = \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2 . $$ {#eq:agm-square}

::: theorem thm:agm-square (The square commutes with each component) {lean="none: Physlib has the commutators of the angular momentum; the box for this handbook is not written yet"}
$$ [\hat{L}^2, \hat{L}_x] = [\hat{L}^2, \hat{L}_y] = [\hat{L}^2, \hat{L}_z] = 0 . $$ {#eq:agm-square-commutes}
:::

::: derivation der:agm-square (Two parts that cancel)
It is enough to do it for $\hat{L}_z$. $\hat{L}_z^2$ commutes with $\hat{L}_z$. For the other two squares use the product rule and @eq:agm-algebra:
$$ [\hat{L}_x^2, \hat{L}_z] = \hat{L}_x\,[\hat{L}_x, \hat{L}_z] + [\hat{L}_x, \hat{L}_z]\,\hat{L}_x = -i\hbar\,(\hat{L}_x\hat{L}_y + \hat{L}_y\hat{L}_x) , $$
$$ [\hat{L}_y^2, \hat{L}_z] = \hat{L}_y\,[\hat{L}_y, \hat{L}_z] + [\hat{L}_y, \hat{L}_z]\,\hat{L}_y = +i\hbar\,(\hat{L}_y\hat{L}_x + \hat{L}_x\hat{L}_y) . $$
The sum is zero.
:::

There is a picture behind this too. A turn about $z$ changes the direction of an arrow, but not its length.

So we can know the length of the arrow and one of its components, both at once. We choose the component along $z$. This is only a habit, and nothing in space points along $z$. For the other two @thm:cmt-robertson sets a limit:
$$ \Delta L_x\,\Delta L_y \ge \frac{\hbar}{2}\,\bigl|\langle L_z\rangle\bigr| . $$ {#eq:agm-spreads}

Can all three be sharp in a single state? Suppose they are. Then by @eq:cmt-one-state each commutator must turn this state into zero. By @eq:agm-algebra all three components are then zero. So there is one way only: no angular momentum at all. You have seen such states, the functions $f(r)$ of @ex:agm-three-functions. They look the same from every side. As soon as there is some angular momentum, its arrow has no sharp direction.

The energy fits in as well. Let a particle move in a force that always points to one centre. Then $U$ depends only on the distance $r$. If you turn the whole wave function about the centre, neither the kinetic energy nor $U(r)$ changes. So $\hat{H}$ commutes with every small turn, and that means with $\hat{L}_x$, $\hat{L}_y$ and $\hat{L}_z$. This is the reason why the angular momentum is conserved (@eq:cmt-rate). It also gives the names for the states, @fig:agm-compatible: the energy, the square of the angular momentum, and one component. We look for the possible values of the last two now.

::: figure fig:agm-compatible {fig=q2-07-compatible width=0.8}
Which quantities can be sharp together, if the force points to a centre. A line joins two quantities that commute. Pick a triangle: its three values can be the name of a state.
:::

::: check chk:agm-operators
1. Find $\hat{L}_z\,(x + iy)^2$. Is the value sharp?
2. $[\hat{L}_y, \hat{L}_x]$ and $[\hat{L}_z, \hat{L}_y]$: what are they?
3. A state has $L_x = \hbar$ for sure. Can $L_y$ be zero for sure in this state?
:::
