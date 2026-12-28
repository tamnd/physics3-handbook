---
title: A look at Hamilton's principle
---

Light makes a time stationary. Is there a number that the motion of a body makes stationary in the same way? There is, and it is the main idea of M3. This section shows it on one pendulum, with the tools of this chapter, and leaves the physics to M3.

## The action of a pendulum

A bob of \qty{0.200}{kg} hangs on a string of \qty{1.00}{m}. It passes the lowest point at $t = 0$ and reaches the angle $\theta = 0.50$, or $28.6^\circ$, at $t = \qty{0.40}{s}$. Many motions $\theta(t)$ join these two ends. Give each motion the number
$$ S[\theta] = \int_0^{t_1}\Bigl(\tfrac12 m\ell^2\dot\theta^2 - mg\ell(1 - \cos\theta)\Bigr)\,\mathrm{d}t , $$ {#eq:var-action}
the kinetic energy minus the potential energy, added up over the time. This functional is the action of the motion, and its integrand $L = \tfrac12 m\ell^2\dot\theta^2 - mg\ell(1 - \cos\theta)$ is the Lagrangian. Time is now the variable, in place of $x$, and the path is $\theta(t)$ in place of $y(x)$.

The true motion is found by solving the equation of the pendulum step by step: the bob must pass the bottom at \qty{1.64}{rad/s} to arrive at $0.50$ after \qty{0.40}{s}. Its action is \qty{26.35}{mJ.s}. Try other motions with the same ends. Turning at a steady rate, $\theta = 0.50\,t/t_1$, gives \qty{30.21}{mJ.s}, \qty{15}{\%} more. The family $\theta = 0.50\,t/t_1 + a\sin(\pi t/t_1)$ does best at $a = 0.059$, with \qty{26.59}{mJ.s}, still \qty{0.9}{\%} above the true motion (@fig:var-action). As with the parabolas of @sec:var-functionals, a family of trial paths gets near the answer from above.

::: figure fig:var-action {fig=f4-13-action width=1}
The action of a pendulum of \qty{1.00}{m} that goes from the lowest point at $t = 0$ to $\theta = 0.50$ at $t = \qty{0.40}{s}$. (a) Trial motions $\theta = 0.50\,t/t_1 + a\sin(\pi t/t_1)$ for $a = 0$, $0.059$ and $0.12$ (ink), and the true motion (accent). (b) The action $S$ against $a$, lowest at $a = 0.059$ with \qty{26.59}{mJ.s}. The true motion has \qty{26.35}{mJ.s} (dashed), less than any member of the family.
:::

## The Euler-Lagrange equation is Newton's law

Apply @eq:var-euler-lagrange to $L(\theta, \dot\theta)$, with $t$ in place of $x$. The two derivatives are
$$ \frac{\partial L}{\partial\theta} = -mg\ell\sin\theta , \qquad \frac{\partial L}{\partial\dot\theta} = m\ell^2\dot\theta , $$
and the equation becomes
$$ m\ell^2\ddot\theta = -mg\ell\sin\theta . $$ {#eq:var-pendulum}
This is Newton's law for the turning of the bob. The left side is its moment of inertia about the pivot times its angular acceleration. The right side is the torque of its weight. A stationary action and the law of motion are two ways of saying the same thing.

The first integrals of @sec:var-euler-lagrange carry over too. $L$ holds no $t$, so @eq:var-first-integral-x gives
$$ \dot\theta\,\frac{\partial L}{\partial\dot\theta} - L = \tfrac12 m\ell^2\dot\theta^2 + mg\ell(1 - \cos\theta) = E . $$
The first integral is the energy, which stays the same. For the true motion $E = \tfrac12\times 0.200\times 1.00^2\times 1.64^2\ \unit{J} = \qty{0.269}{J}$; at $\theta = 0.50$ the bob has slowed to \qty{0.54}{rad/s}, and the two energies agree. A Lagrangian that held no $\theta$ would give a second first integral, @eq:var-first-integral-y, a momentum that stays the same. M3, Chapter 4, makes this link between a missing variable and a kept quantity its main subject.

Legendre's condition holds everywhere, since $\partial^2L/\partial\dot\theta^2 = m\ell^2 > 0$. For this short motion the action is a minimum, as @fig:var-action shows. For a motion longer than half a period of small swings, \qty{1.00}{s} here, it is not: the true motion is then a saddle, as @sec:var-euler-lagrange said. So the law of motion asks only that the action be stationary. The statement that the true motion makes the action stationary among all motions with the same ends is Hamilton's principle [@hamilton1834].

## Light and mechanics

Hamilton came to mechanics from the optics of rays, and the two fit closely. In the hot layer over the road a ray bends at the same rate everywhere and is a parabola, @eq:var-mirage-parabola. A thrown ball does the same in a field of uniform gravity. With the ray, the index plays the part of the speed of the ball. M3, Chapter 3, builds mechanics on the action, with the oscillator, the kinetic focus and the link to quantum mechanics. Here it is enough to see that the method of this chapter covers both light and motion.

::: check chk:var-action
1. A body of mass $m$ on a spring of stiffness $k$ has $L = \tfrac12 m\dot x^2 - \tfrac12 kx^2$. Find its Euler-Lagrange equation and its first integral.
2. Explain why the steady turning $\theta = 0.50\,t/t_1$ gives a larger action than the true motion.
3. Find the time $t_1$ at which the action of the small swings of a pendulum of \qty{0.25}{m} stops being a minimum.
:::
