---
title: Time is the same at every instant
---

An experiment done today gives the same result as one done yesterday, if nothing around it has changed. Shifts in space kept the momentum, and turns kept the angular momentum. What does a shift in time keep? The answer is a quantity close to the energy, but not always equal to it. The bead on the turning hoop of @sec:lag-turning-hoop shows the difference.

## The energy function

Take a Lagrangian $\mathcal{L}(q, \dot q, t)$ with any number of coordinates, and follow its value along a motion. By the chain rule

$$ \frac{\mathrm{d}\mathcal{L}}{\mathrm{d}t} = \sum_j\Bigl(\frac{\partial\mathcal{L}}{\partial q_j}\dot q_j + \frac{\partial\mathcal{L}}{\partial\dot q_j}\ddot q_j\Bigr) + \frac{\partial\mathcal{L}}{\partial t} . $$

By @eq:noe-lagrange-p, $\partial\mathcal{L}/\partial q_j = \dot p_j$, so the bracket is the rate of $p_j\dot q_j$, by the product rule. Move it to the left side. With the **energy function**

$$ h = \sum_j \dot q_j\frac{\partial\mathcal{L}}{\partial\dot q_j} - \mathcal{L} , $$ {#eq:noe-energy-function}

this reads

$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -\frac{\partial\mathcal{L}}{\partial t} . $$ {#eq:noe-energy-rate}

If the time does not appear in $\mathcal{L}$, then $h$ is constant. This is the sameness of time: a Lagrangian with no $t$ in it gives the same equations whenever the motion starts.

## When the energy function is the energy

For a particle in Cartesian coordinates, $\mathcal{L} = \tfrac12 m\dot x^2 - U(x)$ gives $h = m\dot x^2 - \tfrac12 m\dot x^2 + U = \tfrac12 m\dot x^2 + U$, the energy. The same holds in any coordinates, as long as the constraints do not move. Then each velocity is a sum of terms each with one $\dot q_j$, and $K$ is made of products of two rates: $K = \tfrac12\sum_{jk} a_{jk}(q)\,\dot q_j\dot q_k$. Doubling every rate makes $K$ four times as large, and this gives $\sum_j \dot q_j\,\partial K/\partial\dot q_j = 2K$ (@exr:noe-euler-k). So

$$ h = 2K - (K - U) = K + U \qquad \text{(fixed constraints)} . $$

When a constraint moves, the place $\mathbf{r}$ depends on $t$ as well as on $q$. The velocity then has a part with no $\dot q$ in it. Then $K$ splits into three pieces: $K_2$ with two rates, $K_1$ with one, and $K_0$ with none. The same argument gives

$$ h = K_2 - K_0 + U . $$ {#eq:noe-h-split}

The term $K_1$ drops out, and $K_0$ comes in with a minus sign. The energy function is the energy only when $K_1$ and $K_0$ are zero.

## The bead on the turning hoop

For the bead of @eq:lag-hoop, $K_2 = \tfrac12 mR^2\dot\theta^2$ and $K_0 = \tfrac12 mR^2\Omega^2\sin^2\theta$, from the turning. So

$$ h = \tfrac12 mR^2\dot\theta^2 - \tfrac12 mR^2\Omega^2\sin^2\theta - mgR\cos\theta = \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta) , $$ {#eq:noe-hoop-h}

the constant that @sec:lag-turning-hoop found from the equation of motion. The time does not appear in @eq:lag-hoop, though the hoop turns, so $h$ is kept. The energy $E = K + U$ has $+K_0$ where $h$ has $-K_0$:

$$ E - h = mR^2\Omega^2\sin^2\theta = \Omega L_z , $$ {#eq:noe-hoop-e-h}

with $L_z = mR^2\Omega\sin^2\theta$ the angular momentum of the bead about the axis. As the bead climbs away from the axis, $L_z$ grows. The motor must supply a torque to keep the rate, and it does the work $\Omega\,\Delta L_z$, which raises $E$.

::: example ex:noe-hoop-energy (Energy that a motor puts in)
*Problem.* A bead of \qty{5.0}{g} is on a hoop of radius $R = \qty{0.12}{m}$ that turns at $\Omega = \qty{12}{rad/s}$ about its vertical diameter. It is let go at rest on the hoop at $20^\circ$ from the bottom. Find $h$, the angle where it turns back, the energy at both angles, and the work the motor does in between.

*Solution.* Here $\tfrac12 mR^2\Omega^2 = \qty{5.18}{mJ}$ and $mgR = \qty{5.89}{mJ}$. At the start $\dot\theta = 0$, so @eq:noe-hoop-h gives $h = -(\qty{5.18}{mJ})\sin^2 20^\circ - (\qty{5.89}{mJ})\cos 20^\circ = \qty{-6.14}{mJ}$. The bead turns back where $\dot\theta = 0$ again, at the other angle where $U_\mathrm{eff} = h$. Solving gives $78.7^\circ$, near the level of the centre. The energy is $E = h + mR^2\Omega^2\sin^2\theta$: at $20^\circ$ it is \qty{-4.92}{mJ}, and at $78.7^\circ$ it is \qty{+3.83}{mJ}. The motor puts in \qty{8.76}{mJ} on the way out, and takes it back on the way in.

*Check.* The rate is above $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.04}{rad/s}$, so the hollow of $U_\mathrm{eff}$ is at $\cos\theta_\mathrm{b} = g/(R\Omega^2)$, $\theta_\mathrm{b} = 55.4^\circ$. The bead swings about it, between $20^\circ$ and $78.7^\circ$, as it should. At $\theta_\mathrm{b}$, $h = \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta_\mathrm{b})$ gives $\dot\theta = \qty{4.46}{rad/s}$, a speed of \qty{0.54}{m/s} along the wire.
:::

::: figure fig:noe-hoop-energy {fig=m3-04-hoop-energy interactive=noe-hoop width=0.97}
The bead of @ex:noe-hoop-energy, computed for \qty{1.6}{s}. (a) Its angle $\theta$, which swings between $20^\circ$ and $78.7^\circ$ in \qty{0.79}{s}. (b) The energy function $h$, level at \qty{-6.14}{mJ}, and the energy $E$. The energy climbs to \qty{3.83}{mJ} and falls back as the motor does work and takes it back.
:::

In the moving version of @fig:noe-hoop-energy, you set the rate of the hoop. Below \qty{9.18}{rad/s} the bead swings through the bottom, and above \qty{9.33}{rad/s} it climbs away from the axis. In between it slides inwards. In each case $h$ stays level while $E$ changes.

The rule of @sec:noe-cyclic and this rule look different, but they share a form. There a coordinate was missing from $\mathcal{L}$, and its momentum was kept. Here the time is missing, and $h$ is kept. Chapter 9 makes the likeness exact: $h$ written with the momenta is the Hamiltonian, and time pairs with it as $q_j$ pairs with $p_j$.

## The choice of coordinates matters

Whether $t$ appears in $\mathcal{L}$ depends on the coordinates, as cyclic coordinates did. A free particle seen from a frame that moves at the steady velocity $\mathbf{u}$ has $\mathbf{r} = \mathbf{r}' + \mathbf{u}t$. In the moving coordinates, $\mathcal{L} = \tfrac12 m(\dot{\mathbf{r}}' + \mathbf{u})^2$, which has no $t$, so $h' = \tfrac12 m\dot{\mathbf{r}}'^2 - \tfrac12 mu^2$ is kept. The energy in the ground frame, $\tfrac12 m\dot{\mathbf{r}}^2$, is kept too. The two constants differ, and neither is wrong: each is the energy function of its own coordinates.

When $t$ does appear, $h$ changes at the rate @eq:noe-energy-rate. A pendulum whose support a motor moves up and down has a $t$ in its Lagrangian. Its swings can grow, as when a child pumps a swing. Then neither $h$ nor the energy is kept.

::: check chk:noe-energy
1. Find $h$ for $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta$. Is it the energy?
2. For a particle in polar coordinates, $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. Show that $h = K + U$.
3. A bead on the hoop of @ex:noe-hoop-energy sits at rest on the hoop at $\theta_\mathrm{b} = 55.4^\circ$. Find $h$ and $E$. Which one changes if the bead is nudged?
4. For the hoop, which of $K_1$, $K_0$ is not zero? What does each mean?
:::
