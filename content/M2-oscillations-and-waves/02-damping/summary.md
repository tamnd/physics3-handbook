---
title: Summary
---

- Every real oscillator loses energy to forces that oppose its motion: friction, the drag of air or oil, the sound it sends out. This loss is damping. If each swing keeps the same fraction of the amplitude of the swing before, the amplitude falls exponentially, and $\ln A$ against time is a straight line.
- The drag of air on a swinging body is seldom linear in the speed. A linear drag $-b\dot{x}$ is still the standard model: it fits oil dampers, eddy current brakes and resistors, it keeps the equation linear, and it describes any weak loss on average over a cycle.
- With linear drag the equation of motion is $m\ddot{x} + b\dot{x} + kx = 0$, or $\ddot{x} + \gamma\dot{x} + \omega_0^2x = 0$, with the damping rate $\gamma = b/m$ and $\omega_0 = \sqrt{k/m}$.
- The trial $x = e^{st}$ turns the equation into $s^2 + \gamma s + \omega_0^2 = 0$, with the roots $s_\pm = -\gamma/2 \pm \sqrt{\gamma^2/4 - \omega_0^2}$.
- For $\gamma < 2\omega_0$ (underdamped motion, weak damping) the roots are complex, and $x = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi)$ with $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4}$. The curves $\pm Ae^{-\gamma t/2}$ are the envelope. The roots lie on the circle $|s| = \omega_0$.
- Damping changes the period only at second order, $\omega_\mathrm{d}/\omega_0 \approx 1 - \gamma^2/8\omega_0^2$. An oscillator that loses almost half its amplitude in each period has a period only 0.5 % longer.
- For $\gamma > 2\omega_0$ (overdamped motion, strong damping) both roots are real and negative, and the motion creeps back with no oscillation, at the slow rate $\omega_0^2/\gamma$ for $\gamma \gg \omega_0$. The more damping, the slower the return.
- At critical damping, $\gamma = 2\omega_0$ or $b = b_\mathrm{c} = 2\sqrt{km}$, the motion is $x = (C + Dt)e^{-\omega_0t}$. It is the fastest return to rest without an overshoot: $\omega_0t_\mathrm{s} = 5.83$ for a band of 2 %. A little less damping, $\gamma \approx 1.56\,\omega_0$, settles in $3.6/\omega_0$ with an overshoot as large as the band.
- Door closers and meters are set near critical damping. Passenger cars use about 0.3 of the critical damping, for comfort, and settle after about one bounce.
- The energy falls at the rate $\mathrm{d}E/\mathrm{d}t = -b\dot{x}^2$, and on average $E \approx E_0e^{-\gamma t}$, with the decay time $\tau = 1/\gamma$.
- The quality factor is $Q = \omega_0/\gamma = \omega_0\tau$. In $Q$ cycles the amplitude falls to $e^{-\pi} = 4.3\,\%$. For weak damping $Q \approx 2\pi E/\Delta E$, where $\Delta E$ is the energy lost in one cycle, good to about $\pi/Q$.
- The logarithmic decrement is $\Lambda = \ln(x_n/x_{n+1}) = \gamma T_\mathrm{d}/2 \approx \pi/Q$. A straight-line fit of $\ln x_n$ against $n$ gives it from a whole trace.
- $Q$ ranges from 0.5 for a door closer and 1.7 for a car to $10^4$ for a quartz fork in vacuum. It reaches $2 \times 10^9$ for the fibres of a LIGO mirror and $5 \times 10^9$ for a superconducting cavity. It belongs to the whole oscillator, not only to its material.
- Dry friction of constant size $F_\mathrm{f}$ takes the same amount, $2F_\mathrm{f}/k$, off each turning point. The envelope is a straight line, the period does not change, and the motion stops in the dead zone $|x| \le x_\mathrm{f} = F_\mathrm{f}/k$ after a finite number of swings.
- Quadratic drag $-B\dot{x}|\dot{x}|$ takes $\tfrac83 B\omega_0^2A^3$ in a cycle. Then $\mathrm{d}A/\mathrm{d}t = -\kappa A^2$ with $\kappa = 4B\omega_0/3\pi m$, and $1/A = 1/A_0 + \kappa t$: each halving of the amplitude takes twice as long as the one before.
- A loss per cycle that grows as $A^p$ gives $Q \propto A^{2-p}$. Only linear drag has a $Q$ that does not depend on the amplitude. A straight line on a plot of $A$, $\ln A$ or $1/A$ against time names the force: dry friction, linear drag or quadratic drag.
- In the lab, simulated readings of a bottle of sand on a thread give $Q \approx 620$ in air, with a small quadratic part that the residuals reveal. In water $1/A$ is straight, and the slope gives $C_\mathrm{D} \approx 1.3$. The period in water is 1.8 times the period in air, because of the buoyancy and the added mass of the water.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\gamma$ | the damping rate | @sec:dmp-equation |
| $\omega_\mathrm{d}$ | the angular frequency of a damped oscillator | @sec:dmp-equation |
| $T_\mathrm{d}$ | the period of a damped oscillator | @sec:dmp-equation |
| $b_\mathrm{c}$ | the drag constant of critical damping | @sec:dmp-regimes |
| $\tau$ | the decay time of the energy of an oscillator | @sec:dmp-energy-q |
| $Q$ | the quality factor of an oscillator | @sec:dmp-energy-q |
| $\Lambda$ | the logarithmic decrement | @sec:dmp-energy-q |
| $x_\mathrm{f}$ | the half width of the dead zone of dry friction, $F_\mathrm{f}/k$ | @sec:dmp-friction-laws |
| $\kappa$ | the constant of the envelope under quadratic drag | @sec:dmp-friction-laws |
| $m_\mathrm{a}$ | the added mass of a body in a fluid | @sec:dmp-decay-lab |
