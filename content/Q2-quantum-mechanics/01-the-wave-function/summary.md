---
title: Summary
---

- Two ways to one place. The counts behind two slits do not add. The amplitudes add, and the count is the square of the absolute value of the sum, $P_{12} = |\Psi_1 + \Psi_2|^2$ (@eq:wfn-both). Compared with the sum of the counts there is a third term, $2\sqrt{P_1P_2}\cos\delta$ (@eq:wfn-cross-term). It can be negative, and then a second way takes particles away. For equal slits $P_{12} = 4P_1\cos^2(\pi d\,\theta/\lambda)$ (@eq:wfn-two-slit).
- The numbers of 2013. Electrons of $\qty{600}{eV}$ have the wavelength $\qty{50.07}{pm}$. Behind slits $\qty{272}{nm}$ apart the bright stripes are $\qty{0.184}{mrad}$ from each other, and the first dark place is at $\qty{0.092}{mrad}$. Averaged over a stripe the third term is zero: no electron is lost, some land elsewhere.
- Phases. A phase common to all the ways changes no count. A relative phase $\varphi$ between two ways moves the stripes by the part $\varphi/(2\pi)$ of their distance (@eq:wfn-shifted, @fig:wfn-phase-shift).
- From the wave to a count. Each particle is found whole, at one place. $|\Psi|^2$ is a probability density with the unit $\unit{m^-1}$ in one dimension, and the area under it is a probability (@eq:wfn-interval). For $N$ particles you expect $Np$ in a strip, with the standard deviation $\sqrt{Np(1 - p)}$ (@eq:wfn-scatter). Judged by one dark strip, it takes about 1000 electrons to decide between adding counts and adding amplitudes (@eq:wfn-needed).
- The particle is somewhere. The area under the whole density is 1 (@eq:wfn-norm). To normalize a shape, square it, integrate, and divide by the root of the result (@eq:wfn-constant). The Gaussian of width $s$ has the factor $(2\pi s^2)^{-1/4}$ (@eq:wfn-gaussian).
- The plane wave cannot be normalized. It is good for the middle of a long train, for ratios, and for a beam. In a beam, $|A|^2$ is the number of particles on each metre, and $R = |A|^2v$ is the number that arrives each second (@eq:wfn-beam).
- Is it a square? A square joins two ways at most, so the pattern of three slits follows from the pairs and the single slits (@eq:wfn-three-sum). The test $\varepsilon = 0$ (@eq:wfn-epsilon) needs no theory of the slits. With a weak laser and a photon counter, the test of 2010 gave $\kappa = 0.0034 \pm 0.0038$. The errors of the apparatus set the bound $|\kappa| < 0.01$ (@fig:wfn-kappa).
- Means. The expectation value $\langle x \rangle = \int x|\Psi|^2\,\mathrm{d}x$ is the mean over many particles prepared alike, each measured once (@eq:wfn-mean). It is not a mean over time, and it may lie where no particle is ever found (@fig:wfn-two-humps). The scatter is $\Delta x = \sqrt{\langle x^2 \rangle - \langle x \rangle^2}$ (@eq:wfn-spread), and the mean of $N$ results scatters by $\Delta x/\sqrt{N}$.
- The current. Probability flows and is never made or lost (@eq:wfn-continuity). The current is $j = (\hbar/m)\,\mathrm{Im}(\Psi^*\,\partial\Psi/\partial x)$, the density times a velocity that comes from the phase (@eq:wfn-current-phase). So a normalized wave stays normalized. A real wave has no current.
- Momentum. $\Phi(p)$ is the amplitude of the plane wave with the momentum $p$ in $\Psi$, and $|\Phi|^2$ is the density of the momentum (@eq:wfn-to-momentum). A far screen draws it. Without $\Phi$, the operator $\hat{p} = -i\hbar\,\partial/\partial x$ between $\Psi^*$ and $\Psi$ gives the mean (@eq:wfn-mean-p-operator).
- Narrow in position is broad in momentum. A Gaussian has $\Delta x\,\Delta p = \hbar/2$ (@eq:wfn-gaussian-dp). An electron held to $\qty{0.1}{nm}$ has a mean kinetic energy of $\qty{0.95}{eV}$ for each direction.
- Newton's laws for the means. $\mathrm{d}\langle x \rangle/\mathrm{d}t = \langle p \rangle/m$ and $\mathrm{d}\langle p \rangle/\mathrm{d}t = \langle F \rangle$, always (@eq:wfn-ehrenfest). The centre moves like a ball if the force is constant or grows evenly with the place, or if the packet is narrow. A packet that splits at a hill has a mean where nothing is.
- What the wave function is remains open. All readings use the same rules and give the same counts. Only a changed equation can be tested, and up to now no test has found a change (@sec:wfn-meaning).
- Two questions for each result. How many standard deviations is it from the expected value? What does the standard deviation leave out?

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta$ | angle of a place on the screen, seen from the slits | @sec:wfn-two-slits |
| $P_1$, $P_2$ | counts with only slit 1 or only slit 2 open | @sec:wfn-two-slits |
| $P_{12}$ | count with both slits open | @sec:wfn-two-slits |
| $\Psi_1$, $\Psi_2$ | wave of slit 1 and wave of slit 2 at the screen | @sec:wfn-two-slits |
| $\delta$ | relative phase of the two waves | @sec:wfn-two-slits |
| $d$ | distance between the centres of the slits | @sec:wfn-two-slits |
| $a$ | width of one slit | @sec:wfn-two-slits |
| $\lambda$ | wavelength of the electrons | @sec:wfn-two-slits |
| $\varphi$ | extra phase of one way | @sec:wfn-two-slits |
| $\Psi(x,t)$ | wave function | @sec:wfn-density |
| $N$ | number of electrons | @sec:wfn-density |
| $p$ | probability that an electron lands in one strip | @sec:wfn-density |
| $n$ | count in one strip | @sec:wfn-density |
| $\Delta n$ | standard deviation of the count | @sec:wfn-density |
| $p_0$, $p_1$ | parts of the electrons in the dark strip, by the sum of the counts and by the sum of the amplitudes | @sec:wfn-density |
| $f(x)$ | shape of a wave function before it is normalized | @sec:wfn-normalization |
| $N$ | factor that normalizes a wave function | @sec:wfn-normalization |
| $b$ | length over which the two-sided exponential falls | @sec:wfn-normalization |
| $s$ | standard deviation of a Gaussian density | @sec:wfn-normalization |
| $p$ | momentum of a particle | @sec:wfn-normalization |
| $k$ | wave number of a plane wave | @sec:wfn-normalization |
| $\omega$ | angular frequency of a plane wave | @sec:wfn-normalization |
| $A$ | amplitude of a plane wave | @sec:wfn-normalization |
| $R$ | number of particles that arrive each second | @sec:wfn-normalization |
| $\varepsilon$ | what three slits give beyond pairs and single slits | @sec:wfn-three-slits |
| $s$ | power in the rule of the count, 2 for Born's rule | @sec:wfn-three-slits |
| $\delta_2$ | sum of the absolute values of the three pair terms | @sec:wfn-three-slits |
| $\kappa$ | ratio of $\varepsilon$ to $\delta_2$ | @sec:wfn-three-slits |
| $\langle x \rangle$ | expectation value of the position | @sec:wfn-expectation |
| $\Delta x$ | standard deviation of the position | @sec:wfn-expectation |
| $U(x)$ | potential energy | @sec:wfn-expectation |
| $P$ | probability between two marks | @sec:wfn-current |
| $j(x,t)$ | probability current | @sec:wfn-current |
| $\alpha$ | phase of the wave at one place | @sec:wfn-current |
| $B$ | amplitude of the wave that comes back | @sec:wfn-current |
| $\Phi(p)$ | momentum-space wave function | @sec:wfn-momentum |
| $\hat{p}$ | momentum operator | @sec:wfn-momentum |
| $\langle p \rangle$, $\Delta p$ | mean and standard deviation of the momentum | @sec:wfn-momentum |
| $\langle K \rangle$ | mean kinetic energy | @sec:wfn-momentum |
| $F$ | force on the particle | @sec:wfn-newton |
| $t_2$ | time in which a packet doubles its width | @sec:wfn-newton |
