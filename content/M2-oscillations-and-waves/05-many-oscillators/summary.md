---
title: Summary
---

- The chain. $N$ equal masses $m$ joined by $N + 1$ equal links of constant $\kappa$ obey $m\ddot y_j = \kappa(y_{j+1} - 2y_j + y_{j-1})$ (@eq:chn-chain). Each block feels only its two neighbours. With fixed ends, $y_0 = y_{N+1} = 0$ (@eq:chn-fixed-ends). Beads on a cord with the tension $F_\mathrm{T}$ and the spacing $a$ are a chain with $\kappa = F_\mathrm{T}/a$ for sideways motion (@eq:chn-string-kappa).
- The matrix. The stiffness matrix is $\kappa$ times a matrix with 2 on the diagonal and $-1$ beside it (@eq:chn-stiffness). The modes are its eigenvectors (@eq:chn-eigen). It is symmetric, so there are $N$ modes, and they are orthogonal.
- The sine modes. Mode $n$ has the shape $u_{nj} = \sin(jn\pi/(N + 1))$ (@eq:chn-sine-shape) and $\omega_n = 2\omega_0\sin(n\pi/(2(N + 1)))$, with $\omega_0 = \sqrt{\kappa/m}$ (@eq:chn-omega-n). For $N = 5$ the ratios $\omega_n/\omega_0$ are 0.518, 1, 1.414, 1.732 and 1.932. Mode $n$ changes sign $n - 1$ times, and the highest mode has neighbours in opposite phase.
- The wave number. Mode $n$ has $k = n\pi/L$, with $L = (N + 1)a$ (@eq:chn-k-n), and the frequency depends only on $k$: $\omega = 2\omega_0\lvert\sin(ka/2)\rvert$ (@eq:chn-dispersion). This is the dispersion relation of the chain.
- Long waves. When $ka \ll 1$, $\omega \approx vk$ with $v = a\sqrt{\kappa/m} = \sqrt{F_\mathrm{T}/\mu}$ (@eq:chn-long-wave), the speed of the string of @sec:weq-continuum. Ten nuts on a cord have $f_1 = \qty{6.41}{Hz}$, against \qty{6.43}{Hz} for the string, but $f_{10} = \qty{44.6}{Hz}$, against \qty{64.3}{Hz}.
- The cut-off. No mode has a frequency above $\omega_\mathrm{max} = 2\sqrt{\kappa/m}$ (@eq:chn-cut-off). A drive above it does not make a wave: the swing falls by the factor $r$ from each block to the next, with $\omega^2/\omega_0^2 = 2 + r + 1/r$. For atoms in a solid the cut-off is about \qty{2e13}{rad/s} (@ex:chn-lattice).
- Aliasing. Wave numbers $k$ and $2\pi/a - k$ give the same displacements at the blocks. A wave shorter than $2a$ is the same motion as a longer one, so only $0 < ka \le \pi$ is needed.
- Orthogonality. $\sum_j u_{nj}u_{n'j} = 0$ for $n \ne n'$, and $(N + 1)/2$ for $n = n'$ (@eq:chn-orthogonal, @eq:chn-norm).
- The sum of modes. Every motion is $y_j = \sum_n q_n(t)\,u_{nj}$ (@eq:chn-superposition), with $q_n = \frac{2}{N + 1}\sum_j u_{nj}y_j$ (@eq:chn-coefficients). The energy is the sum of the mode energies $E_n$, with no cross terms (@eq:chn-mode-energy). A pluck of bead 5 of 20 puts \qty{52}{\%} of the energy in mode 1, and 14 modes hold \qty{99}{\%}.
- Symmetry. Mirror the chain, and mode $n$ changes by $(-1)^{n + 1}$ (@eq:chn-mirror): a symmetric start excites only the odd modes. A ring of $N$ masses has $k = 2\pi p/(Na)$ (@eq:chn-ring) and two modes for most frequencies. A chain of masses $m$ and $2m$ has a gap with no modes between $\omega_0$ and $1.414\,\omega_0$.
- The lab. Five beads of \qty{20.6}{g} sit \qty{20}{cm} apart on an elastic cord, clamped \qty{1.20}{m} apart. Their weight sags the cord by \qty{7}{cm} and raises the tension by 3 percent (@eq:chn-lab-sag). In the simulated readings the five frequencies agree with @eq:chn-omega-n within one uncertainty. Mode 5 lies 27 percent below the line of the smooth string: the dispersion relation, measured (@sec:chn-beaded-string).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $y_j$ | the displacement of block $j$ of a chain from equilibrium | @sec:chn-matrix |
| $\kappa$ | the spring constant of one link of a chain | @sec:chn-matrix |
| $N$ | the number of masses of a chain | @sec:chn-matrix |
| $a$ | the spacing of the beads of a chain | @sec:chn-matrix |
| $\omega_0$ | the natural angular frequency $\sqrt{\kappa/m}$ of one link and one block | @sec:chn-matrix |
| $\mathbf{u}$ | the shape of a normal mode of a chain | @sec:chn-matrix |
| $u_{nj}$ | the displacement of block $j$ in the shape of mode $n$ | @sec:chn-sine-modes |
| $\omega_n$ | the angular frequency of normal mode $n$ | @sec:chn-sine-modes |
| $k$ | the wave number | @sec:chn-dispersion |
| $L$ | the length of a chain from one fixed end to the other | @sec:chn-dispersion |
| $v$ | the wave speed of long waves on a chain | @sec:chn-dispersion |
| $\omega_\mathrm{max}$ | the cut-off angular frequency of a chain | @sec:chn-dispersion |
| $q_n$ | the normal coordinate of mode $n$ | @sec:chn-superposition |
| $E_n$ | the energy of mode $n$ | @sec:chn-superposition |
