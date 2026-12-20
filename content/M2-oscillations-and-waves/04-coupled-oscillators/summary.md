---
title: Summary
---

- Coupled equations. Two blocks of mass $m$ with outer springs $k$ and a coupling spring $k_\mathrm{c}$ obey $m\ddot x_1 = -kx_1 + k_\mathrm{c}(x_2 - x_1)$ and $m\ddot x_2 = -kx_2 - k_\mathrm{c}(x_2 - x_1)$ (@eq:cpl-equations). Only the difference $x_2 - x_1$ enters the coupling force. Two pendulums for small swings obey the same equations with $k = mg/L$.
- Normal modes. In a normal mode every part oscillates with one frequency, in phase or in opposite phase (@def:cpl-normal-mode). Two equal blocks have mode 1, $x_1 = x_2$, with $\omega_1 = \sqrt{k/m}$, and mode 2, $x_1 = -x_2$, with $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m}$ (@eq:cpl-mode-1, @eq:cpl-mode-2). For \qty{0.5}{kg} on springs of 50, 10 and \qty{50}{N/m}, these are \qty{10.0}{rad/s} and \qty{11.8}{rad/s}.
- Normal coordinates. $q_1 = x_1 + x_2$ and $q_2 = x_1 - x_2$ obey two separate oscillator equations (@eq:cpl-normal-equations). Every motion is a sum of the two modes, $x_1 = \frac12(q_1 + q_2)$ and $x_2 = \frac12(q_1 - q_2)$ (@eq:cpl-general). In the plane of $x_1$ and $x_2$ the axes of the modes are the diagonals.
- Mode energies. The energy is the sum of the energies of the two modes, with no cross term (@eq:cpl-mode-energy). Each mode keeps its energy. Energy moves between the blocks, not between the modes.
- The eigenvalue problem. In matrices, $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ (@eq:cpl-matrix), with a symmetric stiffness matrix $\mathsf{K}$ (@def:cpl-stiffness-matrix). A mode $\mathbf{a}\cos(\omega t - \varphi)$ needs $(\mathsf{K} - \omega^2\mathsf{M})\mathbf{a} = \mathbf{0}$, so $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ (@eq:cpl-det). For equal masses the shapes are the eigenvectors of $\mathsf{K}$.
- Unequal masses. Blocks of 1 and \qty{2}{kg} on three springs of \qty{100}{N/m} have $\omega = \qty{7.96}{rad/s}$ and \qty{15.4}{rad/s}, with the shapes $(1, 1.37)$ and $(1, -0.37)$. Modes with different frequencies are orthogonal with the weight of the masses, $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$, and this gives the amplitude of each mode from the start (@eq:cpl-coefficients).
- Beats. Start one block, and $x_1 = A\cos\frac12(\omega_2 - \omega_1)t\,\cos\bar\omega t$, $x_2 = A\sin\frac12(\omega_2 - \omega_1)t\,\sin\bar\omega t$ (@eq:cpl-beats). The motion passes from one oscillator to the other and back once in the beat period $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1)$ (@eq:cpl-beat-period). For weak coupling $T_\mathrm{b} \approx T_0/\varepsilon$ (@eq:cpl-weak): two pendulums of \qty{1}{m} with a coupling of one percent exchange their motion in about \qty{200}{s}.
- Energy transfer. For weak coupling $E_1 \approx E\cos^2\frac12(\omega_2 - \omega_1)t$ and $E_2 \approx E\sin^2\frac12(\omega_2 - \omega_1)t$ (@eq:cpl-beat-energy). The coupling drives the oscillator at rest at its own frequency, a quarter of a cycle ahead of its motion.
- Beats in sound. Two tones of $f_1$ and $f_2$ sound as one tone whose loudness rises and falls $|f_2 - f_1|$ times a second. A musician tunes until the beats stop.
- Molecules and pendulums. $\mathrm{CO_2}$ has stretch modes with $\omega_\mathrm{a}/\omega_\mathrm{s} = \sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = 1.92$ in the model and 1.76 in the spectrum. The double pendulum for small angles has $\omega = 0.765\,\omega_0$ and $1.848\,\omega_0$ (@eq:cpl-double-pendulum).
- Avoided crossing. Tune one oscillator through the other, and the two normal frequencies come close but never cross; the smallest gap is set by the coupling (@eq:cpl-avoided). A weak coupling moves much energy only between oscillators with close frequencies.
- The lab. Two bottles on threads of length $L$ hang from two knots on a cord, a distance $d$ apart, that sag by $h$. The cord makes mode 1 a pendulum of length $L + h$ and mode 2 one of length $L + hd/D$ (@eq:cpl-lab-modes). Moving the knots apart makes the coupling weaker. In the simulated readings the beat period grows from \qty{20}{s} to \qty{78}{s}, and the beats measure a weak coupling better than the two pure modes do.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_1$, $x_2$ | the displacements of the two oscillators from equilibrium | @sec:cpl-equations |
| $k_\mathrm{c}$ | the spring constant of the coupling spring | @sec:cpl-equations |
| $q_1$, $q_2$ | the normal coordinates | @sec:cpl-normal-modes |
| $\omega_1$, $\omega_2$ | the angular frequencies of the two normal modes | @sec:cpl-normal-modes |
| $E_{q_1}$, $E_{q_2}$ | the energies of the two normal modes | @sec:cpl-normal-modes |
| $\mathsf{K}$ | the stiffness matrix | @sec:cpl-eigenvalues |
| $\mathsf{M}$ | the mass matrix | @sec:cpl-eigenvalues |
| $\mathbf{a}$ | the shape of a normal mode | @sec:cpl-eigenvalues |
| $\bar\omega$ | the mean angular frequency of the two modes | @sec:cpl-beats |
| $T_\mathrm{b}$ | the beat period | @sec:cpl-beats |
| $f_\mathrm{b}$ | the beat frequency | @sec:cpl-beats |
| $\varepsilon$ | the coupling ratio $k_\mathrm{c}/k$ | @sec:cpl-beats |
| $E_1$, $E_2$ | the energies of the two oscillators | @sec:cpl-beats |
| $\Omega_\mathrm{a}$, $\Omega_\mathrm{b}$ | the angular frequencies of two oscillators, each with the other held at rest | @sec:cpl-examples |
| $\Omega_\mathrm{c}$ | the coupling frequency, $\Omega_\mathrm{c}^2 = k_\mathrm{c}/m$ | @sec:cpl-examples |
