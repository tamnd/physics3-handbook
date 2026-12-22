---
title: Exercises
---

## Maps and derivatives

::: exercise exr:anf-predict-check {level=1 kind=computation}
Go back to the small square of @fig:anf-predict, of side $0.2$ centred on $1 + 0.5i$, and to your prediction. (a) Find the images of its four corners under $w = z^2$. (b) Find the lengths of the four chords between the images of neighbouring corners, and compare their mean with $0.2\,|f'(z_0)|$. (c) Find the angle at the image of the lower right corner between the chords from the two sides that meet there. Was your prediction right?
:::

::: exercise exr:anf-inverse-circle {level=1 kind=derivation}
(a) Show that the map $w = 1/z$ sends the circle $|z - 1| = 1$ to the line $\operatorname{Re} w = \tfrac{1}{2}$. Which point of the circle has no image? (b) Find the image of the point $z = 2$ and check that it lies on the line. (c) What is the image of the line $y = x$?
:::

::: exercise exr:anf-log-values {level=1 kind=computation}
Compute, as principal values: (a) $e^{0.1 + 0.2i}$; (b) $\ln(-2)$ and $\ln i$; (c) $i^i$, defined as $e^{i \ln i}$; (d) $\sqrt{-3 + 4i}$. (e) Compute $\ln(-1 + i) + \ln(-1 + i)$ and $\ln\bigl((-1 + i)^2\bigr)$, and explain the difference.
:::

::: exercise exr:anf-cr-test-more {level=1 kind=derivation}
Test each function with the Cauchy-Riemann equations, say where it has a derivative and where it is analytic, and give the derivative where it exists. (a) $f = x^2 + iy^2$. (b) $f = e^x(\cos y - i \sin y)$. (c) $f = 1/z$, for $z \ne 0$, with $u = x/(x^2 + y^2)$ and $v = -y/(x^2 + y^2)$.
:::

::: exercise exr:anf-exp-estimate {level=1 kind=estimation}
A small grid square of side $0.01$ sits at $z_0 = 2 + 0.5i$. Estimate, with $e \approx 2.7$ and without a calculator, the side, the turn and the area of its image under $w = e^z$. Then compute them.
:::

::: exercise exr:anf-read-map {level=2 kind=data}
@fig:anf-exr-grid shows a small square and its image under an analytic map that the figure does not name. (a) Read from the grids the centre of the image, the length of the image of the side $h_1$ and its direction, and from them estimate $f(z_0)$ and $f'(z_0)$. (b) Which of the maps $w = iz/2$, $w = 1/z$ and $w = z^2/4$ fits both readings? (c) The sides of the image are curved. Why does this rule out a map of the form $w = Az + B$?
:::

::: figure fig:anf-exr-grid {fig=f4-01-exr-grid width=0.8}
The map of @exr:anf-read-map. (a) A square of side $0.2$ centred on $z_0 = 1 + i$, on a grid of $0.1$, with its bottom side $h_1$ (arrow). (b) Its image under the map, on a grid of $0.05$, with the image of $h_1$ (arrow).
:::

## Harmonic pairs and potentials

::: exercise exr:anf-harmonic-partner {level=2 kind=derivation}
(a) Show that $u = 2x - 2xy$ is harmonic, and find its partner $v$ with $v(0) = 0$. (b) Write $f = u + iv$ as a function of $z$. (c) Take $u$ as a potential in the plane. Find the point where the field is zero. (d) Show that $u = x^2 + y^2$ has no partner.
:::

::: exercise exr:anf-two-wires {level=2 kind=computation}
Two long parallel wires carry the same charge $\lambda = \qty{2.0}{nC/m}$, at $z = -a$ and $z = +a$ with $a = \qty{5.0}{cm}$ (@fig:anf-exr-field). (a) Write their complex potential. (b) Show that the field is zero at the origin. (c) Find the field at the point $ia$ from @eq:anf-field, and check it by adding the fields of the two wires. (d) The figure eight through the origin is an equipotential, and the real and the imaginary axes are field lines. At the origin the equipotential meets the field lines at $45^\circ$. Why does this not contradict @eq:anf-orthogonal?
:::

::: figure fig:anf-exr-field {fig=f4-01-exr-field width=0.8}
Two line charges with the same charge, for @exr:anf-two-wires, in units of $a$. Field lines leave each charge (arrows), and the dashed curves are equipotentials: small ovals, the figure eight through the origin, and a large oval round both. The field is zero at the origin (dot); the hollow dot is the point $ia$.
:::

::: exercise exr:anf-flux-jump {level=3 kind=derivation}
For the pair of line charges of @eq:anf-pair, with $+\lambda$ at $-a$ and $-\lambda$ at $+a$: (a) Use $\psi$ to find the flux of $\mathbf{E}$ per unit length in the $+x$ direction across the segment of the imaginary axis from $0$ to $ib$. (b) Find the same flux by integrating $E_x$ along the segment. (c) What fraction of the flux $\lambda/\varepsilon_0$ that leaves the positive line crosses the segment from $0$ to $ia$, and from $-i\infty$ to $i\infty$? Give the first for $\lambda = \qty{2.0}{nC/m}$.
:::

::: exercise exr:anf-polar-cr {level=3 kind=derivation}
(a) Write $z = re^{i\theta}$ and show that the Cauchy-Riemann equations take the polar form
$$ \frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial \theta} , \qquad \frac{\partial v}{\partial r} = -\frac{1}{r}\frac{\partial u}{\partial \theta} , $$
with $f'(z) = e^{-i\theta}(u_r + iv_r)$. (b) Use them to show that $\ln z = \ln r + i\theta$ is analytic off its cut, with $(\ln z)' = 1/z$. (c) Do the same for $\sqrt{z} = \sqrt{r}\,e^{i\theta/2}$, and find its derivative.
:::

## Flows, maps and edges

::: exercise exr:anf-half-body {level=2 kind=computation}
A uniform flow at $U = \qty{0.20}{m/s}$ along $x$ meets a source that puts out $m = \qty{0.020}{m^2/s}$ at the origin. (a) Write the complex potential and find the stagnation point. (b) The streamline through the stagnation point divides the liquid of the source from the liquid of the stream; it is the wall of a long body round the source. Find its value of $\psi$, with the principal value of $\ln z$. (c) Find the half-width of the body at $x = 0$ and its width far downstream.
:::

::: exercise exr:anf-lift {level=3 kind=derivation}
For the flow of @eq:anf-circulation: (a) Show that the speed on the wall is $q = |2U\sin\theta + \Gamma/(2\pi a)|$. (b) Write the pressure on the wall with Bernoulli's law. (c) The force per unit length on the cylinder is $\mathbf{F} = -\int_0^{2\pi} p\,(\cos\theta, \sin\theta)\,a\,\mathrm{d}\theta$. Show that $F_x = 0$ and $F_y = \rho U\Gamma$. (d) Find the lift per metre on a cylinder of radius \qty{5.0}{cm} in air of density \qty{1.20}{kg/m^3} at $U = \qty{10}{m/s}$, with $\Gamma = 2\pi Ua$ as in @fig:anf-circulation.
:::

::: exercise exr:anf-outside-corner {level=2 kind=computation}
Water flows round the outside of a right-angled step, so that it fills the region $0 < \theta < 270^\circ$. (a) Show that the walls $\theta = 0$ and $\theta = 270^\circ$ are streamlines of $\Phi = Az^{2/3}$ with a real $A$. (b) The speed at \qty{1.0}{cm} from the corner is \qty{0.50}{m/s}. Find the speed at \qty{1.0}{mm} and at \qty{0.10}{mm}. (c) Find the pressure at \qty{0.10}{mm} from the corner, below the pressure at \qty{1.0}{cm}, for an ideal flow of density \qty{1000}{kg/m^3}. Why does a real flow leave the wall at such a corner?
:::

::: exercise exr:anf-joukowski-ellipse {level=1 kind=computation}
Take $a = \qty{1.0}{cm}$ in @eq:anf-joukowski. (a) Find the image of the circle $|z| = \qty{1.25}{cm}$. (b) The flow $U(z + R^2/z)$ past the cylinder of radius $R = \qty{1.25}{cm}$, carried by the map, is the flow past the elliptic cylinder of (a), at the same speed $U$ far away. Use the chain rule of @sec:anf-conformal to find the speed at the top of the ellipse, in units of $U$.
:::

::: exercise exr:anf-coax-field {level=2 kind=derivation}
A coaxial cable has a fixed outer radius $b$ and a fixed voltage $V$ between its conductors. (a) Show that the field at the surface of the inner conductor is $V/\bigl(a\ln(b/a)\bigr)$. (b) Find the radius $a$ that makes this field least. (c) For $b = \qty{1.47}{mm}$ and $V = \qty{1.0}{kV}$, find the least field and compare it with the field for $a = \qty{0.45}{mm}$.
:::

::: exercise exr:anf-graphite-current {level=2 kind=data}
In @lab:anf-graphite-potential a meter in series with the battery reads the current $I = \qty{0.42}{mA}$. (a) Use the image of the sheet under $w = \ln z$ to show that the resistance of the sheet between the electrodes is $R_\mathrm{s}\ln(b/a)/2\pi$, where $R_\mathrm{s}$ is the resistance of a square of the sheet. (b) Find $R_\mathrm{s}$ from the readings $V_a$ and $V_b$ of the lab. (c) Predict the current with a disc of radius \qty{1.0}{cm} and the same voltage between the electrodes.
:::

::: exercise exr:anf-strip-charge {level=3 kind=derivation}
For the charged strip of @eq:anf-strip: (a) Show that close above the strip, at $z = x + i0$ with $|x| < c$, $\sqrt{z^2 - c^2} = i\sqrt{c^2 - x^2}$, and find the field there. (b) Find the charge per unit area on the strip, on both faces together. (c) Show that it adds up to $\lambda$. (d) For $\lambda = \qty{1.0}{nC/m}$ and $c = \qty{1.0}{cm}$, find it at the middle and at \qty{0.10}{mm} from an edge.
:::
