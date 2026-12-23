---
title: Summary
---

- Some problems have constants that give no length and no time of their own. Such a problem has a similarity variable: the place and the time come into the answer only through one group. For diffusion from a layer it is $\eta = x/\sqrt{Dt}$, and the concentration is $c_\mathrm{s} F(\eta)$. Each level of the profile sits at one value of $\eta$, so it moves as $\sqrt{t}$, and the profile keeps its shape as it grows. Such a solution is self-similar. Profiles at many times, plotted against the similarity variable, fall on one curve. This collapse of the data tests the law of growth without a theory of $F$. A length of the problem, such as the height of the glass, adds a group. The solution then holds only while the spread is much smaller than that length. The time must also be much longer than the times of the start.
- The diffusion equation $\partial u/\partial t = D\,\partial^{2} u/\partial x^{2}$ holds when $D$ is constant and the medium does not move. It has no scale: $u(\lambda x, \lambda^{2} t)$ solves it when $u(x, t)$ does. A point release of the amount $M$ gives the Gaussian $u = M e^{-x^{2}/(4Dt)}/\sqrt{4\pi D t}$, with the standard deviation $\sigma = \sqrt{2Dt}$. With $D = \qty{1e-9}{m^2/s}$, ink spreads to 2.7 mm in an hour and to 13 mm in a day, and it needs 16 years for 1 m. Heat reaches half of the step in the middle of a steak 3 cm thick after 10 minutes, 0.38 times the scale $(L/2)^{2}/D$. The sum of two fronts from the faces holds only while they do not overlap much. A random walk with a step $a$ each time $\tau$ spreads as $a\sqrt{N}$, the same law with $D = a^{2}/(2\tau)$.
- Behind a strong blast front the flow is self-similar in $\xi = r/R$. A strong shock in a gas with the ratio $\gamma$ gives $\rho_2 = \rho_0(\gamma + 1)/(\gamma - 1)$, $u_2 = 2U/(\gamma + 1)$ and $p_2 = 2\rho_0 U^{2}/(\gamma + 1)$, when $p_2$ is much larger than $p_0$. Most of the air lies in a thin dense shell, and the centre is hot and thin. The energy integral gives $E = \alpha \rho_0 R^{5}/t^{2}$, with $\alpha = 0.851$ for $\gamma = 1.4$, so $R = \xi_0 (E t^{2}/\rho_0)^{1/5}$ with $\xi_0 = 1.033$. The energy goes as $\xi_0^{-5}$. Taylor's radii give $E = 16.6 \pm 0.4$ kt from the scatter, and the early and the late points give 17.8 and 15.3 kt, so $E = 17 \pm 1$ kt. That is two thirds of the 24.8 kt of Selby and colleagues. A smaller $\gamma$ of the hot air and energy lost as light can explain the gap.
- Water rises in a narrow tube because the curved surface gives the pressure difference $\Delta p = 2\gamma_\mathrm{s}\cos\theta/r_\text{t}$. While the weight of the column is small, the flow of Poiseuille gives the law of Lucas and Washburn, $h = \sqrt{\gamma_\mathrm{s} r_\text{t} \cos\theta\, t/(2\mu)}$. The push is fixed and the resistance grows with $h$, so the front moves as $\sqrt{t}$, as in diffusion. A paper towel follows the same law with a coefficient that you measure. A drop of oil that wets a plate spreads as $R \propto t^{1/10}$, the law of Tanner. The dimensions by themselves leave a function of two groups. The law of the moving edge, $\mathrm{d}R/\mathrm{d}t \approx (\gamma_\mathrm{s}/\mu)\theta^{3}/C$, fixes the exponent.
- A self-similar solution holds in a window of time, $t_1 \ll t \ll t_2$, an intermediate asymptotic. The blast becomes a sound wave near $R_0 = (E/p_0)^{1/3}$, 890 m for Trinity, and the bomb itself matters below some 10 m. Taylor's points lie between, which is why the law fits them. The tube stops at the height of Jurin $h_\text{J} = 2\gamma_\mathrm{s}\cos\theta/(w r_\text{t})$, with the time scale $\tau_\text{J}$, and $t/\tau_\text{J} = -x - \ln(1 - x)$ with $x = h/h_\text{J}$. A fit over points outside the window gives a wrong exponent. In a shock that runs inward, $R \propto (t_\text{c} - t)^{\beta}$ with $\beta = 0.717$ for $\gamma = 1.4$. The dimensions cannot give $\beta$, and the equations of the flow fix it: self-similarity of the second kind.
- In the lab a phone films a strip of paper towel in coloured water. A fit of $\log_{10} h$ against $\log_{10} t$ tests the root law. The simulated readings give $n = 0.498 \pm 0.014$ and $h^{2}/t = \qty{0.20}{cm^2/s}$ from the early points. The late points bend below the line near $h_\text{J}$, and all twelve give 0.41.
- A self-similar law holds only in its window, and the dimensions give neither the whole solution nor every exponent. Diffusion is not a flow at a fixed speed, and a wider tube does not lift water higher. The photographs of a blast give its energy only for one value of $\gamma$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c$ | the concentration of the sugar | @sec:ssm-similarity-variable |
| $c_\mathrm{s}$ | the concentration at the layer | @sec:ssm-similarity-variable |
| $x$ | the height above the layer, the place along a line, or $h/h_\text{J}$ | @sec:ssm-similarity-variable |
| $t$ | the time | @sec:ssm-similarity-variable |
| $D$ | the diffusion coefficient | @sec:ssm-similarity-variable |
| $F$ | the function of the similarity variable | @sec:ssm-similarity-variable |
| $\eta$ | the similarity variable of diffusion | @sec:ssm-similarity-variable |
| $\eta_{1/2}$ | the value of $\eta$ at the level of one half | @sec:ssm-similarity-variable |
| $\beta$ | a trial exponent of the growth, or the exponent of an inward shock | @sec:ssm-similarity-variable |
| $H$ | the height of the glass | @sec:ssm-similarity-variable |
| $u$ | the amount per unit length, or the speed of the air | @sec:ssm-diffusion |
| $\lambda$ | a factor of a change of scale | @sec:ssm-diffusion |
| $M$ | the amount of a point release | @sec:ssm-diffusion |
| $\sigma$ | the standard deviation of the cloud | @sec:ssm-diffusion |
| $L$ | the thickness of the steak | @sec:ssm-diffusion |
| $T_0$ | the temperature of the steak at the start | @sec:ssm-diffusion |
| $T_\mathrm{s}$ | the temperature of the bath | @sec:ssm-diffusion |
| $a$ | the length of a step of a random walk | @sec:ssm-diffusion |
| $\tau$ | the time of a step | @sec:ssm-diffusion |
| $N$ | the number of steps | @sec:ssm-diffusion |
| $r$ | the distance from the centre of the blast | @sec:ssm-blast |
| $R$ | the radius of the front of a blast, or of a spreading drop | @sec:ssm-blast |
| $U$ | the speed of the front | @sec:ssm-blast |
| $E$ | the energy of the blast | @sec:ssm-blast |
| $\rho_0, p_0$ | the density and the pressure of the air ahead of the front | @sec:ssm-blast |
| $\rho, p$ | the density and the pressure behind the front | @sec:ssm-blast |
| $\rho_2$ | the density right behind the front | @sec:ssm-blast |
| $u_2$ | the speed of the gas right behind the front | @sec:ssm-blast |
| $p_2$ | the pressure right behind the front | @sec:ssm-blast |
| $\gamma$ | the ratio of the heat capacities of the gas | @sec:ssm-blast |
| $\xi$ | the similarity variable of the blast, $r/R$ | @sec:ssm-blast |
| $f$ | the profile of the speed | @sec:ssm-blast |
| $g$ | the profile of the density | @sec:ssm-blast |
| $h$ | the profile of the pressure, or the height of a column of liquid | @sec:ssm-blast |
| $\alpha$ | the number in the energy of the blast | @sec:ssm-blast |
| $\xi_0$ | the constant of the blast law | @sec:ssm-blast |
| $A$ | the intercept of the fit with the exponent fixed | @sec:ssm-blast |
| $r_\text{t}$ | the inner radius of the tube | @sec:ssm-rising-liquids |
| $\gamma_\mathrm{s}$ | the surface tension | @sec:ssm-rising-liquids |
| $\theta$ | the contact angle, or the angle at the edge of a drop | @sec:ssm-rising-liquids |
| $\Delta p$ | the pressure difference across the curved surface | @sec:ssm-rising-liquids |
| $\mu$ | the viscosity of the liquid | @sec:ssm-rising-liquids |
| $w$ | the weight per unit volume of the liquid | @sec:ssm-rising-liquids |
| $h_\text{J}$ | the height of Jurin | @sec:ssm-rising-liquids |
| $\tau_\text{J}$ | the time scale of the rise | @sec:ssm-rising-liquids |
| $V$ | the volume of the drop | @sec:ssm-rising-liquids |
| $C$ | the number in the law of the moving edge | @sec:ssm-rising-liquids |
| $R_0$ | the radius of the ball that the energy fills at the pressure $p_0$ | @sec:ssm-limits |
| $t_1$ | the longest time of the start | @sec:ssm-limits |
| $t_2$ | the shortest time of the walls | @sec:ssm-limits |
| $t_\text{c}$ | the time when the inward front reaches the centre | @sec:ssm-limits |
| $n$ | the slope of the line on log scales | @sec:ssm-wicking-lab |
| $k$ | the intercept of the line on log scales | @sec:ssm-wicking-lab |
