---
title: Summary
---

- The short collision. When the contact is short, the external forces give only a small impulse, and the total momentum is the same before and after the collision (@eq:momentum-1d). The kinetic energy is the same only in an elastic collision. In an inelastic collision some of it becomes internal energy, sound and vibration.
- Bodies that stick. In a perfectly inelastic collision both bodies move on with the velocity of the centre of mass (@eq:sticky). When body 2 is at rest, the fraction $m_2/(m_1 + m_2)$ of the kinetic energy is lost (@eq:sticky-energy-ratio). The momentum is never lost.
- Elastic collisions on a line. The momentum and the kinetic energy give two solutions: the bodies miss, or they collide as @eq:elastic-1d says. The relative velocity reverses (@eq:relative-velocity-reverses). Equal masses exchange their velocities. A light body bounces back from a heavy one.
- The coefficient of restitution. $e$ is the ratio of the relative speeds after and before the collision (@eq:restitution), from 0 for a sticky collision to 1 for an elastic one. A ball on a floor leaves with $e$ times its speed and rises to $e^2$ times its height (@eq:e-from-heights). The times between its bounces make a geometric series with the ratio $e$ (@eq:bounce-intervals), and the bounces end after the finite time $t_0(1 + e)/(1 - e)$ (@eq:total-bounce-time). The value of $e$ depends on both bodies, on the speed and on the temperature.
- The centre-of-mass frame. In the frame of the centre of mass the two bodies have equal and opposite momenta, $\pm\mu v_\text{rel}$, with the reduced mass $\mu = m_1 m_2/(m_1 + m_2)$ (@eq:reduced-mass). The kinetic energy is $\tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 \mu v_\text{rel}^2$ (@eq:k-cm-mu). An elastic collision reverses the velocities in this frame (@eq:elastic-cm). A collision with the coefficient $e$ turns $(1 - e^2)\,\tfrac12 \mu v_\text{rel}^2$ into other forms (@eq:energy-loss-e), and no collision can turn more than $\tfrac12 \mu v_\text{rel}^2$.
- Two bodies as one. The separation of two bodies that act only on each other moves like one body of mass $\mu$ under the same force (@eq:two-body). It gives the vibration of a molecule and the month of the Moon.
- Collisions in a plane. Momentum gives one equation for each component (@eq:momentum-2d), and the three momenta make a triangle. Two equal masses, one at rest, leave an elastic collision at a right angle, unless the collision is head on (@eq:right-angle).
- The velocity diagram. In the centre-of-mass frame an elastic collision only turns the velocities, by the scattering angle $\theta'$. Let body 2 be at rest and body 1 come in at the speed $v$. Then the final velocity of body 1 in the lab ends on a circle of radius $m_2 v/M$ around the tip of $\mathbf{v}_\mathrm{cm}$ (@eq:velocity-diagram). A heavy body that hits a light one turns by at most $\theta_\text{max}$, with $\sin\theta_\text{max} = m_2/m_1$ (@eq:max-scattering-angle). For smooth hard discs the impact parameter $b$ fixes the angle: $\cos(\theta'/2) = b/d$ (@eq:hard-disc-angle).
- Real collisions. The forces of contact are hundreds of times larger than the weight, so external forces can be neglected during a short collision. The mean force is the impulse divided by the contact time (@eq:mean-contact-force). The ballistic pendulum keeps momentum in the collision and mechanical energy in the swing (@eq:ballistic-pendulum).
- The gravity assist. A pass of a probe by a planet is an elastic collision in the frame of the planet. In the frame of the Sun the probe can gain up to twice the speed of the planet (@eq:gravity-assist-head-on), and the planet loses the same energy.
- The DART impact. With the recoil of the ejecta, the asteroid Dimorphos got about 3.5 times the momentum of DART (@eq:momentum-enhancement). The push follows from the measured change of the orbit period, $\Delta P/P = 3\Delta v/v$ (@eq:period-change-push).

@fig:summary-collisions puts the main results on one page.

::: figure fig:summary-collisions {fig=m1-07-summary-collisions width=1}
The chapter on one page. (a) The coefficient of restitution from 0 to 1: sticky, inelastic and elastic collisions, and the part $(1 - e^2)$ of the energy $\tfrac12 \mu v_\text{rel}^2$ that each kind loses. (b) The velocity diagram of an elastic collision with a body at rest: the circle around the tip of $\mathbf{v}_\mathrm{cm}$. (c) The two kinds of collision without contact or with debris: a gravity assist adds up to $2U$, and the ejecta of DART multiplied its push by $\beta$.
:::

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| velocities before and after a collision | $v_{1\mathrm{i}}, v_{1\mathrm{f}}$ | | m/s |
| velocity after a sticky collision | $v_\mathrm{f}$ | $(m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$ | m/s |
| coefficient of restitution | $e$ | $-(v_{2\mathrm{f}} - v_{1\mathrm{f}})/(v_{2\mathrm{i}} - v_{1\mathrm{i}})$ | 1 |
| relative velocity | $\mathbf{v}_\text{rel}$ | $\mathbf{v}_1 - \mathbf{v}_2$ | m/s |
| velocity in the centre-of-mass frame | $\mathbf{v}'$ | $\mathbf{v} - \mathbf{v}_\mathrm{cm}$ | m/s |
| reduced mass | $\mu$ | $m_1 m_2/(m_1 + m_2)$ | kg |
| kinetic energy available to a collision | $K_\text{rel}$ | $\tfrac12 \mu v_\text{rel}^2$ | J |
| time between bounces $n$ and $n + 1$ | $\tau_n$ | $2e^n t_0$ | s |
| impact parameter | $b$ | | m |
| scattering angle in the lab and in the centre-of-mass frame | $\theta_1, \theta'$ | $\tan\theta_1 = \sin\theta'/(\cos\theta' + m_1/m_2)$ | rad |
| mean force of a contact | $\bar{F}$ | $J/\Delta t$ | N |
| momentum enhancement factor | $\beta$ | $M\,\Delta v_T/(m U_T)$ | 1 |
