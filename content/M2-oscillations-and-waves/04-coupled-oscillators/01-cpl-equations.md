---
title: The equations of two coupled oscillators
---

Hold the slack string lightly between two fingers while the first bottle swings, and you feel a small tug on each swing. That tug is all that the second bottle gets. To see how it can be enough, we start with a simpler pair. The mass on a spring of Chapter 1 has the equation $m\ddot x = -kx$ (@eq:oscillator), with one unknown. Its solution is one cosine with the angular frequency $\omega_0 = \sqrt{k/m}$. Now we join two such oscillators with a third spring. The force on each mass then depends on the position of the other mass, so we must solve the two equations of motion together. We say that the two oscillators are **coupled oscillators**.

## Two blocks and three springs

::: model mod:cpl-two-masses (Two blocks and three springs)
Two blocks of mass $m$ move on a straight horizontal track between two fixed walls (@fig:cpl-three-springs). A spring of constant $k$ joins each block to its wall, and a spring of constant $k_\mathrm{c}$, the [coupling spring]{.idx}, joins the two blocks. At equilibrium no spring pulls on a block. The assumptions are:

- each spring obeys [Hooke's law]{.idx} (@eq:hooke) for the stretches of the motion;
- the springs have no mass, and there is no friction and no drag;
- the blocks move only along the track, so one coordinate gives the position of each block.
:::

::: figure fig:cpl-three-springs {fig=m2-04-three-springs width=1}
(a) Two blocks of mass $m$ between two walls, joined by three springs. The outer springs have the constant $k$, and the middle spring has the constant $k_\mathrm{c}$. The displacements $x_1$ and $x_2$ are measured from equilibrium, both positive to the right. (b) The horizontal forces on each block when $x_2 > x_1 > 0$. The middle spring is stretched by $x_2 - x_1$, and it pulls the two blocks toward each other.
:::

Let $x_1$ and $x_2$ be the displacements of the blocks from their places at equilibrium, both positive to the right. The left spring is stretched by $x_1$, and it pulls block 1 to the left with the force $-kx_1$. The middle spring is stretched by $x_2 - x_1$. It pulls block 1 to the right with $k_\mathrm{c}(x_2 - x_1)$, and block 2 to the left with the same force ([Newton's third law]{.idx}). The right spring is compressed by $x_2$, and it pushes block 2 to the left with $-kx_2$. So Newton's second law for each block gives
$$ m\ddot x_1 = -kx_1 + k_\mathrm{c}(x_2 - x_1), \qquad m\ddot x_2 = -kx_2 - k_\mathrm{c}(x_2 - x_1). $$ {#eq:cpl-equations}

These are the equations of motion of the system. The acceleration of block 1 depends on $x_2$, and the acceleration of block 2 depends on $x_1$, through the terms in $k_\mathrm{c}$. When $k_\mathrm{c} = 0$, each equation is @eq:oscillator again, and each block swings with $\omega_0 = \sqrt{k/m}$ whatever the other block does.

The signs of @eq:cpl-equations do not depend on the case of @fig:cpl-three-springs. If $x_2 < x_1$, the middle spring is compressed, $x_2 - x_1$ is negative, and the same terms push the blocks apart. Only the difference $x_2 - x_1$ enters the force of the coupling spring. When both blocks move by the same distance, the coupling spring keeps its length, and it exerts no force.

::: check chk:cpl-forces
Two blocks of @mod:cpl-two-masses have $k = \qty{20}{N/m}$ and $k_\mathrm{c} = \qty{5.0}{N/m}$. (a) Block 1 is at $x_1 = \qty{2.0}{cm}$, and block 2 is at $x_2 = 0$. Find the force on block 2. (b) Both blocks are at \qty{1.0}{cm}. Find the force of the middle spring on each block.
:::

## Two pendulums and a string

The bottles of the opening are pendulums, not blocks on springs. For a small swing they obey the same equations. A pendulum of length $L$ with a bob of mass $m$, displaced sideways by $x$, feels a horizontal force $-mg\sin\theta \approx -(mg/L)\,x$ from gravity and its thread (Chapter 1). This is a Hooke force with the constant $mg/L$. So for small swings the pendulum is a spring oscillator with
$$ k \to \frac{mg}{L}, \qquad \omega_0 = \sqrt{\frac{g}{L}}. $$

Two equal pendulums joined by a weak spring of constant $k_\mathrm{c}$ (@fig:cpl-spring-pendulums a) then obey @eq:cpl-equations with $k = mg/L$. The slack string of the opening (@fig:cpl-spring-pendulums b) acts in the same way, but it is not a real spring. When bottle 1 swings to the right, its thread pulls the string to the right at its knot. The string then pulls the knot of thread 2 a little to the right, and the top of the second pendulum moves. The effect on bottle 2 is a small horizontal force that grows with $x_1 - x_2$. So the string acts as a coupling spring, with a constant $k_\mathrm{c}$ that is small when the string is long and slack. We do not compute $k_\mathrm{c}$ for the string. The lab of this chapter (@sec:cpl-coupled-pendulums) measures it through the beat period.

::: figure fig:cpl-spring-pendulums {fig=m2-04-spring-pendulums width=1}
Three coupled pairs with the same equations. (a) Two pendulums joined by a weak spring. (b) Two bottles on threads hung from one slack string: when one bottle swings, it pulls the string, and the string pulls the other thread sideways. (c) The model of both: two blocks, with an outer spring $k = mg/L$ for each pendulum and a coupling spring $k_\mathrm{c}$.
:::

In all the cases of @fig:cpl-spring-pendulums, the coupling is weak when $k_\mathrm{c} \ll k$. Then each oscillator moves almost as if it were by itself over one swing, and the coupling acts only over many swings. The bottles of the opening have [weak coupling]{.idx key="coupling!weak"}. The blocks of the next examples have a stronger coupling, so that the effects are easy to see on a plot.

::: check chk:cpl-pendulum-k
A bob of \qty{0.30}{kg} hangs on a thread of \qty{0.80}{m}. Find the spring constant $mg/L$ of this pendulum for small swings, and its angular frequency.
:::

## What we must find

@eq:cpl-equations is a pair of linear equations with constant coefficients. A guess of the form $x_1 = A\cos\omega_0 t$ for block 1 does not work, because the force on block 1 also depends on $x_2(t)$, which we do not know. We need a method that treats both equations at once. @sec:cpl-normal-modes finds it from the symmetry of the system, and @sec:cpl-eigenvalues turns it into a method for any two coupled oscillators.
