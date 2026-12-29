---
title: Summary
---

- The mean energy of any guess is never below the ground state (@thm:vwk-bound). It is a mean over the true levels, with the shares of the guess as weights.
- A small error $\delta$ in the state gives an error of the size $\delta^2$ in the energy (@eq:vwk-squared). Other mean values do not have this protection.
- The variational method: choose a guess with free numbers, calculate its mean energy, and make it as low as possible.
- Kinetic energy sits in the slopes of the wave function (@eq:vwk-kinetic). A ground state is a bargain between gentle slopes and a low potential.
- The local energy $\hat{H}\phi/\phi$ shows where a guess is bad (@eq:vwk-local). For a true state it is the same everywhere.
- Helium with one free charge has its best value at $\zeta = Z - \frac{5}{16}$ and $-\qty{77.5}{eV}$ (@eq:vwk-best-charge). The measured value is $-\qty{79.0}{eV}$. The distance of the electrons in the guess removes most of the rest.
- A guess that is low enough proves that a bound state exists. A guess that is too high proves nothing.
- One electron binds two protons in the state $\psi_+$, the sum of two atomic states (@eq:vwk-plus-minus). In $\psi_-$ it drives them apart (@eq:vwk-bond).
- A bond starts with more room for the electron. In the final balance the potential energy pays, and it is $-2$ times the kinetic energy.
- The WKB wave has the phase $\frac1\hbar\int p\,\mathrm{d}x$ and the amplitude $C/\sqrt{p}$ (@eq:vwk-wkb). It holds where the wavelength changes little from one wave to the next (@eq:vwk-slow).
- At a turning point the WKB wave fails. A soft wall acts like a hard wall an eighth of a wavelength further out.
- Levels between two soft walls: $\int p\,\mathrm{d}x = (n - \frac12)\pi\hbar$ (@eq:vwk-rule). @tbl:vwk-walls has the other cases. Each state takes the area $h$ in the plane of place and momentum.
- High levels have the distance $hf$, where $f$ is the frequency of the motion (@eq:vwk-spacing).
- A neutron on a mirror cannot bounce lower than $\qty{13.7}{\micro m}$. The heights follow from @eq:vwk-heights, and counts behind a slit show the first one (@lab:vwk-neutrons).
- Tunnelling has the front factor $s_1s_2$, one for each edge (@eq:vwk-tunnel). It is 1 for a soft edge and at most 2 for a sharp one.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\phi$ | guess for a wave function | @sec:vwk-bound |
| $\langle E\rangle$ | mean energy of a guess | @sec:vwk-bound |
| $\delta$ | amplitude of the error of a guess | @sec:vwk-bound |
| $E_\mathrm{loc}$ | local energy | @sec:vwk-first-guesses |
| $\zeta$ | charge in the guess for an atom | @sec:vwk-helium |
| $r_{12}$ | distance of the two electrons | @sec:vwk-helium |
| $R$ | distance of the two protons | @sec:vwk-bond |
| $\psi_+$ | the sum of the two atomic states of a molecule | @sec:vwk-bond |
| $\psi_-$ | the difference of the two atomic states of a molecule | @sec:vwk-bond |
| $S$ | overlap of the two atomic states | @sec:vwk-bond |
| $p(x)$ | momentum at the place $x$ | @sec:vwk-wkb |
| $x_1$, $x_2$ | turning points | @sec:vwk-levels |
| $\ell$ | length of a soft wall | @sec:vwk-levels |
| $h_n$ | height of the bounce number $n$ | @sec:vwk-neutrons |
| $X$ | least height of the slit in the lab | @sec:vwk-neutron-lab |
| $G$ | exponent of the tunnelling rate | @sec:vwk-tunnel |
| $s$ | front factor of one edge | @sec:vwk-tunnel |
| $\varepsilon$ | energy divided by the height of a sharp edge | @sec:vwk-tunnel |
