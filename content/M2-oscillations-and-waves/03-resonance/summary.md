---
title: Summary
---

- A driven oscillator obeys $m\ddot{x} + b\dot{x} + kx = F_0\cos\omega t$, or $\ddot{x} + \gamma\dot{x} + \omega_0^2x = (F_0/m)\cos\omega t$. The equation is linear, so every solution is one particular solution plus a free motion of Chapter 2.
- With the complex force $F_0e^{i\omega t}$, the trial $\tilde{x}e^{i\omega t}$ gives the complex amplitude $\tilde{x} = (F_0/m)/(\omega_0^2 - \omega^2 + i\gamma\omega) = Ae^{-i\delta}$. The steady state is $x = A\cos(\omega t - \delta)$, at the frequency of the drive.
- The free part of the motion, the transient, dies away as $e^{-\gamma t/2}$. What remains, the steady state, does not depend on the start.
- In units of the static stretch $F_0/k$ and of $\omega_0$, $A/(F_0/k) = 1/\sqrt{(1 - u^2)^2 + u^2/Q^2}$ and $\tan\delta = (u/Q)/(1 - u^2)$, with $u = \omega/\omega_0$. Only $u$ and $Q$ appear.
- The spring, drag and inertia terms of the equation, drawn in the complex plane, close a triangle with the force. The lag $\delta$ is the angle of the force from $\tilde{x}$.
- Well below resonance the spring balances the drive: $A \approx F_0/k$ and $\delta \approx 0$. At $\omega_0$ the spring and inertia cancel, and the drag by itself balances the drive: $A = Q\,F_0/k$ and $\delta = 90^\circ$. Well above resonance the inertia balances the drive: $A \approx F_0/m\omega^2$ and $\delta \approx 180^\circ$.
- The amplitude peaks at $\omega_0\sqrt{1 - 1/2Q^2}$ with the height $Q/\sqrt{1 - 1/4Q^2}$ times $F_0/k$, and has no peak for $Q \le 1/\sqrt{2}$. The velocity amplitude and the power peak at exactly $\omega_0$.
- The mean power that the drive gives is $\langle P\rangle = \tfrac12F_0\omega A\sin\delta = \tfrac12b\omega^2A^2$, the power that the drag takes. Its peak is $F_0^2/2b$, at $\omega_0$.
- The power is half of its peak at $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2/4} \pm \gamma/2$, where the lag is $45^\circ$ and $135^\circ$. The width of the resonance is exactly $\Delta\omega = \gamma = \omega_0/Q$, so $Q = f_0/\Delta f$ gives a second way to measure $Q$.
- Near a sharp peak the power curve is the Lorentzian $(\gamma/2)^2/((\omega - \omega_0)^2 + (\gamma/2)^2)$.
- A quartz watch fork at $\qty{32768}{Hz}$ has a width of about $\qty{1.2}{Hz}$ in vacuum, $Q \approx 2.7\times10^4$, and about $\qty{4.3}{Hz}$ in air.
- Switched on at resonance from rest, the motion grows inside the envelope $Q(F_0/k)(1 - e^{-\gamma t/2})$ and reaches 63 % of the steady amplitude at $t = 2Q/\omega_0$. Off resonance the transient beats with the steady state at $|\omega - \omega_\mathrm{d}|$ before it dies away.
- A sharp resonance is a slow one: the width times the decay time of the energy is $\Delta\omega\,\tau = 1$. A wine glass with $Q = 1000$ at $\qty{800}{Hz}$ has a width of $\qty{0.8}{Hz}$ and needs about $\qty{0.4}{s}$ to respond.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F_0$ | the amplitude of the driving force | @sec:rsn-driven |
| $\omega$ | the angular frequency of the drive | @sec:rsn-driven |
| $\tilde{x}$ | the complex amplitude of the steady state | @sec:rsn-driven |
| $\delta$ | the phase lag of the motion behind the drive | @sec:rsn-driven |
| $u$ | the drive frequency in units of $\omega_0$ | @sec:rsn-driven |
| $\langle P\rangle$ | the mean power that the drive gives | @sec:rsn-power |
| $P_\mathrm{max}$ | the mean power at $\omega_0$ | @sec:rsn-power |
| $\omega_\pm$ | the half-power points | @sec:rsn-power |
| $\Delta\omega$ | the full width of a resonance at half power | @sec:rsn-power |
