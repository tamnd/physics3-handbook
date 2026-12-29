---
title: Summary
---

- A rigid body has six degrees of freedom. Its points are at $\mathbf{r} = \mathbf{r}_C + \mathsf{R}\,\mathbf{s}$, with fixed body coordinates $\mathbf{s}$ and a rotation matrix $\mathsf{R}$ that obeys $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{1}$ and $\det\mathsf{R} = 1$.
- The matrix $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T}$ is antisymmetric, so its three entries form one vector $\boldsymbol\omega$. Every point moves with $\mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$, and $\boldsymbol\omega$ is the same for every choice of $C$.
- Angular velocities add, $\boldsymbol\omega = \boldsymbol\Omega + \boldsymbol\omega_\mathrm{rel}$, while finite turns do not commute. A wheel of \qty{0.30}{m} at \qty{15}{m/s} in a bend of \qty{50}{m} has $\boldsymbol\omega = (0, 50, 0.30)\,\unit{rad/s}$. Its line of rest meets the axis of the bend at the height of the hub.
- Chasles's theorem: at each instant a body turns about one line and slides along it, with the pitch $p = \boldsymbol\omega\cdot\mathbf{v}_C/\omega^2$. The line lies at $\boldsymbol\omega\times\mathbf{v}_C/\omega^2$ from $C$.
- About a fixed point the kinetic energy is $K = \tfrac12\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$, with $I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j)$. The angular momentum is $\mathbf{L} = \partial K/\partial\boldsymbol\omega = \mathsf{I}\boldsymbol\omega$, and $K = \tfrac12\boldsymbol\omega\cdot\mathbf{L}$.
- In body axes $\mathsf{I}$ is constant, and in room axes it is $\mathsf{R}\,\mathsf{I}_\mathrm{b}\mathsf{R}^\mathsf{T}$. A grinder disc of \qty{0.10}{kg} and \qty{62.5}{mm} turns at 11 000 turns per minute, mounted $1.0^\circ$ crooked. Its $\mathbf{L}$ is $0.50^\circ$ off the shaft, and it needs a turning torque of \qty{2.26}{N m}.
- In the principal axes $K = \tfrac12\sum I_i\omega_i^2$ and $L_i = I_i\omega_i$. A free body spins steadily only about a principal axis.
- Each principal moment is at most the sum of the other two, since $I_1 + I_2 - I_3 = 2\sum m\,x_3^2$. The phone has $I_1 + I_2 = \qty{3.852e-4}{kg m^2}$ against $I_3 = \qty{3.835e-4}{kg m^2}$.
- The normal to a mirror plane is a principal axis. An axis of turning by $120^\circ$ or less is a principal axis with two equal moments across it. A cube has $Ma^2/6$ about every line through its centre.
- About a point $O$ with the centre of mass at $\mathbf{d}$, $I^O_{ij} = I^\mathrm{cm}_{ij} + M(d^2\delta_{ij} - d_id_j)$. About a corner of its face the phone has the moments $1.125\times10^{-4}$, $1.423\times10^{-3}$ and \qty{1.534e-3}{kg m^2}, the least about an axis $21.8^\circ$ from the long edge.
- In general motion $K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12\boldsymbol\omega\cdot\mathsf{I}_\mathrm{cm}\boldsymbol\omega$. For a given $L$, $K = \sum L_i^2/2I_i$ lies between $L^2/2I_3$ and $L^2/2I_1$, and $\omega_i = \partial K/\partial L_i$.
- The book tossed with $L = \qty{0.020}{kg m^2/s}$ has \qty{0.101}{J} at \qty{10.1}{rad/s} about its spine and \qty{0.035}{J} at \qty{3.5}{rad/s} through its pages.
- In a free body the tip of $\mathbf{L}$ runs where the sphere of radius $L$ crosses the energy ellipsoid. The paths are loops round axes 1 and 3, split by two curves that cross at axis 2 when $L^2 = 2KI_2$.
- Poinsot: the ellipsoid of inertia $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega = 2K$ rolls without slipping on a fixed plane at right angles to $\mathbf{L}$, at the distance $2K/L$ from the centre.
- Seen in body axes, $(\mathrm{d}\mathbf{L}/\mathrm{d}t)_\mathrm{body} + \boldsymbol\omega\times\mathbf{L} = \boldsymbol\tau$. In the principal axes this gives Euler's equations, $I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3 + \tau_1$ and its two cyclic partners. With no torque they keep $K$ and $L^2$ the same.
- A small wobble about axis 1 or axis 3 swings, and one about axis 2 grows as $\mathrm{e}^{\lambda t}$ with $\lambda = \Omega\sqrt{(I_2 - I_1)(I_3 - I_2)/(I_1I_3)}$. The phone at \qty{10}{rad/s} has $\lambda = \qty{7.77}{s^-1}$, and its wobble grows tenfold in \qty{0.30}{s}.
- The time between two flips is $T \approx (2/\lambda)\ln(4/k')$. The opening toss has $k' = 0.00767$ and $T = \qty{1.610}{s}$. Each tenfold drop of the start wobble adds only \qty{0.59}{s}. A wing nut in space flips in the same way.
- A free symmetric top with the moments $I$, $I$, $I_3$ wobbles in the body at $\Omega_\mathrm{b} = (I_3 - I)\,\omega_3/I$. In the room its axis goes round $\mathbf{L}$ at $\Omega_\mathrm{s} = L/I$, and $\mathbf{e}_3$, $\boldsymbol\omega$ and $\mathbf{L}$ stay in one plane.
- The body cone rolls on the space cone along the line of $\boldsymbol\omega$, with $\tan\theta_\omega = (I_3/I)\tan\theta$. A plate spinning at \qty{12}{rad/s} with its axis $5.0^\circ$ from $\mathbf{L}$ wobbles at \qty{24.09}{rad/s} in the room.
- A rigid Earth with $H = 3.273795\times10^{-3}$ would wobble every 304.5 sidereal days. The real wobble, found by Chandler in 1891, has a period of 433 days, because the Earth yields and its oceans move. It beats with a yearly circle every 6.4 years.
- A phone records a flip only if the flip comes within the flight and the gyroscope does not clip. That needs a spin of 20 to \qty{30}{rad/s} and a rise of about half a metre. The sums $g_\pm = \omega_z \pm c\,\omega_y$ grow and shrink as $\mathrm{e}^{\pm\lambda t}$, and their product stays the same.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{R}$ | the rotation matrix from body axes to room axes | @sec:rgd-angular-velocity |
| $\mathbf{s}$ | the fixed coordinates of a point of the body in body axes | @sec:rgd-angular-velocity |
| $\mathsf{W}$ | the antisymmetric matrix $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T}$ | @sec:rgd-angular-velocity |
| $\boldsymbol\omega_\mathrm{rel}$ | the angular velocity of a body relative to a turning frame | @sec:rgd-angular-velocity |
| $p$ | the pitch of the screw axis | @sec:rgd-angular-velocity |
| $\mathsf{I}$ | the inertia tensor | @sec:rgd-inertia-tensor |
| $I_{ij}$ | the entry of $\mathsf{I}$ in row $i$ and column $j$ | @sec:rgd-inertia-tensor |
| $\mathsf{I}_\mathrm{b}$ | the inertia tensor in body axes | @sec:rgd-inertia-tensor |
| $I_1$, $I_2$, $I_3$ | the principal moments of inertia, $I_1 \le I_2 \le I_3$ | @sec:rgd-principal-axes |
| $\mathbf{d}$ | the place of the centre of mass seen from the point $O$ | @sec:rgd-principal-axes |
| $I^O_{ij}$ | the entries of the inertia tensor about the point $O$ | @sec:rgd-principal-axes |
| $\boldsymbol{\tau}$ | the torque about the centre of mass or the fixed point | @sec:rgd-euler-equations |
| $\Omega$ | the rate of the steady spin about one principal axis | @sec:rgd-intermediate-axis |
| $\eta_i$ | a small part of $\boldsymbol\omega$ across the axis of the spin | @sec:rgd-intermediate-axis |
| $\lambda$ | the growth rate of a wobble about the middle axis | @sec:rgd-intermediate-axis |
| $\varepsilon$ | the start wobble as a share of $\Omega$ | @sec:rgd-intermediate-axis |
| $k'$ | the constant of the start wobble in the time between flips | @sec:rgd-intermediate-axis |
| $T$ | the time between two flips | @sec:rgd-intermediate-axis |
| $I$ | the equal moment across the axis of a symmetric top | @sec:rgd-free-top |
| $\mathbf{e}_3$ | the unit vector along the axis of a symmetric top | @sec:rgd-free-top |
| $\Omega_\mathrm{b}$ | the rate of the wobble seen in the body | @sec:rgd-free-top |
| $\Omega_\mathrm{s}$ | the rate at which the axis goes round $\mathbf{L}$ in the room | @sec:rgd-free-top |
| $\theta$ | the angle between the axis and $\mathbf{L}$ | @sec:rgd-free-top |
| $\theta_\omega$ | the angle between the axis and $\boldsymbol\omega$ | @sec:rgd-free-top |
| $H$ | the dynamical flattening $(I_3 - I)/I_3$ of the Earth | @sec:rgd-free-top |
| $g_\pm$ | the two sums $\omega_z \pm c\,\omega_y$ of a record | @sec:rgd-racket-lab |
| $c$ | the weight of $\omega_y$ in $g_\pm$ | @sec:rgd-racket-lab |
