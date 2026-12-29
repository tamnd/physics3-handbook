---
title: The heavy symmetric top
---

A free top keeps its angular momentum, and Chapter 7 solved it with Euler's equations. A top on a table also feels its weight, which pulls on the centre of mass and gives a torque about the tip. Euler's equations with that torque are hard to solve in body axes. The Lagrangian in Euler angles does better, because two of the angles drop out of it.

## The energies

A **heavy symmetric top** is a body with two equal principal moments, a fixed point on its axis of symmetry, and gravity acting on it. Put the fixed point at the tip $O$ and the centre of mass $C$ on the axis at the distance $l$ from it (@fig:gyr-heavy). The tip does not move, so the kinetic energy is that of a turn about $O$, with the principal moments about $O$ (@sec:rgd-principal-axes). Call them $I_1 = I_2$ across the axis and $I_3$ along it. The moment across the axis is larger than the one about $C$ by $ml^2$, by @eq:rgd-parallel.

::: figure fig:gyr-heavy {fig=m3-08-top width=0.7}
The heavy symmetric top. The tip $O$ is fixed, and the centre of mass $C$ lies on the axis $\mathbf{e}_3$ at the distance $l$ from it. The axis leans by $\theta$ from the vertical, marked at the top of the spindle. The weight $mg$ acts at $C$. Its torque $\boldsymbol\tau$ about $O$ lies along the line of nodes $n$, at right angles to both $z$ and $\mathbf{e}_3$.
:::

With $I_1 = I_2$, @eq:gyr-omega-across and the third line of @eq:gyr-omega give

$$ K = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 . $$ {#eq:gyr-kinetic}

The centre of mass stands at the height $l\cos\theta$ above the tip, so $U = mgl\cos\theta$. The Lagrangian $\mathcal{L} = K - U$ is

$$ \mathcal{L} = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 - mgl\cos\theta . $$ {#eq:gyr-lagrangian}

The angle $\psi$ appears nowhere in it, because the two moments across the axis are equal. With $I_1 \ne I_2$ the sum $I_1\omega_1^2 + I_2\omega_2^2$ would bring $\psi$ in through @eq:gyr-omega.

## Two conserved momenta

Neither $\phi$ nor $\psi$ appears in @eq:gyr-lagrangian, so both are cyclic and both momenta stay constant (@eq:noe-cyclic):

$$ p_\psi = \frac{\partial\mathcal{L}}{\partial\dot\psi} = I_3\left(\dot\psi + \dot\phi\cos\theta\right) = I_3\omega_3 , \qquad p_\phi = \frac{\partial\mathcal{L}}{\partial\dot\phi} = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta . $$ {#eq:gyr-momenta}

So the spin $\omega_3$ stays the same, whatever the axis does. Each momentum is a part of the angular momentum. In body axes $\mathbf{L} = (I_1\omega_1, I_1\omega_2, I_3\omega_3)$, so $p_\psi = \mathbf{L}\cdot\mathbf{e}_3$. With $\hat{\mathbf{z}}$ in body axes from @sec:gyr-euler-angles, the sum $\mathbf{L}\cdot\hat{\mathbf{z}}$ is $I_1\sin\theta\,(\omega_1\sin\psi + \omega_2\cos\psi) + I_3\omega_3\cos\theta$. By @eq:gyr-omega the bracket is $\dot\phi\sin\theta$, so $p_\phi = L_z$.

Why do these two parts stay fixed? The torque of the weight about the tip is

$$ \boldsymbol\tau = l\,\mathbf{e}_3\times(-mg\,\hat{\mathbf{z}}) = mgl\sin\theta\ \mathbf{n} , $$ {#eq:gyr-torque}

by @eq:gyr-axis. It lies along the line of nodes, level and at right angles to the axis. It has no part along $z$, so $L_z$ stays the same. It has no part along $\mathbf{e}_3$ either. The axis also moves, but for a symmetric top $\mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0$, so $\mathbf{L}\cdot\mathbf{e}_3$ stays the same too. The torque pushes $\mathbf{L}$ sideways along $n$, round the vertical, and never down. This is the first half of the answer to the question of the chapter.

## The energy

The Lagrangian does not hold the time, so the energy function of @eq:noe-energy-function is constant. Here $K$ is quadratic in the rates, so the energy function is $K + U$:

$$ E = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \frac{p_\psi^2}{2I_3} + mgl\cos\theta . $$ {#eq:gyr-energy}

The middle term is the energy of the spin, and it is constant on its own. Three constants, $p_\psi$, $p_\phi$ and $E$, now hold a system with three degrees of freedom. The next section uses them to reduce the motion to one coordinate.

## The equation of the tilt

Lagrange's equation for $\theta$ (@eq:lag-euler-lagrange) has $\partial\mathcal{L}/\partial\dot\theta = I_1\dot\theta$, and $\partial\mathcal{L}/\partial\theta$ has three terms. Use $p_\psi = I_3\omega_3$ in one of them:

$$ I_1\ddot\theta = I_1\dot\phi^2\sin\theta\cos\theta - I_3\omega_3\,\dot\phi\sin\theta + mgl\sin\theta . $$ {#eq:gyr-theta}

The last term is the weight, which tips the axis further over. The first is the swing of the axis round the vertical, which flings it outward. The middle term holds the spin. For $\omega_3\dot\phi > 0$ it lifts the axis, and with a large spin a small $\dot\phi$ is enough to hold the weight. With the two momenta, the rates of the other angles follow from $\theta$:

$$ \dot\phi = \frac{p_\phi - p_\psi\cos\theta}{I_1\sin^2\theta} , \qquad \dot\psi = \frac{p_\psi}{I_3} - \dot\phi\cos\theta . $$ {#eq:gyr-phidot}

::: example ex:gyr-model-top (The model top)
*Problem.* The top of this chapter is a uniform disc of \qty{50}{g} and radius \qty{3.0}{cm} on a light spindle. Its centre is \qty{3.0}{cm} from the tip. Find $I_3$, $I_1$ about the tip, and $mgl$. At 100 turns a second, find $p_\psi$, and compare the energy of the spin with $mgl$.

*Estimate.* The spin energy is $\tfrac12 I_3\omega_3^2$, and $I_3$ is about $mR^2/2$. So it is near $\tfrac14 mR^2\omega_3^2$, a few joules for $R\omega_3 \approx \qty{19}{m/s}$. The weight can release at most $mgl$, the energy of a drop of \qty{3}{cm}, a hundredth of a joule.

*Solution.* About the axis $I_3 = \tfrac12 mR^2 = \qty{2.250e-5}{kg m^2}$. Across it, the disc has $\tfrac14 mR^2$ about its centre, and @eq:rgd-parallel adds $ml^2$:
$$ I_1 = \tfrac14 mR^2 + ml^2 = (1.125 + 4.500)\times10^{-5}\ \unit{kg m^2} = \qty{5.625e-5}{kg m^2} . $$
The weight gives $mgl = 0.050 \times 9.807 \times 0.030\ \unit{J} = \qty{0.01471}{J}$. At $\omega_3 = 2\pi \times \qty{100}{s^-1} = \qty{628.3}{rad/s}$,
$$ p_\psi = I_3\omega_3 = \qty{0.01414}{kg m^2/s} , \qquad \frac{p_\psi^2}{2I_3} = \qty{4.441}{J} = 302\,mgl . $$
The spin holds three hundred times the energy that the weight could release by tipping the top from upright to flat.

*Check.* Here $I_1 = 2.5\,I_3$. About the tip the top acts as a long body, though the disc is flat. The units agree: $I_3\omega_3$ is in $\unit{kg m^2/s}$, and $I_3\omega_3^2$ is in joules.
:::

::: check chk:gyr-lagrangian
1. A top with three unequal moments has a fixed tip. Which of $p_\phi$ and $p_\psi$ is still constant?
2. The model top is held at $30^\circ$ with no spin and let go. What are $p_\phi$ and $p_\psi$, and what does the top do?
3. In @eq:gyr-theta, which term changes sign when the top spins the other way?
:::
