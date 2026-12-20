---
title: Summary
---

- The flux of a coil through its own turns is proportional to its current: $\Phi_B = LI$. The self-inductance $L$ depends on the shape of the coil. Its unit is the henry, $\qty{1}{H} = \qty{1}{V s/A}$.
- A changing current gives the emf $\mathcal{E} = -L\,\mathrm{d}I/\mathrm{d}t$, and the voltage $L\,\mathrm{d}I/\mathrm{d}t$ across an ideal coil. A steady current gives no voltage, and the current of a coil cannot jump.
- A long solenoid has $L = \mu_0N^2A/\ell$. A short coil has less, by the Nagaoka factor. A toroid has $L = (\mu_0N^2h/2\pi)\ln(b/a)$.
- Two coils have the mutual inductance $M_{21} = \Phi_{21}/I_1$, and a changing current in one drives the emf $-M\,\mathrm{d}I_1/\mathrm{d}t$ in the other. $M_{12} = M_{21}$, and $M^2 \le L_1L_2$. Two coils that share all their flux, as in an ideal transformer, reach the bound, and $V_2/V_1 = N_2/N_1$.
- An LR circuit has the time constant $\tau = L/R$. After a battery is joined, the current grows as $(\mathcal{E}/R)(1 - e^{-t/\tau})$. With no battery, it dies away as $I_0e^{-t/\tau}$.
- When the current of a coil is broken, the coil drives it on, and the voltage can be thousands of volts: the spark of a switch. A diode across the coil gives the current a path and stops the spark.
- A coil with the current $I$ stores the energy $\tfrac12 LI^2$. The energy is in the magnetic field, with the energy density $u_B = B^2/(2\mu_0)$. A field of $\qty{1}{T}$ stores about $\qty{4e5}{J/m^3}$, ten thousand times the energy density of the largest electric field in air.
- In an LC circuit the charge oscillates as $q_0\cos(\omega_0t)$ with $\omega_0 = 1/\sqrt{LC}$, as a mass on a spring with $L$ for the mass and $1/C$ for the spring constant. The energy passes from the capacitor to the coil and back, and the sum stays the same.
- A resistance damps the swing at the rate $\gamma = R/(2L)$. For $\gamma < \omega_0$ the charge rings inside the envelope $e^{-\gamma t}$. At $R = 2\sqrt{L/C}$ it is critically damped and returns fastest with no overshoot. A larger $R$ makes a slow creep.
- The quality factor $Q = \omega_0L/R$ is $2\pi$ times the energy stored over the energy lost in one cycle. The swing falls by the factor $e$ in $Q/\pi$ cycles.
- In an AC circuit the voltage of a coil is a quarter of a period ahead of its current, and the voltage of a capacitor a quarter period behind. Their reactances are $X_L = \omega L$ and $X_C = 1/(\omega C)$.
- A signal $A\cos(\omega t + \varphi)$ has the phasor $Ae^{i\varphi}$. The impedances are $R$, $i\omega L$ and $1/(i\omega C)$, and they combine as resistances do. Voltages of one frequency add as phasors, not as numbers.
- A series RLC circuit has $Z = R + i(\omega L - 1/(\omega C))$, and the current $V_0/|Z|$ lags the source by $\varphi$, with $\tan\varphi = X/R$. At resonance, $\omega_0 = 1/\sqrt{LC}$, $Z = R$, and the capacitor has $Q$ times the voltage of the source.
- The half-power points are $\sqrt{\omega_0^2 + \gamma^2} \pm \gamma$, and the bandwidth is $\Delta\omega = R/L = \omega_0/Q$. There the current is $45^\circ$ off the source.
- The RMS value of a sine wave is its amplitude over $\sqrt{2}$. The mean power is $P = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi$, and the power factor of a series circuit is $\cos\varphi = R/|Z|$. An ideal coil or capacitor takes no mean power.
- An ideal transformer has $I_2/I_1 = N_1/N_2$. A real one loses power in its copper, in eddy currents and hysteresis of its core, and through leakage flux. The grid carries power at high voltage, since the loss of a line is proportional to the square of its current.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the self-inductance of a coil | @sec:lac-inductance |
| $\Phi_B$ | the magnetic flux through all the turns of a coil | @sec:lac-inductance |
| $\Phi_1$ | the magnetic flux through one turn | @sec:lac-inductance |
| $M$, $M_{21}$ | the mutual inductance of two coils | @sec:lac-inductance |
| $\mathcal{E}$ | an emf | @sec:lac-inductance |
| $N$ | the number of turns of a coil | @sec:lac-inductance |
| $\tau$ | the time constant $L/R$ of an LR circuit | @sec:lac-lr |
| $I_\mathrm{f}$ | the final current of an LR circuit | @sec:lac-lr |
| $u_B$ | the energy density of the magnetic field | @sec:lac-energy |
| $\omega_0$ | the angular frequency $1/\sqrt{LC}$ of an LC circuit | @sec:lac-lc |
| $\gamma$ | the damping rate $R/(2L)$ of an RLC circuit | @sec:lac-lc |
| $\omega_\mathrm{d}$ | the angular frequency of a damped swing | @sec:lac-lc |
| $s$ | a rate of the solution $e^{st}$ of a circuit | @sec:lac-lc |
| $Q$ | the quality factor of a resonant circuit | @sec:lac-lc |
| $R_\mathrm{c}$ | the critical resistance $2\sqrt{L/C}$ | @sec:lac-lc |
| $X_L$, $X_C$ | the reactance of a coil and of a capacitor | @sec:lac-ac |
| $X$ | the reactance $\omega L - 1/(\omega C)$ of a series circuit | @sec:lac-ac |
| $Z$ | the complex impedance | @sec:lac-ac |
| $\hat{V}$, $\hat{I}$ | the phasor of a voltage and of a current | @sec:lac-ac |
| $V_0$, $I_0$ | the amplitude of a voltage and of a current | @sec:lac-ac |
| $\varphi$ | the phase by which the current lags the voltage | @sec:lac-ac |
| $\omega_\pm$ | the half-power points of a resonance | @sec:lac-ac |
| $\Delta\omega$ | the bandwidth of a resonance | @sec:lac-ac |
| $p$ | the power at each moment | @sec:lac-power |
| $P$ | the mean power | @sec:lac-power |
| $V_\mathrm{rms}$, $I_\mathrm{rms}$ | the RMS value of a voltage and of a current | @sec:lac-power |
| $k$ | the fraction of the flux of the primary that passes through the secondary | @sec:lac-transformer-lab |
