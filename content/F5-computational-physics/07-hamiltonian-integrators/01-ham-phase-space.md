---
title: Phase space
---

A pendulum without friction swings for ever. A planet goes round the Sun for billions of years. Atoms in a crystal shake about their places without losing energy to anything. Each of these systems keeps its energy. A method for long runs should respect that, and to see how, the motion must be written with the energy in front.

## Hamilton's equations

Describe the state by a position $q$ and a momentum $p$, and write the energy as a function of the two. For a mass $m$ in a potential $V(q)$ it is

$$ H(q, p) = \frac{p^2}{2m} + V(q). $$ {#eq:ham-energy}

$H$ is the *Hamiltonian*. William Rowan Hamilton wrote the motion in terms of it in 1835 [@hamilton1835]:

$$ \dot q = \frac{\partial H}{\partial p}, \qquad \dot p = -\frac{\partial H}{\partial q}. $$ {#eq:ham-equations}

For @eq:ham-energy the first equation gives $\dot q = p/m$, and the second $\dot p = -V'(q)$, the force. Together they are Newton's second law, split into two equations of first order, as in Chapter 6 (@sec:ode-first-order). With several coordinates, $q$ and $p$ become vectors, and @eq:ham-equations holds for each pair $(q_i, p_i)$.

Why write it this way? Because the energy is then kept by the form of the equations. Let $H$ not depend on $t$ by itself. The steps are:

- Along a solution, the chain rule gives $\mathrm{d}H/\mathrm{d}t = (\partial H/\partial q)\,\dot q + (\partial H/\partial p)\,\dot p$.
- Put in @eq:ham-equations: $\mathrm{d}H/\mathrm{d}t = (\partial H/\partial q)(\partial H/\partial p) - (\partial H/\partial p)(\partial H/\partial q)$.
- The two terms cancel, so $\mathrm{d}H/\mathrm{d}t = 0$.

The chapter takes $m = 1$, so that $p$ is the velocity, and uses three systems:

- the oscillator, $H = (p^2 + q^2)/2$, with time in units of $1/\omega$;
- the pendulum, $H = p^2/2 - \cos q$, where $q$ is the angle from the bottom and time is in units of $\sqrt{L/g}$;
- a planet about a fixed Sun, $H = |\mathbf{p}|^2/2 - GM/|\mathbf{q}|$ per unit mass, in au and years.

For the pendulum of length $L$, the energy is $\tfrac12 mL^2\dot\theta^2 - mgL\cos\theta$. Divide it by $mgL$, and measure time in units of $\sqrt{L/g}$. The result is the $H$ of the list, with $q = \theta$.

## The phase plane

The state $(q, p)$ is a point in a plane, the *phase plane*. As time runs, the point moves along a curve. $H$ is constant on the motion, so each curve is a level curve of $H$. Two curves never cross, since one state has one future.

@fig:ham-phase (a) draws the level curves of the pendulum. For $H < 1$ they are closed, and the pendulum swings to and fro. For $H > 1$ they run along the whole range of $q$, and the pendulum goes over the top. Between the two lies the curve $H = 1$, through the top at $q = \pm\pi$, where $p = \pm 2\cos(q/2)$.

::: figure fig:ham-phase {fig=f5-07-phase width=1}
Phase space of the pendulum $H = p^2/2 - \cos q$. (a) Level curves of $H$. The thick curve, $H = 1$, separates swings from turns over the top. A disk of radius 0.35 centred at $q = 1.2$, $p = 0$ is carried by the exact motion. It is drawn at $t = 0$, 2, 10 and 19. Its outer edge swings more slowly than its inner edge, so the disk is drawn out into a thin arc. (b) The area of the patch against time, for the exact motion and for Euler's method and the leapfrog with $h = 0.1$. Euler's method lets the area grow from 0.385 to 0.642 by $t = 10$.
:::

## Liouville's theorem

Now follow not one state but a patch of them. It might be a thousand pendulums whose starts are known only roughly. In @fig:ham-phase (a) the patch starts as a disk of radius 0.35. The states at its outer edge swing wider and take longer for a swing. So the disk is stretched along the curves and bent into an arc. By $t = 19$ it reaches from $q = -1.42$ to $q = 0.75$. Yet its area stays at $\pi \times 0.35^2 = 0.38485$. The figure follows 720 states on the edge. The polygon through them has the area 0.38484 at the start and at $t = 10$. At $t = 19$ it has 0.38483, because its straight sides cut across the bends of the thin arc.

This is *Liouville's theorem*. Let $H$ have continuous second derivatives. Then the motion of @eq:ham-equations keeps the area of every patch in the phase plane, at all times. Write $H_p$ for $\partial H/\partial p$, $H_{qp}$ for $\partial^2 H/\partial q\,\partial p$, and so on. The steps are:

- In a short time $\delta t$ the motion carries $(q, p)$ to $(q + H_p\,\delta t,\ p - H_q\,\delta t)$, up to terms of the order $\delta t^2$.
- The matrix of the derivatives of this map is $J = \begin{pmatrix} 1 + H_{pq}\,\delta t & H_{pp}\,\delta t \\ -H_{qq}\,\delta t & 1 - H_{qp}\,\delta t \end{pmatrix}$, again up to $\delta t^2$.
- A small rectangle goes to a parallelogram whose area is $\det J$ times the old one.
- $\det J = 1 + (H_{pq} - H_{qp})\,\delta t + O(\delta t^2)$. The mixed derivatives are equal, so $\det J = 1 + O(\delta t^2)$.
- A time $t$ holds $t/\delta t$ short times. The area changes by $(1 + O(\delta t^2))^{t/\delta t} = 1 + O(\delta t)$, which tends to 1 as $\delta t$ shrinks.

So the area is kept exactly. Seen as a flow, the velocity $(H_p, -H_q)$ in the phase plane has zero divergence. The states move like an incompressible fluid. With $n$ coordinates, the same steps show that the volume in $2n$ dimensions is kept.

A map of the phase plane that keeps areas, with their orientation, is called *symplectic*. In the plane this means that the matrix of its derivatives has the determinant $+1$ at every point. With more coordinates, being symplectic asks more than keeping volume. A symplectic map keeps the sum of the areas that a patch projects onto the planes $(q_i, p_i)$. The motion of @eq:ham-equations is symplectic over any time [@hairer2006]. A method whose step is a symplectic map is a *symplectic integrator*.

Friction breaks the rule. For $\ddot q = -q - \gamma\dot q$ the divergence of the flow is $-\gamma$, and areas shrink as $e^{-\gamma t}$ (@exr:ham-friction). The patch falls onto the point of rest.

## Euler's method in the phase plane

Euler's method moves both coordinates with the slopes at the start of the step:

$$ q_{n+1} = q_n + h\,p_n, \qquad p_{n+1} = p_n + h\,a(q_n), $$ {#eq:ham-euler}

where $a(q) = -V'(q)$ is the acceleration. The matrix of its derivatives is $\begin{pmatrix} 1 & h \\ h\,a'(q_n) & 1 \end{pmatrix}$, with the determinant $1 - h^2 a'(q_n)$. This is not 1, so Euler's method is not symplectic.

For the oscillator $a'(q) = -1$, and each step multiplies every area by $1 + h^2$. The step is linear and turns circles about the origin into circles. So the radius squared, which is twice the energy, grows by $1 + h^2$ too. That is @eq:ode-euler-growth of Chapter 6, seen as an area. With 64 steps a period, the energy grows by $(1 + h^2)^{64} = 1.84762$ in one period.

::: example ex:ham-euler-area (The area of an Euler step on the pendulum)
Find how one Euler step with $h = 0.1$ changes small areas of the pendulum, at $q = 1.2$ and at $q = 2.5$. Then compare with the patch of @fig:ham-phase.

*By hand.* For the pendulum $a(q) = -\sin q$, so $a'(q) = -\cos q$. The determinant is $1 + h^2\cos q$:

- at $q = 1.2$ it is $1 + 0.01 \times 0.36236 = 1.00362$;
- at $q = 2.5$ it is $1 + 0.01 \times (-0.80114) = 0.99199$.

A step grows areas where $|q| < \pi/2$, and shrinks them nearer the top. A pendulum that swings below $90$ degrees spends all its time where areas grow.

*Check.* Over the 30 steps to $t = 3$, the patch of @fig:ham-phase (b) grows from 0.38484 to 0.46995 under Euler's method. That is the factor 1.2212, or 1.00668 a step on average. So $\cos q$ averages about 0.67 over the patch and the 30 steps, a value between $\cos 1.2 = 0.36$ and $\cos 0 = 1$, as the swings of the patch suggest.
:::

The answer to the first question of the Predict list is now clear. The step of Euler's method stretches the phase plane, and the energy of the oscillator grows by 85 percent in one period. The disk of the pendulum answers the fourth question: the true motion keeps its area. The next section builds a step that keeps areas too.

::: check chk:ham-phase-space
1. Write Hamilton's equations for $H = p^2/2 + q^4/4$.
2. A thousand pendulums start inside a patch of area 0.2 in the phase plane. They move without friction for an hour. What is the area of the patch that holds them then?
3. Find the determinant of one Euler step of the pendulum with $h = 0.2$, at $q = 0$ and at $q = \pi$.
:::
