---
title: Summary
---

- A stretched cord under one weight is two straight lines. With the tension $F_\mathrm{T}$, a weight $F$ at $x'$ pulls the cord down by $(F/F_\mathrm{T})\,x'(L - x')/L$ under it, and the slope drops by $F/F_\mathrm{T}$ there. A bag of \qty{50}{g} at \qty{30}{cm} on a cord \qty{1.20}{m} long with \qty{6.0}{N} gives \qty{18.4}{mm}.
- The shape for a unit load is the response to a point load, the Green's function $G(x, x') = x_<(L - x_>)/L$ of $-u'' = \delta(x - x')$ with fixed ends.
- The cord equation is linear, so the shape under many loads is the sum of their tents, and a spread load is a row of point loads: $u = \int G(x, x')\,w(x')\,\mathrm{d}x'/F_\mathrm{T}$. An even load gives the parabola $wx(L - x)/(2F_\mathrm{T})$. A power line \qty{300}{m} long with \qty{15.97}{N/m} and \qty{28}{kN} sags \qty{6.42}{m}, within \qty{4}{mm} of the catenary.
- For $-(pu')' + qu = f$ with a condition at each end, take $u_1$ that meets the left condition and $u_2$ that meets the right one. Then $G = u_1(x_<)\,u_2(x_>)/C$ with $C = p(u_1'u_2 - u_1u_2')$, a constant. The recipe fails when $C = 0$, when one free shape meets both conditions.
- A copper wire \qty{1.0}{mm} thick, \qty{30}{cm} between blocks at room temperature, losing heat to still air, has $1/m = \qty{7.1}{cm}$. A heater of \qty{0.20}{W} at its middle raises it by \qty{21.9}{K}; with no air it would be \qty{47.7}{K}.
- For an equation of that form, with the same kind of condition on both sides, $G(x, x') = G(x', x)$: reciprocity of response. A heater at \qty{5}{cm} warms \qty{15}{cm} by \qty{4.08}{K}, and the reverse is the same. A wire drawn along its length warms points downstream more.
- In time both conditions sit at the start. The Green's function of the damped oscillator is zero before the kick and a damped sine after it, $G = h(t - t')$, the impulse response of Chapter 4, and its transform is the transfer function of Chapter 5. It depends only on $t - t'$ and is not symmetric.
- A car corner of \qty{350}{kg} at \qty{1.2}{Hz} with $\gamma = 0.30\,\omega_0$ sinks \qty{3.70}{cm} under a passenger of \qty{75}{kg}. Loaded at once it overshoots to \qty{5.07}{cm}; over \qty{0.2}{s}, \qty{4.95}{cm}; over \qty{1.0}{s}, \qty{3.95}{cm}. A load is sudden when it comes on in a small part of a period.
- The Green's function of $-\nabla^2$ in all of space is $1/(4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert)$, and the potential of any charge is the sum of the potentials of its pieces.
- Above a grounded sheet, a charge $q$ at the height $z_0$ has the potential of $q$ and an image $-q$ at the depth $z_0$. The sheet carries $\sigma = -qz_0/\bigl(2\pi(s^2 + z_0^2)^{3/2}\bigr)$, $-q$ in all, half of it within $\sqrt{3}\,z_0$, and the charge is pulled toward the sheet with $q^2/(16\pi\varepsilon_0z_0^2)$.
- A speck of toner \qty{8}{\micro m} across with \qty{20}{\micro C/g} clings to a metal drum with about \qty{4.9e-9}{N}, some $1700$ times its weight, so printers move toner with fields.
- The Green's function of the heat equation is the kernel of Chapter 6, switched on at the moment of the touch and divided by $\rho c_pA$. A sensor at the distance $x$ is warmest after $x^2/(2D)$. A touch of \qty{10}{J} on a copper rod \qty{4.0}{mm} across warms it by \qty{1.86}{K} at \qty{3}{cm} after \qty{3.87}{s}, and by \qty{0.93}{K} at \qty{6}{cm} after \qty{15.5}{s}. Heat has no front.
- On a cord an impulse $J$ raises a flat step $J/(2\mu c)$, whose edges run apart at the speed $c$. The Green's function is zero outside the light cone $\lvert x - x'\rvert < c(t - t')$. On the cord of the opening, $c = \qty{31.6}{m/s}$, and \qty{2.0}{mN s} raises \qty{5.27}{mm}.
- In space the retarded Green's function is $\delta(t - t' - R/c)/(4\pi R)$: a sharp click, late by $R/c$, falling as $1/R$, with silence behind it. Phones at \qty{2.0}{m} and \qty{5.0}{m} hear a pop after \qty{5.83}{ms} and \qty{14.58}{ms}, $8$ decibels apart.
- A Green's function is a sum over modes, $\sum_n X_n(x)X_n(x')/(N_n\lambda_n)$, symmetric at a glance. The first mode gives \qty{81}{\%} of the tent at the middle of the cord; a bag near a post needs many more.
- Shaken at $\omega = ck$, each term gets the denominator $(n\pi/L)^2 - k^2$, with a pole at the frequency of its mode. A force of \qty{0.10}{N} at the middle of the cord swings it by \qty{5.0}{mm} when slow, \qty{6.37}{mm} at half of $f_1 = \qty{13.2}{Hz}$, without bound at $f_1$, and not at all at $2f_1$.
- One dip of a bag at the middle gives the tension, $F_\mathrm{T} = FL/(4d)$, and then every other dip is a prediction. An elastic cord keeps its tension under the bags and stays linear; a steel wire does not.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the length of the cord or of a wire | @sec:grn-string |
| $F_\mathrm{T}$ | the tension of the cord | @sec:grn-string |
| $u$ | the dip of the cord below the line of its posts | @sec:grn-string |
| $x'$ | the place of the point load | @sec:grn-string |
| $F$ | the weight of a bag, or the force of the image | @sec:grn-string |
| $d$ | the depth of the cord under the bag | @sec:grn-string |
| $w$ | the load per length of the cord | @sec:grn-string |
| $G(x, x')$ | the Green's function, the response to a unit point load | @sec:grn-string |
| $x_<$ | the smaller of $x$ and $x'$ | @sec:grn-string |
| $x_>$ | the larger of $x$ and $x'$ | @sec:grn-string |
| $f(x)$ | the load of the general equation | @sec:grn-construction |
| $p(x)$ | the coefficient of the derivative term in the form of Chapter 8 | @sec:grn-construction |
| $q(x)$ | the coefficient of the undifferentiated term | @sec:grn-construction |
| $u_1$ | the free solution that meets the left condition | @sec:grn-construction |
| $u_2$ | the free solution that meets the right condition | @sec:grn-construction |
| $C$ | the constant $p(u_1'u_2 - u_1u_2')$ of the recipe | @sec:grn-construction |
| $\theta$ | the temperature of the wire above the room | @sec:grn-construction |
| $k$ | the thermal conductivity, a spring stiffness, or the wavenumber $\omega/c$ | @sec:grn-construction |
| $m$ | the inverse heat length $\sqrt{hP/kA}$ of a wire, or a mass | @sec:grn-construction |
| $\mathcal{L}$ | the operator $-(pu')' + qu$ | @sec:grn-construction |
| $\rho$ | the density of copper, or the charge density | @sec:grn-construction |
| $G(t, t')$ | the causal Green's function, the impulse response | @sec:grn-oscillator |
| $\phi$ | the electric potential | @sec:grn-poisson |
| $q$ | the point charge above the sheet | @sec:grn-poisson |
| $z_0$ | the height of the charge above the sheet | @sec:grn-poisson |
| $\sigma$ | the charge on each square metre of the sheet | @sec:grn-poisson |
| $D$ | the diffusivity $k/\rho c_p$ | @sec:grn-heat-wave |
| $\mu$ | the mass per length of the cord | @sec:grn-heat-wave |
| $c$ | the speed of waves on the cord or of sound | @sec:grn-heat-wave |
| $G_\omega(x, x')$ | the Green's function of the cord shaken at $\omega$ | @sec:grn-modes |
