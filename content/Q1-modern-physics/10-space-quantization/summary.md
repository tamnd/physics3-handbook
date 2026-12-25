---
title: Summary
---

- Atoms as small magnets. An electron on an orbit is a current loop with the moment $\boldsymbol{\mu} = -(e/2m_\mathrm{e})\mathbf{L}$ (@eq:stg-orbital-moment). The gyromagnetic ratio $\gamma = e/(2m_\mathrm{e})$ holds for any closed orbit under a central force (@thm:stg-moment-orbit). With $L = n\hbar$ the moments are whole multiples of the Bohr magneton, $\mu_\mathrm{B} = e\hbar/(2m_\mathrm{e}) = \qty{9.274e-24}{J/T} = \qty{5.788e-5}{eV/T}$ (@eq:stg-bohr-magneton). The first orbit of hydrogen carries $\qty{1.054}{mA}$ round an area of $\qty{8.80e-21}{m^2}$. In $\qty{1}{T}$, $\mu_\mathrm{B}B$ is $2.24 \times 10^{-3}$ of $k_\mathrm{B}T$ at $\qty{300}{K}$, so a field barely lines up atomic magnets (@ex:stg-thermal). A field makes the moment precess at $\omega_\mathrm{L} = eB/(2m_\mathrm{e})$, $\qty{14.0}{GHz}$ in $\qty{1}{T}$, with $\mu_z$ unchanged (@eq:stg-larmor).
- The force in a non-uniform field. A small magnet with a fixed moment feels $\mathbf{F} = \nabla(\boldsymbol{\mu}\cdot\mathbf{B})$ (@eq:stg-force), which is zero in a uniform field. Precession averages the sideways components, so $F_z = \mu_zG$ with $G = \partial B_z/\partial z$ (@eq:stg-force-z). A knife edge facing a groove gives about $\qty{1000}{T/m}$. There a silver atom with $\mu_\mathrm{B}$ feels 5280 times its weight and moves $\qty{0.078}{mm}$ sideways in $\qty{3.5}{cm}$ at $\qty{639}{m/s}$ (@ex:stg-force). Moments in random directions have $\mu_z$ spread evenly between $-\mu$ and $\mu$ (@der:stg-classical-band), so a classical beam gives one band, densest at its centre.
- The Stern-Gerlach experiment. The component of $\mathbf{L}$ along a field takes the values $m_l\hbar$ with $m_l = -l, \ldots, l$ (@eq:stg-lz), so $\mu_z = -m_l\mu_\mathrm{B}$ and a beam splits into $2l + 1$ beams (@law:stg-space-quantization). In 1922 a ribbon of silver atoms from an oven at $\qty{1323}{K}$ crossed a magnet $\qty{3.5}{cm}$ long. The trace split into two bands with no atoms between them, $b = \qty{0.20}{mm}$ apart at the middle (@xp:stg-1922). Two beams with $\mu_z = \pm\mu$ land $\Delta = \mu GD^2/(2K)$ apart (@eq:stg-splitting). The beam has the mean kinetic energy $2k_\mathrm{B}T$, which gives $\qty{0.281}{mm}$ at the gradient $\qty{1.81}{T/mm}$. The densest part of a band holds atoms with $K = 3k_\mathrm{B}T$. At $\qty{0.201}{mm}$ from the edge the trace then gives $1.07\,\mu_\mathrm{B}$, and a model with the blur of the slit gives $0.95\,\mu_\mathrm{B}$ (@ex:stg-moment-1922). The unknown distance of the beam from the edge allows 0.73 to $1.26\,\mu_\mathrm{B}$.
- Spin. An orbital moment gives an odd number of beams, and the 5s electron of silver has $l = 0$. The two beams come from the spin of the electron, $s = \tfrac12$ with $S_z = m_s\hbar$, $m_s = \pm\tfrac12$ (@eq:stg-sz), proposed by Uhlenbeck and Goudsmit in 1925. Its moment is $\mu_z = -g\,m_s\mu_\mathrm{B}$ with $g = 2.00231930436$ (@eq:stg-spin-moment), so $\mu_z = \mp 1.00116\,\mu_\mathrm{B}$. The agreement of 1922 with Bohr's orbit was a coincidence, since a half and a factor of 2 cancel. In 1927 hydrogen atoms in the ground state, with no orbital moment, also split in two.

- Filters in a row. A magnet with one beam blocked is a filter. Atoms from a filter $+z$ all pass a second filter $+z$. A magnet $x$ splits them half and half. A magnet $z$ after the filter $+x$ splits them half and half again, so a quarter end in $-z$ (@fig:stg-filters). A filter at the angle $\theta$ passes the fraction $P_+ = \cos^2(\theta/2)$ (@eq:stg-tilted). One at $90^\circ$ passes half, and only the opposite filter, at $180^\circ$, stops all. The mean $\langle S_\theta \rangle = \tfrac12\hbar\cos\theta$ follows the classical projection, but each atom gives $\pm\tfrac12\hbar$ (@eq:stg-mean-spin). Filters $+z$, $+x$ and $-z$ pass one eighth of the atoms from the oven, and none without the middle one (@ex:stg-zxz).
- The Zeeman effect. In the field $B$ a level splits into $2l + 1$ sublevels $E = E_0 + m_l\mu_\mathrm{B}B$ (@eq:stg-zeeman-levels). A jump changes $m_l$ by $0$ or $\pm 1$, so a line whose levels carry no spin moment splits into three. They lie $\Delta f = eB/(4\pi m_\mathrm{e})$ apart, $\qty{14.0}{GHz}$ in $\qty{1}{T}$ (@eq:stg-zeeman-df), or $\Delta\lambda = eB\lambda^2/(4\pi m_\mathrm{e}c)$ (@eq:stg-zeeman-dl). A line at $\qty{500}{nm}$ in $\qty{0.3}{T}$ moves by $\qty{0.0035}{nm}$ (@ex:stg-zeeman-500). In 1896 Zeeman's widened sodium lines gave $e/m$ of about $\qty{1e11}{C/kg}$ for a negative charge. In 1908 Hale found 0.26 to $\qty{0.29}{T}$ in sunspots. An iron line with $g_\mathrm{eff} = 2.5$ shifted by $\qty{0.010}{nm}$ means $\qty{0.22}{T}$ (@ex:stg-sunspot). Lines that split into more than three parts, the anomalous effect, need the spin.
- The lab. On the axis of a disc magnet the field falls as $1/z^3$ (@eq:stg-axis-field) and its gradient is $3B/z$ (@eq:stg-axis-gradient). A second magnet feels $\mu'G$, and the force changes sign when the magnet is turned over. The simulated record gives the slope $-3.00 \pm 0.03$, $\mu = \qty{0.240}{A.m^2}$ from the field, and $\mu' = (0.238 \pm 0.003)\ \mathrm{A\,m^2}$ from the force against the gradient. The error of $k$ enters every point in the same way and is added to the scatter (@lab:stg-magnet-gradient). That is $1.86\,\mu_\mathrm{B}$ for each iron atom, near the $2.2\,\mu_\mathrm{B}$ of pure iron.
- Misconceptions. The silver atom is neutral, and a uniform field does not push a magnet. Spin is not a turning ball, which would need 171 times the speed of light. The two spots are not two kinds of atom, a filter at $90^\circ$ passes half, and the moment of silver comes from one electron (@sec:stg-misconceptions).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\boldsymbol{\mu}$ | magnetic moment | @sec:stg-atomic-magnets |
| $\mu_z$ | component of the moment along the field | @sec:stg-atomic-magnets |
| $\mathbf{L}$ | orbital angular momentum | @sec:stg-atomic-magnets |
| $m_\mathrm{e}$ | mass of the electron | @sec:stg-atomic-magnets |
| $v$ | speed of the electron; in @sec:stg-gradient and @sec:stg-experiment, speed of the atom | @sec:stg-atomic-magnets |
| $r$ | radius of the orbit | @sec:stg-atomic-magnets |
| $\gamma$ | gyromagnetic ratio | @sec:stg-atomic-magnets |
| $q$, $m$ | charge and mass of an orbiting particle | @sec:stg-atomic-magnets |
| $T_\mathrm{p}$ | period of the orbit | @sec:stg-atomic-magnets |
| $A$ | area of the orbit | @sec:stg-atomic-magnets |
| $I$ | current of the orbit | @sec:stg-atomic-magnets |
| $\mu_\mathrm{B}$ | Bohr magneton | @sec:stg-atomic-magnets |
| $n$ | number of a Bohr orbit | @sec:stg-atomic-magnets |
| $v_1$, $a_0$ | speed and radius in the first orbit of Bohr | @sec:stg-atomic-magnets |
| $\mathbf{B}$, $B$ | magnetic field and its strength | @sec:stg-atomic-magnets |
| $U$ | energy of a moment in a field | @sec:stg-atomic-magnets |
| $T$ | temperature | @sec:stg-atomic-magnets |
| $k_\mathrm{B}$ | Boltzmann constant | @sec:stg-atomic-magnets |
| $\boldsymbol{\tau}$ | torque | @sec:stg-atomic-magnets |
| $\omega_\mathrm{L}$ | Larmor angular frequency | @sec:stg-atomic-magnets |
| $\theta$ | angle between the moment and the field; in @sec:stg-filters, angle between the axes of two filters | @sec:stg-atomic-magnets |
| $\mathbf{F}$, $F_z$ | force on a moment and its component along the field | @sec:stg-gradient |
| $B_z$ | component of the field along $z$ | @sec:stg-gradient |
| $G$ | field gradient $\partial B_z/\partial z$ | @sec:stg-gradient |
| $m_\mathrm{Ag}$ | mass of a silver atom | @sec:stg-gradient |
| $D$ | length of the magnet | @sec:stg-gradient |
| $t$ | time in the magnet | @sec:stg-gradient |
| $P$ | fraction of the moments | @sec:stg-gradient |
| $l$ | orbital quantum number | @sec:stg-experiment |
| $m_l$ | magnetic quantum number | @sec:stg-experiment |
| $L_z$ | component of the angular momentum along the field | @sec:stg-experiment |
| $a$, $b$ | gap between the bands and distance between their middles | @sec:stg-experiment |
| $K$ | kinetic energy of an atom | @sec:stg-experiment |
| $\Delta$ | distance between the two beams at the plate | @sec:stg-experiment |
| $\mathbf{S}$, $S_z$ | spin of the electron and its component along the field | @sec:stg-spin |
| $s$ | spin quantum number | @sec:stg-spin |
| $m_s$ | spin magnetic quantum number | @sec:stg-spin |
| $g$ | g-factor | @sec:stg-spin |
| $\boldsymbol{\mu}_s$ | moment of the spin | @sec:stg-spin |
| $P_+$, $P_-$ | fractions that pass into the beams $+\theta$ and $-\theta$ | @sec:stg-filters |
| $\langle S_\theta \rangle$ | mean component of the spin along the axis at the angle $\theta$ | @sec:stg-filters |
| $E$, $E_0$ | energy of a sublevel in a field and of the level without a field | @sec:stg-zeeman |
| $E_\mathrm{ph}$ | energy of the photon without a field | @sec:stg-zeeman |
| $\Delta f$ | spacing of the Zeeman lines in frequency | @sec:stg-zeeman |
| $\lambda$, $\Delta\lambda$ | wavelength of a line and spacing of its Zeeman lines in wavelength | @sec:stg-zeeman |
| $g_\mathrm{eff}$ | effective g-factor of a spectral line | @sec:stg-zeeman |
| $\mu_0$ | magnetic constant | @sec:stg-magnet-lab |
| $z$ | distance from the centre of a magnet along its axis | @sec:stg-magnet-lab |
| $\mu'$ | moment of the second magnet in the lab | @sec:stg-magnet-lab |
| $k$ | the product $Bz^3$, the same at every distance on the axis | @sec:stg-magnet-lab |
| $\Delta M$ | change of the scale reading | @sec:stg-magnet-lab |
