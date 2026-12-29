---
title: Summary
---

- Three turns place a body with a fixed point: $\phi$ about $z$, $\theta$ about the line of nodes $n$, and $\psi$ about the axis $\mathbf{e}_3$. The matrix is $\mathsf{R} = \mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)\,\mathsf{R}_z(\psi)$, and its third column is $\mathbf{e}_3 = (\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$.
- On a top, $\theta$ is the tilt. A change of $\phi$ is the precession, a change of $\theta$ the nutation, and a change of $\psi$ the spin.
- The rates add as $\boldsymbol\omega = \dot\phi\,\hat{\mathbf{z}} + \dot\theta\,\mathbf{n} + \dot\psi\,\mathbf{e}_3$. In body axes $\omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta$ and $\omega_3 = \dot\phi\cos\theta + \dot\psi$. The model top at 100 turns a second, precessing at \qty{1.044}{rad/s} at $30^\circ$, has $\boldsymbol\omega$ within $0.048^\circ$ of its axis.
- The map from the rates to $\boldsymbol\omega$ has the determinant $-\sin\theta$. At $\theta = 0$ only $\phi + \psi$ counts. This is the gimbal lock of a gyroscope whose rotor axis lines up with its outer axis.
- The heavy symmetric top has $\mathcal{L} = \tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta) + \tfrac12 I_3(\dot\psi + \dot\phi\cos\theta)^2 - mgl\cos\theta$, with $I_1$ about the tip. The model top, a disc of \qty{50}{g} and \qty{3.0}{cm} with its centre \qty{3.0}{cm} up, has $I_3 = \qty{2.25e-5}{kg m^2}$, $I_1 = \qty{5.625e-5}{kg m^2}$ and $mgl = \qty{0.01471}{J}$.
- The angles $\phi$ and $\psi$ are cyclic. $p_\psi = I_3\omega_3 = \mathbf{L}\cdot\mathbf{e}_3$ and $p_\phi = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta = L_z$ stay constant, because the torque $mgl\sin\theta\,\mathbf{n}$ is level and at right angles to the axis. The energy $E$ is constant too.
- With $E' = E - p_\psi^2/2I_3$, the tilt obeys $E' = \tfrac12 I_1\dot\theta^2 + V(\theta)$, with $V = (p_\phi - p_\psi\cos\theta)^2/(2I_1\sin^2\theta) + mgl\cos\theta$. It swings between two turning points where $V = E'$.
- In $u = \cos\theta$, $\dot u^2 = f(u)$ is a cubic with two roots in $[-1, 1]$ and one above $1$. A top let go at rest starts at its upper turning point. At 20 turns a second the model top dips from $30^\circ$ to $38.06^\circ$ and nods every \qty{0.153}{s}. At 100 turns a second it dips $0.240^\circ$, close to $2I_1\,mgl\sin\theta/(I_3\omega_3)^2$.
- Steady precession needs $I_1\cos\theta\,\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$. Two rates exist for $\theta < 90^\circ$ when $\omega_3 \ge 2\sqrt{I_1\,mgl\cos\theta}/I_3$. Their product is $mgl/(I_1\cos\theta)$.
- For a fast top the slow rate is $mgl/(I_3\omega_3)$, the rate of M1, and the fast rate is $L/I_1$, the free wobble with $\mathbf{L}$ vertical. The model top at 100 turns a second at $30^\circ$ goes round in \qty{6.017}{s}, and the rule of M1 is $0.36\%$ low. With a level axle the rule of M1 is exact.
- Twice the spin gives about half the slow rate and twice the fast one. A top let go at rest goes round at a mean rate close to the slow one.
- The axis goes round at $\dot\phi = (b - au)/(1 - u^2)$, which changes sign only at $u = b/a$. If $b/a$ lies between the turning points, the axis draws loops; at the upper turning point, cusps; outside, waves. A top let go at rest draws cusps. The mean rate hardly depends on the start: 5.64, 5.72 and \qty{5.76}{rad/s} for the model top at 20 turns a second, against the steady \qty{5.78}{rad/s}.
- A fast top let go at rest nods at $a = I_3\omega_3/I_1$, the rate of the free wobble. Its rate $\dot\phi = (mgl/I_3\omega_3)(1 - \cos at)$ swings between zero and twice the slow rate, and the end of the axis draws a cycloid. Friction damps the nod, and the steady precession is left.
- A top stands upright, a sleeping top, when $I_3^2\omega_3^2 > 4I_1\,mgl$, \qty{80.86}{rad/s} or 12.87 turns a second for the model top. Below that spin a small tilt grows at $\gamma = \sqrt{4I_1\,mgl - I_3^2\omega_3^2}/2I_1$, and the top wakes.
- The Sun and the Moon pull on the bulge of the Earth with the mean potential $-(3GM/4r^3)(C - A)\cos^2\varepsilon$. The axis goes round backward at $\Omega = (3GM/2r^3\omega)H\cos\varepsilon$: \qty{15.95}{″/yr} from the Sun and \qty{34.36}{″/yr} from the Moon, \qty{50.31}{″/yr} in all, against \qty{50.385}{″/yr} of the IAU model.
- The value of $H$ is fitted to the precession. With $J_2$ it gives $C/(M_\oplus R_\mathrm{e}^2) = 0.3307$, below the $0.4$ of a uniform ball, so the Earth is denser toward its centre.
- The pole of the Moon's orbit circles the pole of the ecliptic at $i = 5.145^\circ$ in 18.6 years, and the axis nods with that period: $\Delta\varepsilon = \Omega_\mathrm{m}\sin i/\nu = \qty{9.13}{″}$ and $\Delta\phi = 2\Delta\varepsilon\cot2\varepsilon = \qty{17.09}{″}$, against \qty{9.205}{″} and \qty{17.206}{″} of the IAU.
- The IERS measures the celestial pole with radio telescopes. Since 2000 it has kept within 1.3 milliseconds of arc of the IAU model, with a root mean square near 0.2 milliseconds of arc. What is left includes the free core nutation, a backward circle of about 0.14 milliseconds of arc and 437 days.
- A level gyroscope precesses at exactly $mgl/(I_3\omega_3)$. A toy whose spin is read from its hum and whose turns are timed on film gives $\Omega$ on a line through zero against $1/\omega_3$, with the slope $mgl/I_3$.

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
| $x$ | $u_0 - u$, the drop of $\cos\theta$ below its start | @sec:gyr-nutation |
| $\Delta$ | the depth of the nod of a fast top in $u$ | @sec:gyr-nutation |
| $\gamma$ | the growth rate of the tilt of a top too slow to sleep | @sec:gyr-nutation |
| $C$ | the moment of the Earth about its axis | @sec:gyr-earth |
| $A$ | the moment of the Earth about a line in its equator | @sec:gyr-earth |
| $H$ | the dynamical flattening $(C - A)/C$ | @sec:gyr-earth |
| $\chi$ | the angle from the axis of the Earth to the Sun or the Moon | @sec:gyr-earth |
| $\varepsilon$ | the tilt of the axis of the Earth from the pole of the ecliptic | @sec:gyr-earth |
| $\Omega$ | the rate of precession of the axis of the Earth | @sec:gyr-earth |
| $\Omega_\odot$ | the share of the Sun in $\Omega$ | @sec:gyr-earth |
| $\Omega_\mathrm{m}$ | the share of the Moon in $\Omega$ | @sec:gyr-earth |
| $n_\odot$ | the rate of the Sun round the Earth | @sec:gyr-earth |
| $n_\mathrm{m}$ | the rate of the Moon round the Earth | @sec:gyr-earth |
| $\mu$ | the mass of the Moon over the mass of the Earth | @sec:gyr-earth |
| $J_2$ | $(C - A)/(M_\oplus R_\mathrm{e}^2)$, from the field of gravity | @sec:gyr-earth |
| $i$ | the tilt of the Moon's orbit to the ecliptic | @sec:gyr-earth |
| $N$ | the direction of the pole of the Moon's orbit round the pole of the ecliptic | @sec:gyr-earth |
| $\nu$ | the rate of that pole, once in 18.6 years | @sec:gyr-earth |
| $\Delta\varepsilon$ | the swing of the tilt of the Earth in the nod of 18.6 years | @sec:gyr-earth |
| $\Delta\phi$ | the swing of the turn round the pole of the ecliptic in that nod | @sec:gyr-earth |
| $X$, $Y$ | the offsets of the celestial pole | @sec:gyr-earth |
| $\mathrm{d}X$, $\mathrm{d}Y$ | the offsets of the measured pole from the IAU model | @sec:gyr-earth |
| $\Omega_\mathrm{n}$ | the longitude of the node of the Moon's orbit | @sec:gyr-earth |
| $f$ | the spin in turns a second | @sec:gyr-gyroscope-lab |
| $T$ | the period of a turn round the tower | @sec:gyr-gyroscope-lab |
| $T_k$ | the period of turn $k$ on the film | @sec:gyr-gyroscope-lab |
| $s$ | the slope of $\Omega$ against $1/\omega_3$ | @sec:gyr-gyroscope-lab |
| $\delta$ | the sag of the axle below the level | @sec:gyr-gyroscope-lab |
