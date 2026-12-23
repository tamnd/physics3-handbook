---
title: Summary
---

- A plane wave along $z$ has $E_x = E_{0x}\cos(\omega t - kz)$ and $E_y = E_{0y}\cos(\omega t - kz + \delta)$. The amplitudes $E_{0x}$, $E_{0y}$ and the phase difference $\delta$ fix its state. At one point the tip of $\mathbf{E}$ goes round a line, a circle or an ellipse in each period, about \qty{2}{fs} for visible light.
- With $\delta = 0$ or $180^\circ$ the light is linear. Linear light at the angle $\theta$ carries the fraction $\cos^2\theta$ of its irradiance in the $x$ part.
- With $E_{0x} = E_{0y}$ and $\delta = \pm 90^\circ$ the light is circular. This book names the sense as the receiver sees it: $\delta = +90^\circ$ turns clockwise and is right circular, $\delta = -90^\circ$ is left circular. At one instant right circular light lies on a right-handed helix. Engineers use the opposite names.
- In general the tip goes round an ellipse in a rectangle of sides $2E_{0x}$ and $2E_{0y}$. The light is right elliptical for $\sin\delta > 0$, and the major axis has the tilt $\tan 2\psi = 2E_{0x}E_{0y}\cos\delta/(E_{0x}^2 - E_{0y}^2)$.
- Unpolarized light changes its state at random, much faster than any sensor follows. Partly polarized light has the degree of polarization $P = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$. The clear sky reaches $P = 0.66$ at \qty{450}{nm}, $90^\circ$ from the Sun.
- A polarizer passes the part of $\mathbf{E}$ along its axis. An ideal sheet obeys Malus's law, $I = I_0\cos^2\theta$, and passes half of unpolarized light.
- A real sheet passes the fractions $T_1$ along its axis and $T_2$ across it: $I = I_0(T_1\cos^2\theta + T_2\sin^2\theta)$. $T_1/T_2$ is the extinction ratio. An HN38 sheet passes \qty{38}{\%} of unpolarized light, so $T_1 \approx 0.76$, and with $T_2 = 0.001$ the ratio is 760.
- Two real sheets pass $\tfrac12 I_\mathrm{u}(T_1^2 + T_2^2)$ when parallel and $I_\mathrm{u}T_1T_2$ when crossed. Three ideal sheets at $0^\circ$, $45^\circ$ and $90^\circ$ pass $I_\mathrm{u}/8$, and three HN38 sheets about $0.051\,I_\mathrm{u}$.
- A twisted nematic pixel lies between crossed polarizers. Without voltage the twist turns the polarization by $90^\circ$ and the pixel is bright. A few volts remove the twist and the pixel goes dark. The light of an LCD leaves linear.
- The Jones vector $\mathbf{J} = (E_{0x},\ E_{0y}e^{i\delta})$ describes fully polarized light. Right circular light is $(1,\ i)/\sqrt{2}$ and left circular light $(1,\ -i)/\sqrt{2}$. Books that write waves as $e^{i(kz - \omega t)}$ use the complex conjugate.
- An element has a Jones matrix, $\mathbf{J}_\mathrm{out} = \mathsf{M}\,\mathbf{J}_\mathrm{in}$. A polarizer at $\theta$ is the projection $\mathsf{P}(\theta) = \mathbf{u}\,\mathbf{u}^\mathsf{T}$, and a rotator is the rotation matrix $\mathsf{R}(\alpha)$. An element turned by $\theta$ has $\mathsf{R}(\theta)\,\mathsf{M}\,\mathsf{R}(-\theta)$.
- A chain of elements is the product $\mathsf{M}_3\mathsf{M}_2\mathsf{M}_1$, with the first element on the right. The order matters.
- In a uniaxial crystal, light with $\mathbf{E}$ at a right angle to the optic axis has the index $n_\mathrm{o}$, and light with $\mathbf{E}$ along it has $n_\mathrm{e}$. The birefringence is $\Delta n = n_\mathrm{e} - n_\mathrm{o}$: $-0.1722$ for calcite and $+0.0091$ for quartz at \qty{589.3}{nm}.
- The extraordinary wave at the angle $\theta$ to the optic axis has $1/n^2 = \cos^2\theta/n_\mathrm{o}^2 + \sin^2\theta/n_\mathrm{e}^2$. Its energy walks off by $\rho$, with $\tan(\theta + \rho) = (n_\mathrm{o}/n_\mathrm{e})^2\tan\theta$. In calcite at $45^\circ$, $\rho = 6.23^\circ$, so a crystal \qty{9.2}{mm} thick splits a dot into two images \qty{1.0}{mm} apart.
- The o and e images are linear at right angles to each other. A turning polarizer dims one as it brightens the other.
- A plate with the optic axis in its faces gives the phase difference $\Gamma = 2\pi\lvert\Delta n\rvert d/\lambda$ between its slow and fast axes. With the fast axis along $x$ its Jones matrix has 1 and $e^{-i\Gamma}$ on the diagonal. Quartz \qty{1.00}{mm} thick gives 14.29 waves at \qty{633}{nm}, and a quarter of a wave needs \qty{17.5}{\micro m}.

- A quarter-wave plate has $\Gamma = 90^\circ$ and a half-wave plate $\Gamma = 180^\circ$. A plate of quartz \qty{17.5}{\micro m} thick is a zero-order quarter-wave plate at \qty{632.8}{nm}.
- A quarter-wave plate turns linear light at $45^\circ$ to its fast axis into circular light, and circular light back into linear light. Other angles give elliptical light.
- A half-wave plate with its fast axis at $\theta$ turns linear light at $\alpha$ into linear light at $2\theta - \alpha$, and changes the handedness of circular light.
- A plate at $\theta$ between crossed polarizers passes $T = \sin^2 2\theta\,\sin^2(\Gamma/2)$. In white light each colour passes its own fraction, so thin crystals and stressed plastic show colours. Parallel polarizers show the complementary colours.
- Light scattered once at the angle $\gamma$ from the Sun has $P = \sin^2\gamma/(1 + \cos^2\gamma)$, with its field at a right angle to the plane through the Sun, the air and the eye. The real sky is less polarized, because some light is scattered more than once.
- Bees and desert ants find the Sun from the polarization of the sky. The mantis shrimp sees circular light with a cell that acts as a quarter-wave plate. A crystal of calcite set for equal images finds a hidden Sun.
- In the lab a phone reads the light of a laptop screen through a turning sheet. The simulated readings fit $E_\mathrm{v} = E_\mathrm{s}\cos^2(\theta - \theta_0) + E_\mathrm{d}$ with $E_\mathrm{s} = \qty{385}{lx}$ and $E_\mathrm{d} = \qty{3.20}{lx}$. With the room light taken off, the extinction ratio is about 670.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_{0x}$, $E_{0y}$ | the amplitudes of the $x$ and $y$ parts of the field | @sec:pol-states |
| $\delta$ | the phase by which the $y$ part leads the $x$ part | @sec:pol-states |
| $\psi$ | the tilt of the major axis of the ellipse from the $x$ axis | @sec:pol-states |
| $P$ | the degree of polarization | @sec:pol-states |
| $I_\mathrm{max}$, $I_\mathrm{min}$ | the largest and the smallest irradiance behind a turning polarizer | @sec:pol-states |
| $T_1$, $T_2$ | the fractions of the irradiance that a sheet passes along and across its axis | @sec:pol-polarizers |
| $I_\mathrm{u}$ | the irradiance of unpolarized light | @sec:pol-polarizers |
| $\mathbf{J}$ | the Jones vector | @sec:pol-jones |
| $\mathsf{M}$ | the Jones matrix of an element | @sec:pol-jones |
| $\mathsf{P}(\theta)$ | the Jones matrix of an ideal polarizer with its axis at $\theta$ | @sec:pol-jones |
| $\mathbf{u}$ | the unit vector along the axis of a polarizer | @sec:pol-jones |
| $\mathsf{R}(\alpha)$ | the rotation matrix, the Jones matrix of a rotator | @sec:pol-jones |
| $n_\mathrm{o}$, $n_\mathrm{e}$ | the ordinary and the extraordinary index of a crystal | @sec:pol-birefringence |
| $\Delta n$ | the birefringence, $n_\mathrm{e} - n_\mathrm{o}$ | @sec:pol-birefringence |
| $n(\theta)$ | the index of the extraordinary wave at $\theta$ to the optic axis | @sec:pol-birefringence |
| $\rho$ | the walk-off angle | @sec:pol-birefringence |
| $\Gamma$ | the phase difference of a plate | @sec:pol-birefringence |
| $\mathsf{W}(\Gamma)$ | the Jones matrix of a plate with its fast axis along $x$ | @sec:pol-birefringence |
| $T$ | the fraction that a plate between crossed polarizers passes | @sec:pol-wave-plates |
| $\gamma$ | the scattering angle, from the Sun to the point of the sky | @sec:pol-nature |
| $E_\mathrm{v}$ | the illuminance that the phone reads | @sec:pol-malus-lab |
| $E_\mathrm{s}$ | the illuminance that the sheet passes along its axis | @sec:pol-malus-lab |
| $E_\mathrm{d}$ | the dark level of the fit | @sec:pol-malus-lab |
| $E_\mathrm{r}$ | the light of the room with the lid closed | @sec:pol-malus-lab |
| $\theta_0$ | the angle at which the sheet passes most | @sec:pol-malus-lab |
