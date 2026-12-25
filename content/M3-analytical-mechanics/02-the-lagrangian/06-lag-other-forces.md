---
title: Forces from no potential
---

A child on a playground swing stops pumping, and within a few minutes the swing is almost still. The double pendulum of rulers slows down too, because the bolt rubs and the air drags on the rulers. Lagrange's equations in the form @eq:lag-euler-lagrange keep the energy, so they cannot describe either. Friction and drag come from no potential energy. Does the method have room for them?

It does, and the room was there from the start. @eq:lag-lagrange-k holds every applied force through its generalized force. Only the forces with a potential moved into $\mathcal{L}$; the others stay on the right. For drag that grows with the speed, Rayleigh found one function that holds all of it, as $U$ holds all the weights.

## Two kinds of applied force

Split the generalized force of the applied forces into a part with a potential, $-\partial U/\partial q_j$, and the rest, $Q_j'$. Move the first part into $\mathcal{L}$ as in @sec:lag-from-dalembert, and keep the rest on the right:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = Q_j' , \qquad Q_j' = \sum_{i=1}^{N} \mathbf{F}_i'\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:lag-nonpotential}

The forces $\mathbf{F}_i'$ are the applied forces with no potential: a push of a hand, the torque of a motor, friction and drag. You have used @eq:lag-nonpotential already. The finger of @sec:lag-worked-systems pushed the lower end of the rulers, and gave $Q_1 = Fl\cos\theta_1$ and $Q_2 = Fl\cos\theta_2$. The weights went into $\mathcal{L}$, and the push stayed on the right.

## Rayleigh's dissipation function

Most drag at low speeds is linear: a force $-b\mathbf{v}$ against the velocity, as @eq:dmp-linear-drag. Give particle $i$ the drag $\mathbf{F}_i' = -b_i\dot{\mathbf{r}}_i$. Then @eq:lag-dots turns its generalized force into a derivative with respect to a rate:
$$ Q_j' = -\sum_{i} b_i\,\dot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = -\sum_{i} b_i\,\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j} = -\frac{\partial\mathcal{F}}{\partial\dot q_j} , $$
with

$$
\mathcal{F} = \tfrac12\sum_{i=1}^{N} b_i\,\dot{\mathbf{r}}_i^{\,2} .
$$ {#eq:lag-rayleigh}

This is the **dissipation function**, and Lagrange's equations with drag read

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} + \frac{\partial\mathcal{F}}{\partial\dot q_j} = 0 .
$$ {#eq:lag-dissipation}

One scalar function now gives every drag force, as $U$ gives every weight. You write $\mathcal{F}$ with the speeds, in whatever coordinates you like, and differentiate. The same form fits a friction torque $-c\,\dot\phi$ in a joint that turns at the rate $\dot\phi$, with the term $\tfrac12 c\dot\phi^2$ in $\mathcal{F}$. The unit of $\mathcal{F}$ is the unit of $b v^2$, a power.

For a pendulum whose bob feels the drag $-b\mathbf{v}$, the speed is $l\dot\theta$, so $\mathcal{F} = \tfrac12 bl^2\dot\theta^2$. @eq:lag-dissipation gives $ml^2\ddot\theta + bl^2\dot\theta + mgl\sin\theta = 0$, or $\ddot\theta + \gamma\dot\theta + (g/l)\sin\theta = 0$ with $\gamma = b/m$. For small angles this is the damped oscillator of M2, @eq:dmp-standard, with @eq:dmp-gamma.

## Where the energy goes

The name says what $\mathcal{F}$ measures. For fixed constraints, $K$ is a sum of the terms $\tfrac12 a_{jk}(q)\,\dot q_j\dot q_k$, and $\mathcal{F}$ has the same shape. Each $\dot{\mathbf{r}}_i$ is linear in the rates, so its square is quadratic in them.

::: derivation der:lag-energy-loss (The energy that drag removes)
Multiply @eq:lag-dissipation by $\dot q_j$ and add over $j$. The time does not appear in $\mathcal{L}$, so the chain rule gives $\mathrm{d}\mathcal{L}/\mathrm{d}t = \sum_j(\partial\mathcal{L}/\partial q_j\,\dot q_j + \partial\mathcal{L}/\partial\dot q_j\,\ddot q_j)$. The first two terms of the sum then become
$$ \sum_j \Bigl(\dot q_j\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \dot q_j\frac{\partial\mathcal{L}}{\partial q_j}\Bigr) = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\sum_j \dot q_j\frac{\partial\mathcal{L}}{\partial\dot q_j} - \mathcal{L}\Bigr) . $$
For a sum of terms of second order in the rates, $\sum_j \dot q_j\,\partial K/\partial\dot q_j = 2K$, and the same holds for $\mathcal{F}$. $U$ holds no rates. So the bracket is $2K - (K - U) = K + U = E$, and
$$
\frac{\mathrm{d}E}{\mathrm{d}t} = -2\mathcal{F} .
$$ {#eq:lag-energy-loss}
:::

The drag removes energy at the rate $2\mathcal{F}$, which is never negative. For one block on a spring, $\mathcal{F} = \tfrac12 b\dot x^2$, and @eq:lag-energy-loss is @eq:dmp-energy-rate of M2. Chapter 4 shows where the bracket $\sum_j \dot q_j\,\partial\mathcal{L}/\partial\dot q_j - \mathcal{L}$ comes from in general.

## Friction in the bolt

The bolt of the rulers rubs. Its friction depends on how fast the lower ruler turns against the upper one, not on how fast either turns against the room. The rulers turn together in the slow mode and against each other in the fast mode. Which mode should die first?

::: example ex:lag-bolt-friction (The bolt of the rulers rubs)
*Problem.* The bolt of the rulers acts on the lower ruler with the friction torque $-c(\dot\theta_2 - \dot\theta_1)$, and on the upper ruler with the opposite torque. Find $\mathcal{F}$ and the equations of motion. Then compare how fast each normal mode loses its energy.

*Solution.* The joint turns at the rate $\dot\theta_2 - \dot\theta_1$, so $\mathcal{F} = \tfrac12 c(\dot\theta_1 - \dot\theta_2)^2$. Then $\partial\mathcal{F}/\partial\dot\theta_1 = c(\dot\theta_1 - \dot\theta_2)$ and $\partial\mathcal{F}/\partial\dot\theta_2 = -c(\dot\theta_1 - \dot\theta_2)$. With $\kappa = 6c/(ml^2)$, @eq:lag-rulers gains one term in each line:
$$ 8\ddot\theta_1 + 3\cos\Delta\,\ddot\theta_2 + 3\sin\Delta\,\dot\theta_2^2 + 9\,\frac{g}{l}\sin\theta_1 + \kappa(\dot\theta_1 - \dot\theta_2) = 0 , $$
$$ 3\cos\Delta\,\ddot\theta_1 + 2\ddot\theta_2 - 3\sin\Delta\,\dot\theta_1^2 + 3\,\frac{g}{l}\sin\theta_2 - \kappa(\dot\theta_1 - \dot\theta_2) = 0 . $$
For weak friction, each mode swings almost as before, $\theta_j = A_j\cos\omega t$, and slowly loses energy. The mass matrix of @eq:lag-rulers-lagrangian is $ml^2$ times $\bigl(\begin{smallmatrix} 4/3 & 1/2 \\ 1/2 & 1/3 \end{smallmatrix}\bigr)$, so the energy is $E = \tfrac12\omega^2 ml^2\bigl(\tfrac43 A_1^2 + A_1A_2 + \tfrac13 A_2^2\bigr)$. Over a swing $2\mathcal{F}$ has the mean $\tfrac12 c\,\omega^2(A_1 - A_2)^2$. By @eq:lag-energy-loss the energy falls as $e^{-\Gamma t}$, with
$$ \Gamma = \frac{c\,(A_1 - A_2)^2}{ml^2\bigl(\tfrac43 A_1^2 + A_1A_2 + \tfrac13 A_2^2\bigr)} . $$
The slow mode has $A_2 = 1.43\,A_1$, which gives $\Gamma_1 = 0.054\,c/(ml^2)$. The fast mode has $A_2 = -2.10\,A_1$, which gives $\Gamma_2 = 13.7\,c/(ml^2)$. The fast mode loses its energy about 250 times faster.

*Check.* If the rulers turned as one, with $A_1 = A_2$, the bolt would not turn and $\Gamma$ would be zero. $\Gamma$ has the unit of $c/(ml^2)$, which is $\mathrm{N\,m\,s}/(\mathrm{kg\,m^2}) = \mathrm{s^{-1}}$.
:::

@fig:lag-bolt-friction shows a run. The lower ruler starts at $10^\circ$ with the upper one hanging straight, a mix of the two modes. The fast ripple is gone within three seconds. The slow swing goes on with barely any loss, and the rulers then move together. A real double pendulum does the same, and the lab of @sec:lag-double-pendulum-lab uses it.

::: figure fig:lag-bolt-friction {fig=m3-02-bolt-friction width=0.85}
The angles of the double pendulum of rulers of \qty{0.30}{m} with friction in the bolt, from the equations of @ex:lag-bolt-friction with $c/(ml^2) = \qty{0.146}{s^{-1}}$. Both start at rest, with $\theta_1 = 0$ and $\theta_2 = 10^\circ$. The fast mode loses its energy at $\Gamma_2 = \qty{2.0}{s^{-1}}$ and dies within three seconds. The slow mode has $\Gamma_1 = \qty{0.008}{s^{-1}}$ and swings on.
:::

## Forces that no function holds

Not every force fits $\mathcal{F}$. Sliding friction of the size $\mu_\mathrm{k}F_\mathrm{N}$ does not grow with the speed. It still enters @eq:lag-nonpotential, but its size needs the push $F_\mathrm{N}$, a force of constraint. A multiplier of @sec:lag-multipliers gives that push, so the two tools work together (@exr:lag-rim-friction). Drag that grows as $v^2$, as in @eq:dmp-quadratic-drag, has a function of its own, with $v^3$ in place of $v^2$.

The magnetic force on a moving charge depends on the velocity too, but it does no work, and it does not belong in $\mathcal{F}$. It comes from a potential of a new kind, one that holds the velocity. A later volume writes that Lagrangian.

::: check chk:lag-other-forces
1. Show that $\mathcal{F}$ of @eq:lag-rayleigh has the unit of power.
2. A pendulum bob of \qty{0.20}{kg} on a string of \qty{0.80}{m} feels the drag $-b\mathbf{v}$ with $b = \qty{0.010}{kg/s}$. Find $\gamma$ and the quality factor $Q$ of @eq:dmp-q.
3. Why does $\mathcal{F}$ of the bolt hold $\dot\theta_1 - \dot\theta_2$ and not $\dot\theta_1 + \dot\theta_2$?
4. A motor keeps a hoop turning at a steady rate. Does its torque come from a potential?
:::
