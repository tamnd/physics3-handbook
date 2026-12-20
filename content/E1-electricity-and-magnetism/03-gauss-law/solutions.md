---
title: Solutions
---

## Check yourself

::: answer chk:gau-ready
1. $4\pi r^2$. It grows by a factor of 4.
2. $E = kq/r^2 = \qty{899}{N/C}$, pointing away from the charge.
3. $\mathbf{E}\cdot\hat{\mathbf{n}} = E\cos 60° = \qty{100}{N/C}$.
4. It is much weaker. The two fields almost cancel, and the rest falls as $1/r^3$, the field of a dipole.
5. $\int_0^{2\pi}\int_0^{\pi} r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 2\pi \times 2 \times r^2 = 4\pi r^2$.
:::

::: answer chk:gau-flux
1. The normal makes the angle $60°$ with the field, so the flux is $\qty{0.50}{m^2} \times \qty{300}{N/C} \times \cos 60° = \qty{75}{N m^2/C}$.
2. The flux changes sign. Its size stays the same.
3. Each field line that enters the surface leaves it again, so the inward and the outward flux cancel. In symbols, $\oint \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \mathbf{E}\cdot\oint \hat{\mathbf{n}}\,\mathrm{d}A$, and the sum of the area vectors of a closed surface is zero.
:::

::: answer chk:gau-law
1. The enclosed charge is \qty{-2.0}{nC}, so the flux is $q_\text{enc}/\varepsilon_0 = \qty{-226}{N m^2/C}$. The charge outside adds nothing.
2. Not always. A closed surface in a uniform field has zero flux, and the field on it is not zero. A sphere round a dipole is another example.
3. No. Both surfaces enclose the same charge, so both have the flux $q/\varepsilon_0$.
4. The flux of a point charge through a sphere would be $E \times 4\pi r^2 \propto 1/r$, so it would depend on the size of the sphere. The flux of a charge outside a surface would not cancel either.
:::

::: answer chk:gau-symmetry
1. Zero at $R/2$. At $2R$ the field is $kQ/(2R)^2 = kQ/(4R^2)$, pointing away from the centre if $Q > 0$.
2. The flux of a line passes through the side of a cylinder, whose area grows as $r$, so $E \propto 1/r$. The flux of a plane passes through the ends of a pillbox, whose area does not change with the distance, so $E$ does not change. In the line picture, lines from a line spread in one direction only, and lines from a plane do not spread.
3. No. The cube has no symmetry that fixes the direction of $\mathbf{E}$ and makes its size constant on a closed surface. The law is still true, but it does not give $E$.
4. Near the top of the core, at about $0.55R_\oplus$. There the uniform Earth gives about $0.55\,g_0$ and the Earth with a dense core about $1.09\,g_0$.
:::

::: answer chk:gau-conductors
1. On its outer surface, spread evenly. The field at its centre is zero.
2. $\sigma = -\varepsilon_0 E = \qty{-4.43e-9}{C/m^2}$, about \qty{-4.4}{nC/m^2}. The charge is negative, because the field points into the surface.
3. The inner surface carries \qty{-2}{nC} and the outer surface \qty{+2}{nC}.
4. Between the wires there is no metal. The charges on the wires make the field zero in the wires, but they cannot cancel it at every point of the gaps, so some field goes in through them.
:::

::: answer chk:gau-divergence
1. $\nabla\cdot\mathbf{E} = \alpha = \qty{3.0}{N/(C m)}$, and $\rho = \varepsilon_0\alpha = \qty{2.66e-11}{C/m^3}$.
2. No. A uniform field has zero divergence everywhere. So has the field of a charge outside the region.
3. The arrows get shorter to the right. Less flux leaves through the right face of the box than enters through the left face.
4. $\nabla\cdot\mathbf{E} = (1/r^2)\,\mathrm{d}(br)/\mathrm{d}r = b/r^2$, so $\rho = \varepsilon_0 b/r^2$.
:::

::: answer chk:gau-ice-pail-lab
1. Your body is a conductor. A touch lets charge flow between the tin and you, so the charge of the tin is no longer zero, and the leaf no longer shows the charge of the straw.
2. The charge on the outer wall does not depend on the place of the straw inside, as Gauss's law predicts.
3. The charge of the straw is spread over its last \qty{4}{cm}, so the upper end of the charged part is \qty{4}{cm} above the tip. That end must also be well inside.
:::

## Exercises

::: answer exr:gau-window
\qty{24.6}{N m^2/C}. Largest, \qty{30.0}{N m^2/C}, at \qty{0}{°}; zero at \qty{90}{°}.
:::

::: solution exr:gau-window
The area is $A = \qty{0.50}{m} \times \qty{0.40}{m} = \qty{0.20}{m^2}$. By @eq:gau-flux-flat, $\Phi_E = EA\cos\theta = \qty{150}{N/C} \times \qty{0.20}{m^2} \times \cos 35° = \qty{24.6}{N m^2/C}$. The flux is largest, $EA = \qty{30.0}{N m^2/C}$, when the normal is along the field, and zero when the field runs along the window, at \qty{90}{°}.
:::

::: answer exr:gau-sphere-inward
The flux is \qty{-1.57e3}{N m^2/C}, and the charge inside is \qty{-13.9}{nC}.
:::

::: solution exr:gau-sphere-inward
The field is along $-\hat{\mathbf{n}}$ with a constant size, so $\Phi_E = -E \times 4\pi r^2 = -\qty{2.0e3}{N/C} \times 4\pi \times (\qty{0.25}{m})^2 = \qty{-1.57e3}{N m^2/C}$. Gauss's law gives $q_\text{enc} = \varepsilon_0\Phi_E = \qty{-1.39e-8}{C}$, about \qty{-13.9}{nC}.
:::

::: answer exr:gau-count-lines
A net charge of \qty{2.0}{nC}. Yes: for example \qty{3.0}{nC} and \qty{-1.0}{nC} together.
:::

::: solution exr:gau-count-lines
The net number of lines that go out is $30 - 6 = 24$. At 12 lines for each nanocoulomb, the enclosed charge is $24/12 = 2.0$ nanocoulombs. The count gives only the net charge. Charges of \qty{3.0}{nC} and \qty{-1.0}{nC} give the same count: 36 lines start on the positive charge, 12 of them end on the negative charge inside, and 24 leave.
:::

::: answer exr:gau-can
The ends: \qty{-9.42}{N m^2/C} where the field enters and \qty{+9.42}{N m^2/C} where it leaves. The side: zero. The total: zero.
:::

::: solution exr:gau-can
Each end has the area $\pi r^2 = \qty{3.14e-2}{m^2}$. At the end where the field enters, the outward normal is against the field, and the flux is $-E\pi r^2 = \qty{-9.42}{N m^2/C}$. At the other end it is $+\qty{9.42}{N m^2/C}$. On the curved side the field runs along the surface, so $\mathbf{E}\cdot\hat{\mathbf{n}} = 0$. The total is zero, as for each closed surface in a uniform field.
:::

::: answer exr:gau-off-centre
The flux does not change. The field on the sphere changes. No, Gauss's law by itself does not give it.
:::

::: solution exr:gau-off-centre
The flux depends only on the enclosed charge, so it stays $q/\varepsilon_0$. The field on the sphere is now stronger on the side near the charge and weaker on the far side, and it is not along the normal. Since $E$ is not constant on the sphere, we cannot take it out of the integral, and the law gives only the total flux, not $E$ at each point. Coulomb's law gives the field.
:::

::: answer exr:gau-metal-sphere
On the surface. $\sigma = \qty{1.06e-7}{C/m^2}$, $E = \qty{1.20e4}{N/C}$ immediately outside, and zero at the centre.
:::

::: solution exr:gau-metal-sphere
The charge of a conductor sits on its surface (@der:gau-conductor-charge). With no other charges near, the ball is symmetric, so the charge spreads evenly: $\sigma = Q/(4\pi R^2) = \qty{30e-9}{C}/(4\pi \times \qty{0.0225}{m^2}) = \qty{1.06e-7}{C/m^2}$. By @eq:gau-conductor-surface, $E = \sigma/\varepsilon_0 = \qty{1.20e4}{N/C}$, pointing away from the ball. This is the field $kQ/R^2$ of a point charge at the centre, as it must be. At the centre, and at every point of the metal, the field is zero.
:::

::: answer exr:gau-shell-cavity
(a) \qty{-5.0}{nC} on the inner surface and \qty{+5.0}{nC} on the outer surface. (b) \qty{180}{N/C}, away from $O$. (c) No.
:::

::: solution exr:gau-shell-cavity
(a) A Gaussian sphere in the metal of the shell has zero flux, so it encloses zero charge: the inner surface carries $-q = \qty{-5.0}{nC}$. The shell has no net charge, so the outer surface carries $+q = \qty{+5.0}{nC}$. (b) The charge on the outer surface spreads evenly, because $q$ and the inner charge together give no field in the metal or outside. A Gaussian sphere of radius $r = \qty{0.50}{m}$ encloses $q - q + q = q$, so $E = kq/r^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-9}{C}/(\qty{0.50}{m})^2 = \qty{180}{N/C}$. (c) No. When $q$ moves, only the charge on the inner surface changes (@sec:gau-conductors).
:::

::: answer exr:gau-div-plane
$\nabla\cdot\mathbf{E} = \qty{2.0e3}{N/(C m)}$ and $\rho = \qty{1.77e-8}{C/m^3}$, the same at every point. Yes, there is charge at the origin.
:::

::: solution exr:gau-div-plane
By @eq:gau-div-cartesian, $\nabla\cdot\mathbf{E} = \alpha + \beta = \qty{3.0e3}{N/(C m)} - \qty{1.0e3}{N/(C m)} = \qty{2.0e3}{N/(C m)}$, the same at every point. By @eq:gau-differential, $\rho = \varepsilon_0(\alpha + \beta) = \qty{1.77e-8}{C/m^3}$. The charge per volume does not depend on the field at a point, but on how the field changes near it. At the origin the field is zero, and the charge per volume is the same as everywhere else.
:::

::: answer exr:gau-edge-charge
The total flux is $q/(4\varepsilon_0)$. The two faces that contain the edge have zero flux.
:::

::: solution exr:gau-edge-charge
Four equal cubes share the edge, @fig:gau-exr-edge-charge. Together they make a box that encloses the charge, so the flux out of the box is $q/\varepsilon_0$. The four cubes are placed in the same way round the charge, so each one has a quarter of the flux, $q/(4\varepsilon_0)$. The two faces that contain the edge also contain the charge. The field of the charge points along each line from the charge, so on these faces it lies in the face, and $\mathbf{E}\cdot\hat{\mathbf{n}} = 0$.
:::

::: answer exr:gau-rho-r
(a) $Q = \pi\rho_0 R^3$. (c) $Q = \qty{6.28}{nC}$; $E = \qty{1.41e3}{N/C}$ at $R/2$ and \qty{5.65e3}{N/C} at the surface.
:::

::: solution exr:gau-rho-r
(a) A thin shell at radius $r$ holds the charge $\rho\,4\pi r^2\,\mathrm{d}r$. So $Q = \int_0^R \rho_0 (r/R)\,4\pi r^2\,\mathrm{d}r = 4\pi\rho_0 R^4/(4R) = \pi\rho_0 R^3$. (b) The same integral up to $r < R$ gives $q_\text{enc} = \pi\rho_0 r^4/R = Q r^4/R^4$. The symmetry is spherical, so on a sphere of radius $r$ the field is radial and constant, and $E \times 4\pi r^2 = q_\text{enc}/\varepsilon_0$. So $E = Q r^4/(4\pi\varepsilon_0 R^4 r^2) = kQr^2/R^4$. Outside, $q_\text{enc} = Q$ and $E = kQ/r^2$. At $r = R$ both give $kQ/R^2$. (c) $Q = \pi \times \qty{2.0e-6}{C/m^3} \times (\qty{0.10}{m})^3 = \qty{6.28e-9}{C}$. At $r = R/2$, $E = kQ/(4R^2) = \qty{1.41e3}{N/C}$; at the surface, $E = kQ/R^2 = \qty{5.65e3}{N/C}$.
:::

::: answer exr:gau-thick-shell
At $P_1$ zero; at $P_2$ \qty{1.90e3}{N/C}; at $P_3$ \qty{1.40e3}{N/C}, both pointing away from the centre.
:::

::: solution exr:gau-thick-shell
Use spheres through each point. Through $P_1$ the sphere encloses no charge, so $E = 0$. The charge fills the volume between $a$ and $b$ evenly, so the sphere through $P_2$ encloses the fraction $(r^3 - a^3)/(b^3 - a^3) = (3.375 - 1)/(8 - 1) = 0.339$ of $Q$, which is \qty{4.75}{nC}. Then $E = kq_\text{enc}/r^2 = \qty{1.90e3}{N/C}$, from $8.99 \times 10^9 \times 4.75 \times 10^{-9}/0.15^2$ in N/C. Through $P_3$ the sphere encloses all of $Q$, and $E = kQ/r^2 = \qty{1.40e3}{N/C}$.
:::

::: answer exr:gau-two-sheets
I: \qty{113}{N/C} to the left. II: \qty{226}{N/C} to the right. III: \qty{113}{N/C} to the right.
:::

::: solution exr:gau-two-sheets
By @eq:gau-plane, sheet 1 makes a field of size $\sigma_1/(2\varepsilon_0) = \qty{169}{N/C}$ that points away from it on both sides. Sheet 2 makes $|\sigma_2|/(2\varepsilon_0) = \qty{56.5}{N/C}$ that points toward it on both sides. In region I, sheet 1 pushes to the left and sheet 2 pulls to the right: $169 - 56.5 = 113$ N/C to the left. In region II both point to the right: $169 + 56.5 = 226$ N/C. In region III sheet 1 points to the right and sheet 2 to the left: \qty{113}{N/C} to the right. Far from both sheets the field is the field of one sheet with $\sigma_1 + \sigma_2 = \qty{2.0}{nC/m^2}$, as it must be.
:::

::: answer exr:gau-wire-breakdown
About \qty{1.7e-7}{C/m}, or \qty{0.17}{µC/m}.
:::

::: solution exr:gau-wire-breakdown
The field at the surface of the wire is $\lambda/(2\pi\varepsilon_0 r)$, @eq:gau-line. Set it equal to the breakdown field: $\lambda = 2\pi\varepsilon_0 r E = 2\pi \times \const{epsilon_0} \times \qty{1.0e-3}{m} \times \qty{3e6}{N/C} = \qty{1.7e-7}{C/m}$. For a given charge per length, the field at the surface falls as $1/r$, so a thick wire has a weaker field at its surface. A thick wire, or a bundle of wires that acts as one thick wire, keeps the field below the value at which the air starts to conduct and the line loses energy.
:::

::: answer exr:gau-linear-field
The flux is \qty{2.0}{N m^2/C}, and the charge inside is \qty{1.77e-11}{C}. It is spread out evenly, with \qty{1.77e-8}{C/m^3}.
:::

::: solution exr:gau-linear-field
The field is along $x$, so only the two faces across $x$ have flux. On the face at $x = 0$ the field is zero. On the face at $x = a$ it is $E_1$, along the normal, so $\Phi_E = E_1 a^2 = \qty{2.0}{N m^2/C}$. The charge inside is $\varepsilon_0\Phi_E = \qty{1.77e-11}{C}$. Move the cube to $x_0 < x < x_0 + a$: the flux is $E_1 \frac{x_0 + a}{a} a^2 - E_1 \frac{x_0}{a} a^2 = E_1 a^2$ again. Every cube of the same size holds the same charge, so the charge is spread evenly, with the density $\varepsilon_0 E_1 a^2/a^3 = \varepsilon_0 E_1/a = \qty{1.77e-8}{C/m^3}$.
:::

::: answer exr:gau-carnegie-day
At 3 hours: $\sigma = \qty{0.986}{nC/m^2}$ and \qty{5.03e5}{C}. At 19 hours: $\sigma = \qty{1.38}{nC/m^2}$ and \qty{7.05e5}{C}. The charge changes by about \qty{2.0e5}{C}, or 40 percent.
:::

::: solution exr:gau-carnegie-day
As in @est:gau-earth-charge, $\sigma = \varepsilon_0 E$ and $Q = 4\pi\varepsilon_0 R^2 E$, with $R = \const[3]{R_E_mean}$. For \qty{111.4}{V/m} these give \qty{0.986}{nC/m^2} and \qty{5.03e5}{C}. For \qty{156.1}{V/m} they give \qty{1.38}{nC/m^2} and \qty{7.05e5}{C}. The difference is \qty{2.0e5}{C}, and the ratio of the two fields is 1.40. Both charges are negative. A local cause, such as the sun or the weather over one ship, would follow local time. A curve that peaks at the same moment everywhere needs a cause that acts on the whole Earth at once: the charge of the whole Earth, which the thunderstorms of the world drive.
:::

::: answer exr:gau-div-rho-r
(a) $\rho = 4\varepsilon_0 E_R\,r/R^2$, which grows in proportion to $r$, as in @exr:gau-rho-r. (b) $\rho = \qty{3.54e-6}{C/m^3}$ at the surface, and $Q = \qty{1.11e-8}{C}$.
:::

::: solution exr:gau-div-rho-r
(a) $r^2 E_r = E_R r^4/R^2$, whose derivative is $4E_R r^3/R^2$. Divide by $r^2$: $\nabla\cdot\mathbf{E} = 4E_R r/R^2$, so $\rho = 4\varepsilon_0 E_R r/R^2$. This is the density $\rho_0 r/R$ of @exr:gau-rho-r with $\rho_0 = 4\varepsilon_0 E_R/R$; there Gauss's law gave the field $\propto r^2$ from the density, and here the divergence gives the density back from the field. (b) At $r = R$, $\rho = 4\varepsilon_0 E_R/R = 4 \times \const{epsilon_0} \times \qty{1.0e4}{N/C}/\qty{0.10}{m} = \qty{3.54e-6}{C/m^3}$. Gauss's law on the sphere of radius $R$ gives $Q = 4\pi\varepsilon_0 R^2 E_R = \qty{1.11e-8}{C}$. The integral of $\rho$ over the ball, $\int_0^R 4\varepsilon_0 E_R (r/R^2)\,4\pi r^2\,\mathrm{d}r$, gives the same value.
:::

::: answer exr:gau-sphere-breakdown
(a) Above \qty{1.0e6}{N/C}. (b) $\sigma_\text{max} = \qty{1.33e-5}{C/m^2}$ and $Q_+ = \qty{1.67e-6}{C}$.
:::

::: solution exr:gau-sphere-breakdown
(a) The field at the surface is largest at the front of the ball, where it is $3E_0$. Sparks start when $3E_0$ reaches \qty{3.0e6}{N/C}, at $E_0 = \qty{1.0e6}{N/C}$. (b) As in @ex:gau-sphere-in-field, $\sigma_\text{max} = 3\varepsilon_0 E_0 = 3 \times \const{epsilon_0} \times \qty{5.0e5}{N/C} = \qty{1.33e-5}{C/m^2}$, and $Q_+ = 3\pi\varepsilon_0 E_0 R^2 = \qty{1.67e-6}{C}$, about \qty{1.7}{µC}. The field at the front is $3E_0 = \qty{1.5e6}{N/C}$, half the breakdown field.
:::

::: answer exr:gau-pail-lab
(a) About \qty{4.5}{cm} for a small ball and about \qty{7}{cm} for the straw. (b) The charge of the straw is spread over \qty{4}{cm} above the tip. (c) For example, the leaf angle can be read only to about $2°$, and the last few percent of the charge move it less than that.
:::

::: solution exr:gau-pail-lab
(a) Read the depth at which each curve of @fig:gau-lab-pail (b) reaches 0.99: about \qty{4.5}{cm} for the dashed curve (a charge at the tip) and about \qty{7}{cm} for the straw. (b) Your runs should show the leaf at the same angle, within your reading error, from a depth of about \qty{7}{cm} to the bottom. The charge of the straw is spread over its last \qty{4}{cm}, so when the tip is at the depth $d$, part of the charge is only at $d - \qty{4}{cm}$. That part must also be well inside, so the tip must go about \qty{2}{cm} to \qty{3}{cm} deeper than for a small ball. (c) Near the plateau, the charge on the outside changes by a few percent, and the leaf moves by less than you can read. Another cause: if you rubbed a shorter part of the straw, its charge is closer to the tip, and the straw acts more as a small ball. Leakage during the run also lowers the angle at large depths and can hide the last rise.
:::

::: answer exr:gau-mine-gravity
(a) $g$ falls by \qty{6.0e-3}{m/s^2}, to \qty{9.804}{m/s^2}. (c) $g$ grows as you go down, by about \qty{3.2e-3}{m/s^2} in \qty{3.9}{km}.
:::

::: hint exr:gau-mine-gravity
(a) Inside a uniform Earth, $g = g_0 r/R$, so the change is $g_0 d/R$. (b) Differentiate the product $GM(r) \times r^{-2}$. The mass of a thin shell is $\mathrm{d}M = 4\pi r^2\rho\,\mathrm{d}r$, and the mean density is defined by $M(r) = \frac{4}{3}\pi r^3\bar\rho$. (c) Compare $\rho$ with $\frac{2}{3}\bar\rho = \qty{3670}{kg/m^3}$. You should find $\mathrm{d}g/\mathrm{d}r$ near \qty{-8e-7}{s^-2}; a negative slope means that $g$ grows downward. The dense core of @fig:gau-earth-g is the same effect on a large scale.
:::

::: answer exr:gau-disc-cone
(c) $(1 - 1/\sqrt{2})/2 = 0.146$ of the total flux. As $d \to 0$ the fraction goes to one half.
:::

::: hint exr:gau-disc-cone
(a) On a sphere of radius 1, the ring between the polar angles $\theta'$ and $\theta' + \mathrm{d}\theta'$ has the radius $\sin\theta'$ and the width $\mathrm{d}\theta'$. (b) Every line from the charge that crosses the disc lies inside the cone, so the flux through the disc is the flux through the cone, $q\Omega/(4\pi\varepsilon_0)$, with $\cos\theta = d/\sqrt{d^2 + a^2}$. (c) When the charge is close to the disc, the disc looks like an infinite plane from the charge, and the plane cuts space into two equal halves.
:::

::: answer exr:gau-div-point-cart
(a) $\nabla\cdot\mathbf{E} = 0$ for $r \neq 0$. (b) The field is not defined at the origin, so the theorem does not hold for a region that contains it. (c) Zero.
:::

::: hint exr:gau-div-point-cart
(a) $\partial r/\partial x = x/r$, so $\partial(x/r^3)/\partial x = 1/r^3 - 3x^2/r^5$. Add the three terms and use $x^2 + y^2 + z^2 = r^2$. (b) The divergence theorem needs a field whose derivatives are continuous in the whole region. Think of the point charge as the limit of the small ball of @fig:gau-div-point. (c) For a region that does not contain the origin the theorem holds, and the divergence is zero in it.
:::
