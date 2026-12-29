---
title: Summary
---

- Three turns fix the way a body with a fixed point is turned: by $\phi$ about $z$, by $\theta$ about the line of nodes $n$, and by $\psi$ about the axis $\mathbf{e}_3$. The matrix is $\mathsf{R} = \mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)\,\mathsf{R}_z(\psi)$, and its third column is $\mathbf{e}_3 = (\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$.
- On a top, $\theta$ is the tilt, a change of $\phi$ is the precession, a change of $\theta$ the nutation, and a change of $\psi$ the spin.
- The rates add as $\boldsymbol\omega = \dot\phi\,\hat{\mathbf{z}} + \dot\theta\,\mathbf{n} + \dot\psi\,\mathbf{e}_3$. In body axes $\omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta$ and $\omega_3 = \dot\phi\cos\theta + \dot\psi$. The model top at 100 turns a second, precessing at \qty{1.044}{rad/s} at $30^\circ$, has $\boldsymbol\omega$ within $0.048^\circ$ of its axis.
- The map from the rates to $\boldsymbol\omega$ has the determinant $-\sin\theta$. At $\theta = 0$ only $\phi + \psi$ counts. This is the gimbal lock of a gyroscope whose rotor axis lines up with its outer axis.
- The heavy symmetric top has $\mathcal{L} = \tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta) + \tfrac12 I_3(\dot\psi + \dot\phi\cos\theta)^2 - mgl\cos\theta$, with $I_1$ about the tip. The model top, a disc of \qty{50}{g} and \qty{3.0}{cm} with its centre \qty{3.0}{cm} up, has $I_3 = \qty{2.25e-5}{kg m^2}$, $I_1 = \qty{5.625e-5}{kg m^2}$ and $mgl = \qty{0.01471}{J}$.
- The angles $\phi$ and $\psi$ are cyclic. $p_\psi = I_3\omega_3 = \mathbf{L}\cdot\mathbf{e}_3$ and $p_\phi = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta = L_z$ stay constant, because the torque $mgl\sin\theta\,\mathbf{n}$ is level and at right angles to the axis. The energy $E$ is constant too.
- With $E' = E - p_\psi^2/2I_3$, the tilt obeys $E' = \tfrac12 I_1\dot\theta^2 + V(\theta)$, with $V = (p_\phi - p_\psi\cos\theta)^2/(2I_1\sin^2\theta) + mgl\cos\theta$. It swings between two turning points where $V = E'$.
- In $u = \cos\theta$, $\dot u^2 = f(u)$ is a cubic with two roots in $[-1, 1]$ and one above $1$. A top let go at rest starts at its upper turning point. At 20 turns a second the model top dips from $30^\circ$ to $38.06^\circ$ and nods every \qty{0.153}{s}. At 100 turns a second it dips $0.240^\circ$, close to $2I_1\,mgl\sin\theta/(I_3\omega_3)^2$.
- Steady precession needs $I_1\cos\theta\,\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$. Two rates exist for $\theta < 90^\circ$ when $\omega_3 \ge 2\sqrt{I_1\,mgl\cos\theta}/I_3$. Their product is $mgl/(I_1\cos\theta)$.
- For a fast top the slow rate is $mgl/(I_3\omega_3)$, the rate of M1, and the fast rate is $L/I_1$, the free wobble with $\mathbf{L}$ vertical. The model top at 100 turns a second at $30^\circ$ goes round in \qty{6.017}{s}, and the rule of M1 is $0.36\%$ low. With a level axle the rule of M1 is exact.
- Twice the spin gives about half the slow rate and twice the fast one. A top let go at rest goes round at a mean rate close to the slow one.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\phi$, $\theta$, $\psi$ | the Euler angles: precession, tilt and spin | @sec:gyr-euler-angles |
| $n$, $\mathbf{n}$ | the line of nodes and the unit vector along it | @sec:gyr-euler-angles |
| $\mathsf{R}_z$, $\mathsf{R}_x$ | the turns about the axes $z$ and $x$ | @sec:gyr-euler-angles |
| $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ | the body axes, with $\mathbf{e}_3$ the axis of the top | @sec:gyr-euler-angles |
| $\omega_1$, $\omega_2$, $\omega_3$ | the components of $\boldsymbol\omega$ in body axes | @sec:gyr-euler-angles |
| $\theta_\omega$ | the angle between $\boldsymbol\omega$ and the axis | @sec:gyr-euler-angles |
| $I_1$, $I_3$ | the moments of the top about the tip, across and along the axis | @sec:gyr-lagrangian |
| $l$ | the distance from the tip to the centre of mass | @sec:gyr-lagrangian |
| $p_\phi$, $p_\psi$ | the conserved momenta, $L_z$ and $\mathbf{L}\cdot\mathbf{e}_3$ | @sec:gyr-lagrangian |
| $E$ | the energy of the top | @sec:gyr-lagrangian |
| $E'$ | the energy less the constant energy of the spin | @sec:gyr-effective |
| $V(\theta)$ | the effective potential of the tilt | @sec:gyr-effective |
| $\theta_1$, $\theta_2$ | the turning points of the tilt | @sec:gyr-effective |
| $u$ | $\cos\theta$ | @sec:gyr-effective |
| $f(u)$ | the cubic $\dot u^2$ | @sec:gyr-effective |
| $\alpha$, $\beta$, $a$, $b$ | $2E'/I_1$, $2mgl/I_1$, $p_\psi/I_1$ and $p_\phi/I_1$ | @sec:gyr-effective |
| $u_1$, $u_2$, $u_3$ | the roots of $f$, with $u_2 \le u_1 \le 1 < u_3$ | @sec:gyr-effective |
| $\lambda$ | $p_\psi^2/(4I_1\,mgl)$, for a top let go at rest | @sec:gyr-effective |
| $T_\theta$ | the period of the nod | @sec:gyr-effective |
| $\dot\phi_\pm$ | the fast and slow rates of steady precession | @sec:gyr-precession |
| $\omega_\mathrm{min}$ | the least spin for steady precession at a tilt | @sec:gyr-precession |
