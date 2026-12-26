---
title: Summary
---

- D'Alembert's principle in generalized coordinates still holds the acceleration of every particle. Two facts about velocities, $\partial\dot{\mathbf{r}}_i/\partial\dot q_j = \partial\mathbf{r}_i/\partial q_j$ and the swap of $\mathrm{d}/\mathrm{d}t$ with $\partial/\partial q_j$, turn its inertial terms into derivatives of the kinetic energy.
- For holonomic constraints, $\frac{\mathrm{d}}{\mathrm{d}t}(\partial K/\partial\dot q_j) - \partial K/\partial q_j = Q_j$, one equation for each coordinate, with no force of constraint. The constraints may move.
- When the applied forces come from a potential energy $U$, the Lagrangian $\mathcal{L} = K - U$ gives Lagrange's equations, $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}/\partial\dot q_j) - \partial\mathcal{L}/\partial q_j = 0$. In Cartesian coordinates they are Newton's second law.
- The Lagrangian has the unit of energy but is not the energy. Adding the rate of any function $F(q, t)$ to it gives the same equations, so a system has many Lagrangians.
- The recipe: choose coordinates, write the positions, $K$ and $U$, form $\mathcal{L}$, differentiate, and check the units and a limit. A body that turns adds $\tfrac12 I_\mathrm{cm}\omega^2$ to $K$.
- A ruler on a nail through one end swings with $\omega_0 = \sqrt{3g/(2l)}$. A bead on the parabola $y = x^2/(2a)$ swings like a pendulum of length $a$, with \qty{1.42}{s} for $a = \qty{0.50}{m}$.
- A heavy pulley adds half its mass to the masses that move: \qty{1.82}{m/s^2} instead of \qty{1.96}{m/s^2} for the Atwood machine with \qty{1.0}{kg}, \qty{1.5}{kg} and a disc of \qty{0.40}{kg}.
- A coordinate that does not appear in $\mathcal{L}$ gives a conserved quantity, $\partial\mathcal{L}/\partial\dot q_j$. For a pendulum on a sliding block it is the horizontal momentum, and the pendulum swings faster, with $\omega^2 = (g/l)(M + m)/M$.
- The double pendulum of two rulers has two equations of motion and no force at the bolt. Its small swings have two modes, at $0.856$ and $2.30$ times $\sqrt{g/l}$, or \qty{4.89}{rad/s} and \qty{13.1}{rad/s} for rulers of \qty{0.30}{m}. A push at its lower end moves the bolt the other way.
- At large angles two runs of the double pendulum that start one degree apart part within three seconds, though the equations are exact and the energy is kept.
- For a bead on a hoop that turns at the rate $\Omega$, the Lagrangian in the ground frame gives the effective potential $U_\mathrm{eff} = -mgR\cos\theta - \tfrac12 mR^2\Omega^2\sin^2\theta$, whose second term is the centrifugal potential. Its minima are the stable places of rest, and its curvature gives the frequency of small swings.
- Above $\Omega_\mathrm{c} = \sqrt{g/R}$ the bottom is unstable, and the bead rests at $\cos\theta_\mathrm{b} = g/(R\Omega^2)$ with $\omega = \Omega\sin\theta_\mathrm{b}$. A flyball governor works on this branch.
- To find a force of constraint, keep the coordinate that the constraint fixes and add $\lambda\,\partial f/\partial q_j$ to the right side of Lagrange's equations. The Lagrange multiplier $\lambda$ is found with the motion and gives the push.
- On a fixed hoop, a bead let go at the top feels the push $mg(2 + 3\cos\theta)$ toward the centre, the result of Newton's laws. A marble that rolls on a dome leaves it at $54.0^\circ$ from the top, later than sliding ice at $48.2^\circ$.
- The tension of a pendulum let go at $\theta_0$ is $T = mg(3\cos\theta - 2\cos\theta_0)$, \qty{1010}{N} at the bottom for a person of \qty{60}{kg} let go at $50^\circ$.
- Applied forces with no potential stay on the right side as $Q_j'$. Drag that grows with the speed comes from Rayleigh's dissipation function $\mathcal{F} = \tfrac12\sum_i b_i\dot r_i^2$, which adds $\partial\mathcal{F}/\partial\dot q_j$ to the left side.
- With fixed constraints, drag removes energy at the rate $\mathrm{d}E/\mathrm{d}t = -2\mathcal{F}$. Friction in the bolt of the rulers kills the fast mode about 250 times as fast as the slow one.
- The lab double pendulum of two rulers needs the holes and the mass of the joint in its model. With them, the model periods \qty{1.220}{s} and \qty{0.575}{s} match the simulated readings to under one percent.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{L}$ | the Lagrangian, $K - U$ | @sec:lag-from-dalembert |
| $p_x$ | the conserved quantity $\partial\mathcal{L}/\partial\dot x$ of the sliding support | @sec:lag-worked-systems |
| $\Delta$ | the difference $\theta_1 - \theta_2$ of the angles of a double pendulum | @sec:lag-worked-systems |
| $U_\mathrm{eff}$ | the effective potential of a bead on a turning hoop | @sec:lag-turning-hoop |
| $\Omega_\mathrm{c}$ | the rate $\sqrt{g/R}$ above which the bottom of the hoop is unstable | @sec:lag-turning-hoop |
| $\theta_\mathrm{b}$ | the angle of the tilted place of rest on the turning hoop | @sec:lag-turning-hoop |
| $\lambda$ | the Lagrange multiplier of a constraint $f = 0$ | @sec:lag-multipliers |
| $\mathcal{F}$ | Rayleigh's dissipation function, a power | @sec:lag-other-forces |
| $Q_j'$ | the generalized force of the applied forces with no potential | @sec:lag-other-forces |
| $\Gamma$ | the rate at which a normal mode loses its energy | @sec:lag-other-forces |
| $d$ | the distance between the holes of a lab ruler | @sec:lag-double-pendulum-lab |
| $m_\mathrm{j}$ | the mass of the bolt, nuts, spacer and bearing at the joint | @sec:lag-double-pendulum-lab |
