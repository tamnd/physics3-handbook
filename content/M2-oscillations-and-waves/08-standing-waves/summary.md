---
title: Summary
---

- Standing waves. Two harmonic waves of the same amplitude and frequency moving in opposite directions add to $y = 2A\cos(kx)\cos(\omega t)$ (@eq:stw-standing). Every point moves in step, with an amplitude that depends on its place. The nodes, which do not move, are half a wavelength apart, and the antinodes lie halfway between them. A wave that reflects at a fixed end makes a standing wave with a node at the end (@eq:stw-standing-fixed). The energy of a standing wave changes from kinetic to potential and back twice in each period, but none of it moves past a node (@eq:stw-energy-density).
- The modes of a string. A string with two fixed ends holds only the waves that fit: $\lambda_n = 2L/n$ and $f_n = nv/(2L) = (n/(2L))\sqrt{F_\mathrm{T}/\mu}$ (@eq:stw-string-frequencies). The fundamental frequency is $f_1$, and the harmonics are its whole multiples. A guitar string $\qty{0.65}{m}$ long at $\qty{70}{N}$ with $\qty{0.40}{g/m}$ has $f_1 = \qty{322}{Hz}$. The modes of a chain of $N$ beads become those of a string when $n \ll N$ (@eq:stw-chain-limit). The frets of a guitar shorten the string by the factor $2^{-1/12}$ for each semitone.
- Air columns. Sound in a tube is a longitudinal standing wave. An open end is a node of the pressure and an antinode of the displacement; a closed end is the reverse. A tube open at both ends has $f_n = nv/(2L)$ (@eq:stw-open-tube); a tube closed at one end has $f_n = nv/(4L)$ with $n$ odd only (@eq:stw-closed-tube). The speed of sound in air is $\qty{343}{m/s}$ at $\qty{20}{°C}$. The antinode at an open end lies about $0.6r$ beyond the end (@eq:stw-end-correction).
- The Fourier series. A shape on $[0, L]$ is a sum of the mode shapes, $y_0(x) = \sum b_n\sin(n\pi x/L)$ (@eq:stw-sine-series). The mode shapes are orthogonal (@eq:stw-orthogonality), so each coefficient comes from one integral, $b_n = (2/L)\int_0^L y_0(x)\sin(n\pi x/L)\,\mathrm{d}x$ (@eq:stw-coefficients). A pluck at $d$ to the height $h$ has coefficients that fall like $1/n^2$ and vanish for the modes with a node at $d$ (@eq:stw-pluck-coefficients). At a jump the coefficients fall like $1/n$, and the partial sums overshoot by about 9 percent of the jump however many terms they have: the Gibbs phenomenon. Parseval's identity shares the mean square among the modes (@eq:stw-parseval).
- Timbre. A plucked string moves as the sum of its modes (@eq:stw-pluck-motion): two corners run apart, reflect and meet again after the period $2L/v$. The energy of the mode $n$ is $\tfrac14\mu L\omega_n^2 b_n^2$ (@eq:stw-mode-energy), and the share of the fundamental is $2\sin^2\theta/(\theta(\pi - \theta))$ with $\theta = \pi d/L$ (@eq:stw-energy-share): $0.811$ for a pluck at the middle, $0.215$ at a tenth of the length. The shares of the harmonics set the timbre. A narrow hammer gives the harmonics shares that do not fall with $n$, and the felt and the contact time of a real hammer cut the highest ones.
- The lab. In @lab:stw-string-tube the loop frequencies of a cord fit $f_n = nf_1$, and $v = 2Lf_1$ (@eq:stw-lab-string) agrees with $\sqrt{F_\mathrm{T}/\mu}$ from the weight of a bottle. The loud lengths of a tube in water fit $L_j = vt_j - \Delta L$ (@eq:stw-lab-tube), which gives the speed of sound and the end correction from one line.

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $L$ | the length of a string or a tube | m | @sec:stw-fixed-ends |
| $n$ | the number of a mode, a whole number | | @sec:stw-fixed-ends |
| $k_n$, $\lambda_n$, $f_n$ | the wave number, wavelength and frequency of the mode $n$ | rad/m, m, Hz | @sec:stw-fixed-ends |
| $f_1$ | the fundamental frequency | Hz | @sec:stw-harmonics |
| $u_K$, $u_U$ | the kinetic and potential energy per length of a string | J/m | @sec:stw-energy |
| $r$ | the inner radius of a tube | m | @sec:stw-end-correction |
| $L_\mathrm{eff}$ | the length of a tube with the end correction | m | @sec:stw-end-correction |
| $b_n$ | the Fourier coefficient of the mode $n$ | as $y_0$ | @sec:stw-sine-series |
| $S_N$ | the partial sum of a Fourier series up to the mode $N$ | as $y_0$ | @sec:stw-gibbs |
| $d$ | the point where a string is plucked or struck | m | @sec:stw-coefficients |
| $h$ | the height of a pluck | m | @sec:stw-coefficients |
| $E_n$ | the energy of the mode $n$ | J | @sec:stw-mode-energy |
| $\theta$ | the pluck point as an angle, $\pi d/L$ | rad | @sec:stw-mode-energy |
| $m$ | the mass of the bottle that pulls the cord tight | kg | @sec:stw-lab-models |
| $L_j$ | the $j$-th length of the air column at which a tube is loud | m | @sec:stw-lab-models |
| $t_j$ | the time in which sound crosses $2j - 1$ quarter wavelengths, $(2j - 1)/(4f)$ | s | @sec:stw-lab-models |
| $\Delta L$ | the end correction of a tube | m | @sec:stw-lab-models |
