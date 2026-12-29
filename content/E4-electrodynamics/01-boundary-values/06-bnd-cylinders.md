---
title: A cylinder in a uniform field
---

The tin in the tray is a cylinder that stands through a thin layer of water. The bottom of the tray and the free surface of the water carry no current, so the current runs parallel to the bottom, and the potential depends only on the place in the plane of the tray. A steady current obeys $\nabla\cdot\mathbf{J} = 0$, and in water of one conductivity $\mathbf{J} = \sigma\mathbf{E}$ with $\mathbf{E} = -\nabla V$. So the potential in the water obeys Laplace's equation, as in a region of space with no charge. From here to the lab, $\sigma$ is the conductivity of the water, not a surface charge. The problem is the cylinder of @sec:bnd-lines placed in a uniform field, and it holds the answer to the question of the opening.

## Separation in polar coordinates

Take the axis of the tin as the $z$ axis and let the field far away be $E_0$ along $x$, so that $V \to -E_0x = -E_0s\cos\phi$. In polar coordinates $(s, \phi)$ the Laplacian is that of a drum (@eq:bsl-polar-laplacian), and a product $R(s)\Phi(\phi)$ separates. The angle gives $\cos n\phi$ and $\sin n\phi$, and the radius gives $s^n$ and $s^{-n}$, with $1$ and $\ln s$ for $n = 0$. Far away the potential must become $-E_0s\cos\phi$, which has $n = 1$ only. The boundary is the circle $s = a$, and a condition on it that holds for each $\phi$ cannot mix terms with different $n$. So the answer has the form
$$ V = -E_0\left(s - K\,\frac{a^2}{s}\right)\cos\phi , $$
with one number $K$ for the boundary to fix. By symmetry the tin is at $V = 0$, the potential that the water would have at its centre without it.

A bare tin conducts far better than the water and is an equipotential, so $V = 0$ on $s = a$ and $K = 1$:
$$ V = -E_0\left(s - \frac{a^2}{s}\right)\cos\phi , \qquad E_s(a) = 2E_0\cos\phi . $$ {#eq:bnd-cyl-conductor}
In electrostatics the same potential round a metal cylinder carries the charge $2\varepsilon_0E_0\cos\phi$ on each square metre of its surface. In the tray the current density at the surface has the size $2\sigma E_0|\cos\phi|$; it enters the tin on the side that faces the higher potential and leaves on the other. The field at the front and at the back is $2E_0$. On the sides, at $\phi = \pm 90°$, it is zero.

A body that carries no current, the taped tin or the plastic bottle, needs $\partial V/\partial s = 0$ on $s = a$, so $K = -1$:
$$ V = -E_0\left(s + \frac{a^2}{s}\right)\cos\phi , \qquad E_\phi(a) = -2E_0\sin\phi . $$ {#eq:bnd-cyl-insulator}
The current flows round it, and the field along the surface has the size $2E_0|\sin\phi|$: $2E_0$ at the sides and zero at the front. By @thm:bnd-first, or by @thm:bnd-second for the insulating body, these are the only answers.

The radius enters only as $s/a$. That answers the Predict: a tin of \qty{10}{mm} and a tin of \qty{73}{mm} both have $2E_0$ right at their fronts. The two differ in how far the extra field reaches. Along the axis in front of the bare tin the field is $E_0(1 + a^2/s^2)$, and the excess falls to a tenth of its value at $s = \sqrt{10}\,a$. In front of the large tin that is \qty{79}{mm} from its surface, and in front of the small one \qty{11}{mm}. The plane $x = 0$ is at $V = 0$, so half of the answer also holds above a grounded plane. A long ridge of half-round section on the plane, in a field normal to it, has $2E_0$ at its top, where the hemispherical bump of @sec:bnd-spheres had $3E_0$.

::: example ex:bnd-tins (Two tins in 3 V/m)
A tray carries the field $E_0 = \qty{3.0}{V/m}$. A bare tin of \qty{73}{mm} stands in it, and far away a bare tin of \qty{10}{mm}. Find the field right at the front of each tin, and at \qty{1}{cm} in front of each surface.

*Estimate.* At the surface both have $2E_0 = \qty{6}{V/m}$. At \qty{1}{cm} from a tin of radius \qty{36.5}{mm} we are still close compared with its radius, so most of the excess is left. For the small tin \qty{1}{cm} is two radii, and little is left.

*Solution.* Along the axis the field is $E_0(1 + a^2/s^2)$ with $s = a + d$. At $d = 0$ it is \qty{6.0}{V/m} for both tins. At $d = \qty{1}{cm}$,
$$ E = \qty{3.0}{V/m}\left(1 + \frac{36.5^2}{46.5^2}\right) = \qty{4.85}{V/m} , \qquad E = \qty{3.0}{V/m}\left(1 + \frac{5^2}{15^2}\right) = \qty{3.33}{V/m} . $$

*Check.* Far from both tins the field falls back to \qty{3.0}{V/m}, and the extra part falls as $1/s^2$, the field of a line dipole. At \qty{5}{mm} from the small tin the field is already down to \qty{3.75}{V/m}, and a probe of two points \qty{5}{mm} apart, centred there, reads \qty{3.80}{V/m}. That is why the lab uses the large tin.
:::

## The flow past a cylinder

F4 found the ideal flow of a liquid past a cylinder from the complex potential $\Phi = U(z + a^2/z)$ (@eq:anf-cylinder). Its real part is the velocity potential $U(s + a^2/s)\cos\phi$, and the liquid cannot enter the wall. That is the insulator of @eq:bnd-cyl-insulator, with the velocity in place of the current and $-V/E_0$ in place of the velocity potential. The speed at the wall, $2U|\sin\theta|$ (@eq:anf-cylinder-speed, where F4 writes $\theta$ for our $\phi$), is the factor 2 at the sides of the bottle.

The imaginary part of $\Phi$, the stream function $U(s - a^2/s)\sin\phi$, is zero on the wall. It has the form of the conductor's potential, turned by a right angle. In two dimensions each harmonic function has a partner, the other part of the same complex function, and the level curves of the two cross at right angles. The equipotentials of one problem are the lines of current of the other. Turn the bare tin of @fig:bnd-opening (a) by $90°$ and swap its grey and ink lines, and you get the taped tin of (b). This duality holds for a body of any shape in the plane: the lines of current round an insulator in a field along $x$ are the equipotentials round the same body as a conductor in a field along $y$ (@fig:bnd-flow).

::: figure fig:bnd-flow {fig=e4-01-flow width=1}
One family of curves, two problems. (a) The ideal flow past a cylinder from @eq:anf-cylinder: the streamlines (ink) pass round the wall, which is one of them, and crowd at the top and the bottom, where the speed is $2U$. (b) The same curves turned by $90°$ round the bare tin of @eq:bnd-cyl-conductor, now as the equipotentials (grey), with the lines of current (ink) that end on the tin at its front and its back, where the field is $2E_0$.
:::

## When is a tin a conductor?

Between the two ideal bodies lies a body of any conductivity $\sigma_1$ in water of the conductivity $\sigma_2$. Inside the body the potential is $-E_0Bs\cos\phi$, a uniform field, since the term $1/s$ cannot appear at the centre. On the surface the potential is continuous, and so is the current that crosses it, which gives $1 - K = B$ and $\sigma_1B = \sigma_2(1 + K)$. So
$$ K = \frac{\sigma_1 - \sigma_2}{\sigma_1 + \sigma_2} , \qquad E_\text{front} = (1 + K)E_0 , \qquad E_\text{side} = (1 - K)E_0 . $$ {#eq:bnd-contrast}
A body with $K = 0$, the same conductivity as the water, does not change the field, and $K$ runs from $-1$, an insulator, to $1$, a conductor. Chapter 3 meets the same formula for a dielectric cylinder, with the permittivities in place of the conductivities.

A tin is metal, and its conductivity is about $10^8$ times that of tap water. Yet the current must cross from the water into the metal, and at the surface it changes from ions to electrons. With a small steady voltage no reaction runs at the surface, no charge crosses, and the bare tin carries no direct current at all. The ions pile up in a layer a few nanometres thick, the double layer, which acts as a capacitor of about $C = \qty{0.1}{F/m^2}$. With an alternating current $e^{i\omega t}$ the layer passes the current $i\omega C$ times the voltage across it. Put that into the boundary condition: the potential of the water at the surface exceeds the potential of the tin by $J_s/(i\omega C)$, where $J_s$ is the current on each square metre into the tin. Put the outside potential with its $K$ into this condition, and
$$ K = \frac{a - \ell}{a + \ell} , \qquad \ell = \frac{\sigma}{i\omega C} . $$ {#eq:bnd-surface-layer}
The length $\ell$ is the thickness of water that has the same impedance as the layer. A tin is a conductor when $|\ell| \ll a$ and an insulator when $|\ell| \gg a$.

In tap water with $\sigma = \qty{0.05}{S/m}$ at \qty{1}{kHz}, the double layer gives $|\ell| = \qty{0.08}{mm}$. For the large tin the front field is $|1 + K|E_0 = 2.000E_0$, and for the small one $1.9997E_0$. The factor falls 5 % below 2 at \qty{6.6}{Hz} for the large tin and at \qty{48}{Hz} for the small one, and at a steady voltage both tins are insulators (@fig:bnd-contrast (b)). A coat of lacquer \qty{10}{\micro m} thick, with $\varepsilon_\mathrm{r} = 3$, is a capacitor of $\varepsilon_0\varepsilon_\mathrm{r}/t = \qty{2.7e-6}{F/m^2}$, and at \qty{1}{kHz} it gives $|\ell| = \qty{3}{m}$. Such a tin is an insulator, with $2.000E_0$ at its sides and $0.024E_0$ at its front, and tape is thicker still. So the lab uses an alternating current near \qty{1}{kHz}, a bare tin for the conductor, and the same tin wrapped in tape for the insulator.

::: figure fig:bnd-contrast {fig=e4-01-contrast width=1}
The field in front of a round body in the tray, in units of $E_0$. (a) Along the axis in front of a bare tin, against the distance from its surface: $1 + a^2/s^2$ for the tin of \qty{73}{mm} (ink) and of \qty{10}{mm} (accent). Both start at 2. The dots are @ex:bnd-tins. (b) The factor $|1 + K|$ at the front against the frequency, from @eq:bnd-surface-layer with a double layer of \qty{0.1}{F/m^2} in water of \qty{0.05}{S/m}: the large tin (ink) and the small tin (accent) are conductors at \qty{1}{kHz} (dotted line) and insulators at low frequency; a tin coated with \qty{10}{\micro m} of lacquer (dashed) is an insulator at every frequency shown.
:::

## Shape sets the factor

A circle gives 2 whatever its size, because it has only one length. A shape with two lengths gives a factor that depends on their ratio and on nothing else. A conducting elliptic cylinder with the half axis $a_x$ along the field and $a_y$ across it has the field
$$ E_\text{tip} = \left(1 + \frac{a_x}{a_y}\right)E_0 $$ {#eq:bnd-ellipse}
at its two tips (@exr:bnd-ellipse, @fig:bnd-shape). A circle gives 2, a flat strip across the field gives 1, and a long thin strip along the field gives a large factor. A body that carries no current has $(1 + a_y/a_x)E_0$ at its sides, by the duality above. In three dimensions a prolate spheroid of metal, with the half axis $c$ along the field and $b$ across it, has the factor $1/n_z$ at its tips, where $n_z$ depends on the ratio $c/b$ and on nothing else. It is $1/3$ for a ball, which gives the 3 of @sec:bnd-spheres, and the factor is 18 for $c/b = 5$ and 49 for $c/b = 10$. This is the reason a thin rod or a wire end draws a spark, and Chapter 3 meets the same $n_z$ as the depolarizing factor of a dielectric body.

::: figure fig:bnd-shape {fig=e4-01-shape width=1 interactive=bnd-shape}
The field at the tip of a conducting body in a uniform field, in units of $E_0$. (a) An elliptic cylinder with $a_x/a_y = 3$ along the field: the equipotentials (grey) crowd at the tips, where the field is $4E_0$ (@eq:bnd-ellipse). (b) The factor against the ratio of the axes: the elliptic cylinder, $1 + a_x/a_y$ (ink), and the prolate spheroid along its axis, $1/n_z$ (accent). At the ratio 1 they give the 2 of the tin and the 3 of the ball. In the moving figure, the slider sets the ratio of the axes, and the equipotentials and the factor at the tip follow.
:::

::: check chk:bnd-cylinders
1. A bare tin of radius \qty{4}{cm} stands in a field of \qty{2}{V/m}. What is the field at its front, at its side, and on the axis \qty{4}{cm} in front of its surface?
2. Why can the potential round the tin have no term in $\cos 3\phi$?
3. A plastic bottle replaces the tin. Where on its surface is the field largest, and what is it?
4. Why does a bare tin act as an insulator when the voltage across the tray is steady and small?
:::
