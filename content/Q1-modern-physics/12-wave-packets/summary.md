---
title: Summary
---

- Building a packet from waves. With $p = \hbar k$ and $E = \hbar\omega$ (@eq:wpk-hbar), a plane wave has one momentum and is spread over all space. Two waves $\delta k$ apart make beats $2\pi/\delta k$ long (@eq:wpk-two-waves). A single packet needs a continuous band of wave numbers, the Fourier integral @eq:wpk-fourier, and $|\phi(k)|^2$ is then the distribution of the momentum (@eq:wpk-parseval). The Gaussian packet of width $\sigma$ has a Gaussian transform of width $1/(2\sigma)$ centred on $k_0$ (@thm:wpk-gaussian). A packet moves at the group velocity $\mathrm{d}\omega/\mathrm{d}k$ (@eq:wpk-group). For a free particle, $\omega = \hbar k^2/2m$ gives $v_\mathrm{g} = v$ and $v_\mathrm{p} = v/2$ (@eq:wpk-free). The phase velocity depends on the zero of the energy and is not measured. An electron of $\qty{100}{eV}$ has $v = \qty{5.93e6}{m/s}$ and $k_0 = \qty{5.12e10}{m^{-1}}$ (@ex:wpk-electron-100).
- Width in space and width in wave number. The widths $\Delta x$ and $\Delta k$ are the standard deviations of $|\psi|^2$ and $|\phi|^2$ (@eq:wpk-width-x, @eq:wpk-width-k). They describe the scatter of results over many particles in one state. For the Gaussian, $\Delta x\,\Delta k = 1/2$ at every width (@eq:wpk-gauss-widths). A packet $\qty{1}{nm}$ wide has $\Delta k = \qty{5.0e8}{m^{-1}}$, 1 percent of $k_0$ at $\qty{100}{eV}$ (@ex:wpk-dk-1nm). Every packet obeys $\Delta x\,\Delta k \geq 1/2$, with equality only for the Gaussian (@thm:wpk-width-bound). The triangle has 0.548, and the square has no finite $\Delta k$. In time the same theorem reads $\sigma_t\sigma_f \geq 1/(4\pi)$, so a beep of 2 ms has a band of at least $\qty{39.8}{Hz}$.
- Heisenberg's relation. With $\Delta p_x = \hbar\,\Delta k$, the standard deviations of position and momentum in one state obey $\Delta x\,\Delta p_x \geq \hbar/2$ along the same axis (@thm:wpk-heisenberg). Kennard proved this form in 1927. The widths are spreads of a state over many copies, not errors of an instrument. An electron with $\Delta x = \qty{0.1}{nm}$ has a speed spread of at least $\qty{5.8e5}{m/s}$ and a kinetic energy of at least $\qty{0.95}{eV}$ (@ex:wpk-atom-electron). Heisenberg's microscope gives $\Delta x\,\Delta p_x \approx h$ from the kick of a photon (@eq:wpk-microscope), a picture of one measurement and not of the state. A slit of width $a$ spreads the momenta by $p_y \approx h/a$ (@eq:wpk-slit). Light of $\qty{650}{nm}$ through $\qty{0.10}{mm}$ gives first dark places $\qty{26}{mm}$ apart at $\qty{2.0}{m}$ (@ex:wpk-laser-slit).
- The spreading of a free packet. The parts of a free packet with larger $k$ run ahead, so the width grows as $\sigma_0\sqrt{1 + (t/\tau)^2}$ with $\tau = 2m\sigma_0^2/\hbar$, while $\Delta p_x$ stays fixed (@thm:wpk-spreading). At late times $\sigma \approx (\Delta p_x/m)\,t$ (@eq:wpk-late). The time to double is $\sqrt{3}\,\tau$ (@eq:wpk-doubling). It is $\qty{3.0e-16}{s}$ for an electron with $\sigma_0 = \qty{0.1}{nm}$ and about a year for a grain of $\qty{1e-15}{kg}$ with $\sigma_0 = \qty{1}{\micro m}$ (@ex:wpk-doubling). Collisions with air and the motion of heat hide the spreading of the grain. Light in empty space has $\omega = ck$ and does not spread.
- Estimates with the uncertainty relation. With $p \approx \hbar/r$ for an electron within $r$ of a proton, the energy $\hbar^2/(2m_\mathrm{e}r^2) - e^2/(4\pi\varepsilon_0 r)$ is least at the Bohr radius (@eq:wpk-h-energy). That gives $a_0 = \qty{0.0529}{nm}$ and $E = \qty{-13.6}{eV}$ (@eq:wpk-h-radius, @ex:wpk-hydrogen). The method fixes the scale, not the factor in front, and it shows why atoms do not collapse. A spring has at least the zero-point energy $\frac{1}{2}\hbar\omega$, and the Gaussian reaches it (@eq:wpk-zero-point). For HCl it is $\qty{0.185}{eV}$, with $\Delta x = \qty{7.6}{pm}$ (@ex:wpk-hcl). An electron squeezed into a nucleus of $\qty{5}{fm}$ would have about $\qty{39}{MeV}$, so a nucleus holds no electrons. In $\Delta E\,\Delta t \geq \hbar/2$ the time $\Delta t$ is the time over which the state changes, not a spread of measured times (@eq:wpk-energy-time). A level with the lifetime $\tau$ gives lines of the natural width $\Delta f = 1/(2\pi\tau)$ (@eq:wpk-linewidth), $\qty{9.8}{MHz}$ for the sodium D2 line (@ex:wpk-na-width).
- Shull's neutrons through a slit. Shull sent neutrons of $\qty{0.443}{nm}$ through slits from 4.1 to $\qty{21}{\micro m}$ wide, with edges of gadolinium (@xp:wpk-shull). Two perfect crystals of silicon measured the spread of directions to a few seconds of arc. A slit gives a peak with the full width $\Delta\theta = 0.886\,\lambda/a$ at half height (@eq:wpk-slit-width), from $3.9''$ to $19.7''$ over his slits. The measured widening, up to about $20''$, agreed with the calculation. So $a\,\Delta p_y = 0.886\,h$ for every slit. The slit tests the trade between the widths, not $\hbar/2$, because the standard deviation of the pattern is infinite. Neutrons of about $\qty{2}{nm}$ in Grenoble gave patterns of single and double slits that agreed in detail with the theory of waves.
- Lab: short tones and narrow slits. A tone burst of length $T$ with sharp edges has a spectrum with the full width $\Delta f = 0.886/T$ at half height (@eq:wpk-burst-width). A slit of width $a$ puts its third dark places $D_3 = 6\lambda L/a$ apart on a far wall (@eq:wpk-lab-d3). In the simulated record, bursts from 5 to $\qty{200}{ms}$ give the slope $0.887 \pm 0.003$ for $\Delta f$ against $1/T$. Slits of one to four sheets of paper give $\lambda = (637 \pm 13)\ \mathrm{nm}$ and $a\,p_{y,1} = (1.02 \pm 0.03)\,h$ (@lab:wpk-tone-bursts). The readings are simulated, and your own readings replace them.
- Misconceptions. The spreads belong to the state, not to clumsy instruments, and Shull's neutrons were spread with no collision. A particle has no hidden exact position and momentum, and a single measurement of the position can be sharp. In the relation of energy and time, $\Delta t$ is not a measured spread. Light in empty space does not spread like an electron packet. Large bodies obey the relation, but heat hides their quantum spreads.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hbar$ | reduced Planck constant, $h/2\pi$ | @sec:wpk-packets |
| $k$ | wave number | @sec:wpk-packets |
| $\omega$ | angular frequency | @sec:wpk-packets |
| $p$, $E$ | momentum and energy of a particle | @sec:wpk-packets |
| $\delta k$ | difference of two wave numbers; spacing of wave numbers | @sec:wpk-packets |
| $\bar{k}$ | mean of two wave numbers | @sec:wpk-packets |
| $\psi$ | amplitude of a packet as a function of the position | @sec:wpk-packets |
| $\phi$ | amplitude of the plane wave with the wave number $k$ | @sec:wpk-packets |
| $k_0$ | mean wave number of a packet | @sec:wpk-packets |
| $\sigma$ | standard deviation of $\lvert\psi\rvert^2$ for a Gaussian packet | @sec:wpk-packets |
| $\omega_0$ | angular frequency at $k_0$ | @sec:wpk-packets |
| $v_\mathrm{g}$, $v_\mathrm{p}$ | group velocity and phase velocity | @sec:wpk-packets |
| $m$ | mass of the particle | @sec:wpk-packets |
| $v$ | speed of the particle | @sec:wpk-packets |
| $C$ | constant added to the energy; in the exercises, a constant of normalization | @sec:wpk-packets |
| $\langle x\rangle$, $\langle k\rangle$ | mean position and mean wave number | @sec:wpk-widths |
| $\Delta x$, $\Delta k$ | standard deviations of the position and of the wave number | @sec:wpk-widths |
| $\beta$ | real number in the proof of the width relation | @sec:wpk-widths |
| $b$ | half width of a triangle or a square packet | @sec:wpk-widths |
| $\sigma_t$, $\sigma_f$ | standard deviations of a signal in time and in frequency | @sec:wpk-widths |
| $\Delta p_x$ | standard deviation of the momentum along $x$ | @sec:wpk-heisenberg |
| $\lambda$ | wavelength | @sec:wpk-heisenberg |
| $\alpha$ | half-angle of the lens of a microscope | @sec:wpk-heisenberg |
| $a$ | width of a slit | @sec:wpk-heisenberg |
| $\theta_1$ | angle of the first dark places of a slit | @sec:wpk-heisenberg |
| $p_y$ | momentum along the width of the slit | @sec:wpk-heisenberg |
| $\sigma_0$, $\sigma(t)$ | width of a free Gaussian packet at the start and at the time $t$ | @sec:wpk-spreading |
| $\tau$ | time scale of the spreading, $2m\sigma_0^2/\hbar$; in Section 5, the lifetime of a level | @sec:wpk-spreading |
| $t_2$ | time for the width to double | @sec:wpk-spreading |
| $k_\mathrm{B}$, $T$ | Boltzmann constant and temperature; in Section 7, $T$ is the length of a burst; in the exercises, also a time of flight | @sec:wpk-spreading |
| $r$ | distance of the electron from the proton, or the radius of a nucleus | @sec:wpk-estimates |
| $m_\mathrm{e}$ | mass of the electron | @sec:wpk-estimates |
| $a_0$ | Bohr radius | @sec:wpk-estimates |
| $k_\mathrm{s}$ | stiffness of a spring | @sec:wpk-estimates |
| $x_0$ | width of the ground state of a spring, $\sqrt{\hbar/(2m\omega)}$ | @sec:wpk-estimates |
| $\Delta E$ | spread of the energy of a state | @sec:wpk-estimates |
| $\Delta t$ | time over which a state changes | @sec:wpk-estimates |
| $A$ | rate of decay of a level | @sec:wpk-estimates |
| $\Delta f$ | full width of a line or a spectrum at half height | @sec:wpk-estimates |
| $\Gamma$ | natural linewidth in energy, $\hbar/\tau$ | @sec:wpk-estimates |
| $f_0$ | frequency at the middle of a line or a spectrum | @sec:wpk-estimates |
| $m_\mathrm{n}$ | mass of the neutron | @sec:wpk-neutron-slit |
| $\theta$ | angle from the direction of the beam | @sec:wpk-neutron-slit |
| $\varepsilon$ | angle through which the second crystal is turned | @sec:wpk-neutron-slit |
| $I$ | intensity behind a slit | @sec:wpk-neutron-slit |
| $I_0$ | intensity at the peak of the pattern | @sec:wpk-neutron-slit |
| $u$ | half phase across a slit, $\pi a\theta/\lambda$; in Section 7, $\pi(f - f_0)T$ | @sec:wpk-neutron-slit |
| $\Delta\theta$ | full width of the pattern of a slit at half height | @sec:wpk-neutron-slit |
| $\Delta p_y$ | full width of the distribution of $p_y$ at half height | @sec:wpk-neutron-slit |
| $P$ | power spectrum of a burst | @sec:wpk-tone-lab |
| $P_0$ | power spectrum at its peak | @sec:wpk-tone-lab |
| $L$ | distance from the slit to the wall | @sec:wpk-tone-lab |
| $D_3$ | distance between the third dark places on both sides | @sec:wpk-tone-lab |
| $p_{y,1}$ | momentum along the width of the slit at the first dark place | @sec:wpk-tone-lab |
