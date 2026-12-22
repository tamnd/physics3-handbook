---
title: Summary
---

- A force that pulls a body back toward a position of equilibrium is a restoring force. When its size is proportional to the displacement, the motion is simple harmonic: $\ddot{x} = -\omega_0^2 x$, with $\omega_0 = \sqrt{k/m}$ for a body on a spring. Near a stable equilibrium almost every restoring force is close to linear, so the equation describes the small motions of almost every system.
- On a vertical spring, gravity moves the position of equilibrium down by $\Delta = mg/k$ and does not change the motion about it. The period is $T = 2\pi\sqrt{\Delta/g}$.
- The period does not depend on the amplitude, because the equation is linear. Units say the same: a time made from $m$, $k$ and a length cannot contain the length. Both arguments fail for a pendulum and for a spring with a force in $x^3$.
- The solution is $x = A\cos(\omega_0 t - \varphi)$, with the amplitude $A$, the angular frequency $\omega_0 = 2\pi f = 2\pi/T$ and the phase constant $\varphi$. The phase constant is a time in units of $T/2\pi$, not an angle in space.
- The position $x_0$ and the velocity $v_0$ at one time fix the motion: $A = \sqrt{x_0^2 + (v_0/\omega_0)^2}$, with the signs of $x_0$ and $v_0$ to choose $\varphi$. The energy of the difference of two solutions shows that there is no other solution.
- The oscillator is the shadow of a point that goes round the circle of reference. The velocity is a quarter period ahead of the position and has the amplitude $A\omega_0$. The acceleration is $-\omega_0^2 x$, always opposite to the displacement.
- The energy is $E = \tfrac12 kA^2$ and is constant. The kinetic and the potential energy swing between $0$ and $E$ at twice the frequency of the motion, and each has the mean $\tfrac12 E$ over a period.
- The complex amplitude $\tilde{x} = Ae^{-i\varphi}$ holds the amplitude and the phase in one number, and $x = \operatorname{Re}(\tilde{x}e^{i\omega_0 t})$. A time derivative multiplies $\tilde{x}$ by $i\omega_0$. Oscillations of one frequency add as arrows. For products, take the real parts first.
- The method of the chapter: choose a coordinate, find the equilibrium, keep the first power of the displacement, and divide the stiffness by the inertia. It gives $g/L$ for a pendulum, $mgd/I$ for a physical pendulum, $g/h$ for a floating body, $v^2 A_\mathrm{n}/(V\ell)$ for the air in a bottle and $k/\mu$ for a molecule.
- A pendulum is simple harmonic only for small swings. At $60^\circ$ its period is 7 percent longer than $2\pi\sqrt{L/g}$.
- A spring of mass $m_\mathrm{s}$ adds the effective mass $m_\mathrm{eff} = m_\mathrm{s}/3$ to its load. A plot of $T^2$ against the hanging mass is a straight line with the slope $4\pi^2/k$, which meets the mass axis at $-m_\mathrm{eff}$. A restoring force that is not linear shows up as a curve in this plot, and a small swing feels the local slope $\mathrm{d}F/\mathrm{d}x$ of the force.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega_0$ | the natural angular frequency | @sec:sho-restoring-force |
| $\Delta$ | the stretch of a hanging spring at rest | @sec:sho-restoring-force |
| $A$ | the amplitude | @sec:sho-solution |
| $\varphi$ | the phase constant | @sec:sho-solution |
| $C$ | the coefficient of the cosine term | @sec:sho-solution |
| $S$ | the coefficient of the sine term | @sec:sho-solution |
| $x_0$ | the position at $t = 0$ | @sec:sho-solution |
| $v_0$ | the velocity at $t = 0$ | @sec:sho-solution |
| $E$ | the energy of the oscillator | @sec:sho-energy |
| $\langle g \rangle$ | the mean of $g$ over one period | @sec:sho-energy |
| $\tilde{x}$ | the complex amplitude | @sec:sho-complex |
| $T_0$ | the period of a pendulum at small amplitude | @sec:sho-examples |
| $\theta_0$ | the amplitude of a pendulum | @sec:sho-examples |
| $r_\mathrm{g}$ | the radius of gyration | @sec:sho-examples |
| $\mu$ | the reduced mass | @sec:sho-examples |
| $m_\mathrm{s}$ | the mass of a spring | @sec:sho-phone-spring |
| $m_\mathrm{eff}$ | the effective mass of a spring | @sec:sho-phone-spring |
