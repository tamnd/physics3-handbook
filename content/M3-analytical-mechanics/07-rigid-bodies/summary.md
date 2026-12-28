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
