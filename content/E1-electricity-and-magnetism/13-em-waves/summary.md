---
title: Summary
---

- In empty space, Faraday's law and the Ampère-Maxwell law tie the two fields together: a changing $\mathbf{B}$ makes $\mathbf{E}$, and a changing $\mathbf{E}$ makes $\mathbf{B}$. A front of uniform fields satisfies both laws only if it moves, at the speed $1/\sqrt{\mu_0\varepsilon_0}$, with $E = vB$.
- For fields $E_x(z, t)$ and $B_y(z, t)$, the two curl equations give the wave equation $\partial^2E_x/\partial z^2 = \mu_0\varepsilon_0\,\partial^2E_x/\partial t^2$, and the same for $B_y$. In three dimensions, the curl of a curl and $\nabla\cdot\mathbf{E} = 0$ give $\nabla^2\mathbf{E} = \mu_0\varepsilon_0\,\partial^2\mathbf{E}/\partial t^2$.
- Any pattern $f(z - ct)$ solves the wave equation and moves along $+z$ at $c$ without a change of shape; $g(z + ct)$ moves along $-z$. For a wave along $+z$, $B_y = E_x/c$; for a wave along $-z$, $B_y = -E_x/c$.
- The speed $c = 1/\sqrt{\mu_0\varepsilon_0} = \const[4]{c}$ comes from two constants measured with charges and currents, and it is the speed of light. Light is an electromagnetic wave.
- A computer can step the two curl equations forward in time on a grid (the method of Yee). In a material with $4\varepsilon_0$ in place of $\varepsilon_0$, a wave moves at $c/2$.
- A sine wave $E_0\cos(kz - \omega t)$ has the wave number $k = 2\pi/\lambda$, the angular frequency $\omega = 2\pi f$, and $\omega = ck$, so $c = f\lambda$.
- In a plane wave $\mathbf{E}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t)$, the equations of Maxwell demand $\mathbf{k}\cdot\mathbf{E}_0 = 0$ and $\mathbf{B}_0 = \hat{\mathbf{k}}\times\mathbf{E}_0/c$. $\mathbf{E}$, $\mathbf{B}$ and $\hat{\mathbf{k}}$ are at right angles, $\mathbf{E}\times\mathbf{B}$ points along $\hat{\mathbf{k}}$, $E = cB$, and the two fields are in phase.
- The polarization of a wave is the path of the tip of $\mathbf{E}$ at one point: a line, a circle or an ellipse. Sunlight and lamplight are unpolarized.
- A polarizer passes the part of $\mathbf{E}$ along its axis. A grid of wires has its axis across the wires. Malus's law: $I = I_0\cos^2\theta$. An ideal polarizer passes half of unpolarized light. LCD and most OLED screens send polarized light.
- The energy per volume of the fields is $\varepsilon_0E^2/2 + B^2/(2\mu_0)$. In a wave the two parts are equal.
- The Poynting vector $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ gives the direction and the size of the flow of energy, in $\mathrm{W/m^2}$. The intensity of a plane wave is $I = \tfrac{1}{2}c\varepsilon_0E_0^2 = E_0B_0/(2\mu_0)$. Sunlight at the Earth, \qty{1361}{W/m^2}, has $E_0 \approx \qty{1.0}{kV/m}$ and $B_0 \approx \qty{3.4}{\mu T}$.
- Poynting's theorem, $\partial u/\partial t + \nabla\cdot\mathbf{S} = -\mathbf{J}\cdot\mathbf{E}$, is the conservation of energy for the fields. The energy that heats a resistor flows into it from the space around it, at a right angle to the wire, and the total is $VI$.
- Light that carries the energy $U$ carries the momentum $p = U/c$. The electric field of a wave drives charges, and its magnetic field pushes them along the direction of the wave.
- At a right angle a wave presses with $p_\mathrm{rad} = I/c$ on a black surface and $2I/c$ on a mirror. Sunlight at the Earth gives \qty{4.5e-6}{Pa} on a black surface. A solar sail gains speed with no fuel, and sunlight blows the small grains of a comet into its curved dust tail.
- For a black grain of radius $s$ and density $\rho$, the push of sunlight over the pull of the Sun is $\beta = 3L_\odot/(16\pi GM_\odot c\rho s)$, the same at every distance. For $\rho = \qty{1000}{kg/m^3}$, $\beta = (\qty{0.57}{\mu m})/s$.
- Radio waves, microwaves, infrared, visible light (\qty{400}{nm} to \qty{700}{nm}), ultraviolet, X-rays and gamma rays are one kind of wave, over more than eighteen factors of ten in wavelength.
- Charges that accelerate send out waves. Far from a short antenna, $E$ goes as $\sin\theta/r$ and the intensity as $\sin^2\theta/r^2$: no wave goes out along the rod, and $\mathbf{E}$ lies in the plane of the rod. A half-wave antenna is half a wavelength long.
- The air lets through visible light and radio waves from about \qty{1}{cm} to \qty{20}{m}. It absorbs gamma rays, X-rays, the ultraviolet and most of the infrared.
- In a microwave oven the standing wave has hot spots half a wavelength apart, so their distance $d$ and the frequency $f$ give $c = 2df$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c$ | the speed of light in vacuum, $1/\sqrt{\mu_0\varepsilon_0}$ | @sec:emw-wave-equation |
| $\nabla^2$ | the Laplacian, applied to each component of a vector field | @sec:emw-wave-equation |
| $E_0$ | the amplitude of the electric field of a sine wave | @sec:emw-plane-waves |
| $B_0$ | the amplitude of the magnetic field of a sine wave | @sec:emw-plane-waves |
| $\lambda$ | the wavelength | @sec:emw-plane-waves |
| $k$ | the wave number, $2\pi/\lambda$ | @sec:emw-plane-waves |
| $\mathbf{k}$ | the wave vector, $k\hat{\mathbf{k}}$ | @sec:emw-plane-waves |
| $\omega$ | the angular frequency $2\pi f$ | @sec:emw-plane-waves |
| $\hat{\mathbf{k}}$ | the unit vector in the direction of travel | @sec:emw-plane-waves |
| $\theta$ | the angle between $\mathbf{E}$ and the axis of a polarizer | @sec:emw-plane-waves |
| $u$ | the energy per volume of the fields | @sec:emw-energy |
| $\mathbf{S}$ | the Poynting vector | @sec:emw-energy |
| $I$ | the intensity, the mean power per area | @sec:emw-energy |
| $p$ | the momentum that a wave carries | @sec:emw-momentum |
| $p_\mathrm{rad}$ | the radiation pressure | @sec:emw-momentum |
| $L_\odot$ | the luminosity of the Sun, the power of all its light | @sec:emw-momentum |
| $\beta$ | the push of sunlight on a grain over the pull of the Sun | @sec:emw-momentum |
| $s$ | the radius of a grain | @sec:emw-momentum |
| $d$ | the distance between two neighbouring hot spots | @sec:emw-microwave-lab |
