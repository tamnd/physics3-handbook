---
title: Summary
---

- Building a packet from waves. With $p = \hbar k$ and $E = \hbar\omega$ (@eq:wpk-hbar), a plane wave has one momentum and is spread over all space. Two waves $\delta k$ apart make beats $2\pi/\delta k$ long (@eq:wpk-two-waves). A single packet needs a continuous band of wave numbers, the Fourier integral @eq:wpk-fourier, and $|\phi(k)|^2$ is then the distribution of the momentum (@eq:wpk-parseval). The Gaussian packet of width $\sigma$ has a Gaussian transform of width $1/(2\sigma)$ centred on $k_0$ (@thm:wpk-gaussian). A packet moves at the group velocity $\mathrm{d}\omega/\mathrm{d}k$ (@eq:wpk-group). For a free particle, $\omega = \hbar k^2/2m$ gives $v_\mathrm{g} = v$ and $v_\mathrm{p} = v/2$ (@eq:wpk-free). The phase velocity depends on the zero of the energy and is not measured. An electron of $\qty{100}{eV}$ has $v = \qty{5.93e6}{m/s}$ and $k_0 = \qty{5.12e10}{m^{-1}}$ (@ex:wpk-electron-100).
- Width in space and width in wave number. The widths $\Delta x$ and $\Delta k$ are the standard deviations of $|\psi|^2$ and $|\phi|^2$ (@eq:wpk-width-x, @eq:wpk-width-k). They describe the scatter of results over many particles in one state. For the Gaussian, $\Delta x\,\Delta k = 1/2$ at every width (@eq:wpk-gauss-widths). A packet $\qty{1}{nm}$ wide has $\Delta k = \qty{5.0e8}{m^{-1}}$, 1 percent of $k_0$ at $\qty{100}{eV}$ (@ex:wpk-dk-1nm). Every packet obeys $\Delta x\,\Delta k \geq 1/2$, with equality only for the Gaussian (@thm:wpk-width-bound). The triangle has 0.548, and the square has no finite $\Delta k$. In time the same theorem reads $\sigma_t\sigma_f \geq 1/(4\pi)$, so a beep of 2 ms has a band of at least $\qty{39.8}{Hz}$.
- Heisenberg's relation. With $\Delta p_x = \hbar\,\Delta k$, the standard deviations of position and momentum in one state obey $\Delta x\,\Delta p_x \geq \hbar/2$ along the same axis (@thm:wpk-heisenberg). Kennard proved this form in 1927. The widths are spreads of a state over many copies, not errors of an instrument. An electron with $\Delta x = \qty{0.1}{nm}$ has a speed spread of at least $\qty{5.8e5}{m/s}$ and a kinetic energy of at least $\qty{0.95}{eV}$ (@ex:wpk-atom-electron). Heisenberg's microscope gives $\Delta x\,\Delta p_x \approx h$ from the kick of a photon (@eq:wpk-microscope), a picture of one measurement and not of the state. A slit of width $a$ spreads the momenta by $p_y \approx h/a$ (@eq:wpk-slit). Light of $\qty{650}{nm}$ through $\qty{0.10}{mm}$ gives first dark places $\qty{26}{mm}$ apart at $\qty{2.0}{m}$ (@ex:wpk-laser-slit).
- The spreading of a free packet. The parts of a free packet with larger $k$ run ahead, so the width grows as $\sigma_0\sqrt{1 + (t/\tau)^2}$ with $\tau = 2m\sigma_0^2/\hbar$, while $\Delta p_x$ stays fixed (@thm:wpk-spreading). At late times $\sigma \approx (\Delta p_x/m)\,t$ (@eq:wpk-late). The time to double is $\sqrt{3}\,\tau$ (@eq:wpk-doubling). It is $\qty{3.0e-16}{s}$ for an electron with $\sigma_0 = \qty{0.1}{nm}$ and about a year for a grain of $\qty{1e-15}{kg}$ with $\sigma_0 = \qty{1}{\micro m}$ (@ex:wpk-doubling). Collisions with air and the motion of heat hide the spreading of the grain. Light in empty space has $\omega = ck$ and does not spread.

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
| $\tau$ | time scale of the spreading, $2m\sigma_0^2/\hbar$ | @sec:wpk-spreading |
| $t_2$ | time for the width to double | @sec:wpk-spreading |
| $k_\mathrm{B}$, $T$ | Boltzmann constant and temperature; in the exercises, $T$ is also a time of flight | @sec:wpk-spreading |
