---
title: Solutions
---

## Check yourself

::: answer chk:crv-ready
1. $x = r\sin\theta\cos\varphi = 0$, $y = r\sin\theta\sin\varphi = \qty{1.732}{m}$ and $z = r\cos\theta = \qty{1.0}{m}$.
2. $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$. The shell has the volume $\tfrac43\pi\bigl((\qty{1.1}{m})^3 - (\qty{1.0}{m})^3\bigr) = \qty{1.386}{m^3}$.
3. $\nabla f = 2x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} + 2z\,\hat{\mathbf{z}} = 2\mathbf{r}$.
4. $\nabla \cdot \mathbf{v} = 1 + 1 = 2$.
5. $-\omega\sin(\omega t)$ and $\omega\cos(\omega t)$.
:::

::: answer chk:crv-local-vectors
1. $\hat{\mathbf{r}} = -\hat{\mathbf{x}}$ and $\hat{\boldsymbol{\varphi}} = -\hat{\mathbf{y}}$.
2. $F_r = \mathbf{F} \cdot \hat{\mathbf{r}} = 3\cos 30^\circ = 2.598$ and $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}} = -3\sin 30^\circ = -1.500$, so $\mathbf{F} = 2.598\,\hat{\mathbf{r}} - 1.500\,\hat{\boldsymbol{\varphi}}$.
3. None. With $\dot\varphi = 0$ and $\ddot r = 0$ every term is zero: the body moves on a straight line at a steady speed.
4. $\mathbf{a} = -r\dot\varphi^2\,\hat{\mathbf{r}} = -(\qty{0.30}{m})(\qty{2.0}{rad/s})^2\,\hat{\mathbf{r}}$, so \qty{1.20}{m/s^2} toward the centre.
:::

::: answer chk:crv-scale-factors
1. $\partial\mathbf{r}/\partial s = (\cos\varphi, \sin\varphi, 0)$, $\partial\mathbf{r}/\partial\varphi = (-s\sin\varphi, s\cos\varphi, 0)$ and $\partial\mathbf{r}/\partial z = (0, 0, 1)$, with the lengths $h_s = 1$, $h_\varphi = s$ and $h_z = 1$.
2. $\hat{\boldsymbol{\theta}} \cdot \hat{\boldsymbol{\varphi}} = -\cos\theta\cos\varphi\sin\varphi + \cos\theta\sin\varphi\cos\varphi + 0 = 0$, and $|\hat{\boldsymbol{\theta}}|^2 = \cos^2\theta(\cos^2\varphi + \sin^2\varphi) + \sin^2\theta = 1$.
3. With $\theta = 90^\circ$ and $\varphi = 0$: $\hat{\mathbf{r}} = \hat{\mathbf{x}}$ (up), $\hat{\boldsymbol{\theta}} = -\hat{\mathbf{z}}$ (south) and $\hat{\boldsymbol{\varphi}} = \hat{\mathbf{y}}$ (east).
4. $r\sin\theta\,\mathrm{d}\varphi = (\qty{2.0}{m})(0.50)(\qty{0.010}{rad}) = \qty{0.010}{m}$.
:::

::: answer chk:crv-gradient
1. $\nabla s^2 = 2s\,\hat{\mathbf{s}} = 2s(\cos\varphi, \sin\varphi, 0) = (2x, 2y, 0)$, the gradient of $x^2 + y^2$.
2. $\nabla\varphi = \hat{\boldsymbol{\varphi}}/s$, of length \qty{0.50}{m^{-1}} at \qty{2.0}{m}.
3. $\mathrm{d}T/\mathrm{d}r = -A/r^2 < 0$, so $\nabla T$ points in, toward the heater. Heat flows along $-\nabla T$, out.
4. On the equator of the sphere, $\theta = 90^\circ$, where $\cos\theta = 0$. The field there is $B_\theta\hat{\boldsymbol{\theta}}$, along the sphere and along $-\hat{\mathbf{z}}$, against the moment.
:::

::: answer chk:crv-divergence-curl
1. $(1/r^2)\,\mathrm{d}(r^3)/\mathrm{d}r = 3$, and $\nabla \cdot (x, y, z) = 1 + 1 + 1 = 3$.
2. $(1/s)\,\mathrm{d}(s \cdot 1/s)/\mathrm{d}s = 0$.
3. $(1/s)\,\mathrm{d}(\omega s^2)/\mathrm{d}s = 2\omega$ along $\hat{\mathbf{z}}$, twice the rate of turning, as in @ex:dvc-rigid.
4. The faces of the curved box are not the same size: the outer face across $r$ is larger than the inner one, and the faces across $\theta$ change with $\sin\theta$. The flux is the field times the area, so the divergence holds the change of the product, $r^2F_r$ and $\sin\theta\,F_\theta$.
:::

::: answer chk:crv-laplacian
1. $(1/r^2)\,\mathrm{d}(r^2 \cdot 2r)/\mathrm{d}r = 6$, and $\nabla^2(x^2 + y^2 + z^2) = 2 + 2 + 2 = 6$.
2. No: $\nabla^2 s^2 = (1/s)\,\mathrm{d}(2s^2)/\mathrm{d}s = 4$. The function $\ln s$ is harmonic at every point off the axis, but not on it, where it has no value.
3. $T = A + B\ln s$.
4. The Laplacian is zero at each point other than the origin. But the origin, where $1/r$ has no derivative, is inside every one of these spheres, and the flux counts the source there.
:::

::: answer chk:crv-earth-field
1. On the magnetic equator, $\lambda_\mathrm{m} = 0$, the field is level and points north. It is vertical at the two poles of the dipole: down at $80.87^\circ$ N, $72.83^\circ$ W, and up at the opposite point, $80.87^\circ$ S, $107.17^\circ$ E.
2. $\tan I = 2\tan 30^\circ = 1.1547$, so $I = 49.11^\circ$.
3. $\tan I = 2\tan 1.65^\circ = 0.0576$, so $I = 3.30^\circ$. The terms of degree 2 to 12 add about $6.6^\circ$: the dip equator runs south of the city, farther from it than the equator of the dipole (@fig:crv-dip-map).
4. The term of degree 4 falls as $(a/r)^6$ and the dipole as $(a/r)^3$, so their ratio falls as $(a/r)^3$: by the factor 8 at $r = 2a$.
:::

## Exercises

::: answer exr:crv-predict-check
(a) \qty{1.771e-7}{C/m^3}. (b) and (c) \qty{1.113}{nC}.
:::

::: solution exr:crv-predict-check
(a) By @eq:crv-div-radial, $\nabla \cdot \mathbf{E} = 2E_0/r$, so $\rho = 2\varepsilon_0E_0/r = 2(\const{epsilon_0})(\qty{1.0e3}{V/m})/(\qty{0.10}{m}) = \qty{1.771e-7}{C/m^3}$.

(b) $Q = \int_0^R (2\varepsilon_0E_0/r)\,4\pi r^2\,\mathrm{d}r = 4\pi\varepsilon_0E_0R^2 = \qty{1.113e-9}{C}$. The density grows without bound at the centre, but the shells there are small, and the integral is finite.

(c) The flux out of the ball is $E_0 \times 4\pi R^2 = \qty{125.7}{V m}$, and $\varepsilon_0$ times it is \qty{1.113e-9}{C}, the same. So the field has a source, although its arrows do not grow, and the source is stronger near the centre, as $1/r$.
:::

::: answer exr:crv-turntable-walk
(a) \qty{-2.0}{m/s^2} along the line and \qty{2.4}{m/s^2} across it. (b) \qty{120}{N} in and \qty{144}{N} forward. (c) \qty{187}{N}.
:::

::: solution exr:crv-turntable-walk
(a) Here $\ddot r = 0$, $\dot\varphi = \omega$ and $\ddot\varphi = 0$, so by @eq:crv-polar-acceleration $a_r = -r\omega^2 = \qty{-2.0}{m/s^2}$ and $a_\varphi = 2\dot r\omega = \qty{2.4}{m/s^2}$.

(b) The floor must give $ma_r = \qty{-120}{N}$, \qty{120}{N} toward the centre, and $ma_\varphi = \qty{144}{N}$ across the line, in the direction of the turning.

(c) $m\sqrt{a_r^2 + a_\varphi^2} = (\qty{60}{kg})(\qty{3.124}{m/s^2}) = \qty{187}{N}$. She feels pushed out and backward, against the turning. Her shoes must grip the floor, or the floor cannot give this force.
:::

::: answer exr:crv-phi-hat
(a), (b) See the solution. (c) The tip of $\hat{\mathbf{r}}$ moves on a smaller circle.
:::

::: solution exr:crv-phi-hat
(a) $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi)$, so $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = (-\cos\varphi, -\sin\varphi)\,\dot\varphi = -\dot\varphi\,\hat{\mathbf{r}}$.

(b) From @eq:crv-spherical-unit, $\partial\hat{\mathbf{r}}/\partial\theta = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) = \hat{\boldsymbol{\theta}}$ and $\partial\hat{\mathbf{r}}/\partial\varphi = (-\sin\theta\sin\varphi, \sin\theta\cos\varphi, 0) = \sin\theta\,\hat{\boldsymbol{\varphi}}$.

(c) When $\varphi$ changes, the tip of $\hat{\mathbf{r}}$ moves on a circle of radius $\sin\theta$ about the $z$ axis. Near a pole that circle is small, so a turn of $\varphi$ moves $\hat{\mathbf{r}}$ only a little.
:::

::: answer exr:crv-spiral
(a) \qty{0.628}{m}. (b) $v_r = \qty{0.025}{m/s}$, $v_\varphi = \qty{0.314}{m/s}$, \qty{0.315}{m/s}. (c) $a_r = \qty{-0.157}{m/s^2}$, $a_\varphi = \qty{0.025}{m/s^2}$. (d) $a_\varphi$.
:::

::: solution exr:crv-spiral
(a) $r = b\varphi = (\qty{0.050}{m})(4\pi) = \qty{0.628}{m}$.

(b) $\dot r = b\dot\varphi = \qty{0.025}{m/s}$ and $r\dot\varphi = \qty{0.314}{m/s}$, by @eq:crv-polar-velocity. The speed is $\sqrt{0.025^2 + 0.314^2} = \qty{0.315}{m/s}$.

(c) $\ddot r = b\ddot\varphi = 0$, so $a_r = -r\dot\varphi^2 = \qty{-0.157}{m/s^2}$ and $a_\varphi = 2\dot r\dot\varphi = \qty{0.025}{m/s^2}$.

(d) On a circle $\dot r = 0$, so the Coriolis term $2\dot r\dot\varphi$, all of $a_\varphi$ here, would be missing.
:::

::: answer exr:crv-earth-cell
(a) \qty{6088}{km^2}. (b) \qty{6088}{km^2}, the same to 0.001 percent. (c) \qty{12364}{km^2}; the ratio is 0.492.
:::

::: solution exr:crv-earth-cell
(a) At the centre, $60.5^\circ$ N, $\theta = 29.5^\circ$ and $\sin\theta = 0.4924$. With $\mathrm{d}\theta = \mathrm{d}\varphi = \qty{0.017453}{rad}$, the area is $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = (\qty{4.0590e7}{km^2})(0.4924)(0.017453)^2 = \qty{6088.5}{km^2}$.

(b) $R^2\,\mathrm{d}\varphi\int_{29^\circ}^{30^\circ}\sin\theta\,\mathrm{d}\theta = R^2\,\mathrm{d}\varphi\,(\cos 29^\circ - \cos 30^\circ) = \qty{6088.4}{km^2}$. The element at the centre is good to 0.001 percent, because $\sin\theta$ is close to a straight line over one degree.

(c) Between $0^\circ$ and $1^\circ$ N the same integral gives $R^2\,\mathrm{d}\varphi\,\sin 1^\circ = \qty{12364}{km^2}$. The ratio is $6088/12364 = 0.492$, close to $\cos 60.5^\circ$. A cell at $60^\circ$ N has about half the area of a cell at the equator. For an average over the globe you must weight each cell by its area.
:::

::: answer exr:crv-cyl-gradient
(a) $s^2\sin 2\varphi$. (b) $2s\sin 2\varphi\,\hat{\mathbf{s}} + 2s\cos 2\varphi\,\hat{\boldsymbol{\varphi}}$. (c) $(2y, 2x, 0)$.
:::

::: solution exr:crv-cyl-gradient
(a) $2xy = 2s^2\cos\varphi\sin\varphi = s^2\sin 2\varphi$.

(b) By @eq:crv-gradient-cyl, $\partial f/\partial s = 2s\sin 2\varphi$ and $(1/s)\,\partial f/\partial\varphi = (1/s)(2s^2\cos 2\varphi) = 2s\cos 2\varphi$.

(c) The $x$ part is $2s\sin 2\varphi\cos\varphi - 2s\cos 2\varphi\sin\varphi = 2s\sin(2\varphi - \varphi) = 2y$, and the $y$ part is $2s\sin 2\varphi\sin\varphi + 2s\cos 2\varphi\cos\varphi = 2s\cos(2\varphi - \varphi) = 2x$. @eq:grd-gradient gives $\nabla(2xy) = (2y, 2x, 0)$, the same.
:::

::: answer exr:crv-dipole-harmonic
(a) The two terms are $\pm 2m\cos\theta/(4\pi r^4)$ and cancel. (b) The two terms are $\mp 2C\cos\theta/r^4$ and cancel.
:::

::: solution exr:crv-dipole-harmonic
(a) Write $c = m/(4\pi)$. The radial term of @eq:crv-laplacian-sph is $(1/r^2)\,\partial\bigl(r^2 \cdot (-2c\cos\theta/r^3)\bigr)/\partial r = (1/r^2)\,\partial(-2c\cos\theta/r)/\partial r = 2c\cos\theta/r^4$. The $\theta$ term is $\bigl(1/(r^2\sin\theta)\bigr)\,\partial\bigl(\sin\theta \cdot (-c\sin\theta/r^2)\bigr)/\partial\theta = -2c\sin\theta\cos\theta/(r^4\sin\theta) = -2c\cos\theta/r^4$. There is no $\varphi$ term, and the sum is zero.

(b) Write $C = \mu_0m/(4\pi)$, so $B_r = 2C\cos\theta/r^3$ and $B_\theta = C\sin\theta/r^3$. The first term of @eq:crv-div-sph is $(1/r^2)\,\partial(2C\cos\theta/r)/\partial r = -2C\cos\theta/r^4$, and the second is $\bigl(1/(r\sin\theta)\bigr)\,\partial(C\sin^2\theta/r^3)/\partial\theta = 2C\cos\theta/r^4$. The sum is zero. The Cartesian route of @ex:dvc-dipole differentiates three parts with $r^5$ below the line. Here each term takes one line.
:::

::: answer exr:crv-drain
(a) Both are zero. (b) $2\pi kD$, inward. (c) $\Gamma$. (d) On the axis.
:::

::: solution exr:crv-drain
(a) By @eq:crv-div-cyl, $(1/s)\,\partial\bigl(s(-k/s)\bigr)/\partial s = (1/s)\,\partial(-k)/\partial s = 0$, and $v_\varphi$ does not depend on $\varphi$, so the divergence is zero. By @eq:crv-curl-cyl the $z$ part of the curl is $(1/s)\bigl(\partial(s\Gamma/(2\pi s))/\partial s - \partial v_s/\partial\varphi\bigr) = (1/s)(0 - 0) = 0$; nothing depends on $z$ and $v_z = 0$, so the other two parts are zero.

(b) The water crosses the side of a cylinder of radius $s$ and height $D$ inward at the speed $k/s$, so the volume per second is $(k/s)(2\pi sD) = 2\pi kD$, the same for every $s$.

(c) Round the circle, $v_\varphi = \Gamma/(2\pi s)$ along a path of length $2\pi s$, so the circulation is $\Gamma$, the same for every $s$.

(d) The divergence and the curl are zero at each point with $s > 0$, yet each circle round the axis has the same inflow and the same circulation. So the sink and the source of the turning both sit on the axis, in the drain.
:::

::: answer exr:crv-earth-rotation
(a) \qty{464.6}{m/s}. (b) $2\Omega\cos\theta\,\hat{\mathbf{r}} - 2\Omega\sin\theta\,\hat{\boldsymbol{\theta}}$. (c) $2\Omega\,\hat{\mathbf{z}}$, \qty{1.458e-4}{s^{-1}}. (d) Zero.
:::

::: solution exr:crv-earth-rotation
(a) $\Omega R = (\qty{7.292e-5}{rad/s})(\const{R_E_mean}) = \qty{464.6}{m/s}$.

(b) Only $F_\varphi = \Omega r\sin\theta$ is not zero. By @eq:crv-curl-sph the $\hat{\mathbf{r}}$ part is $\bigl(1/(r\sin\theta)\bigr)\,\partial(\Omega r\sin^2\theta)/\partial\theta = 2\Omega\cos\theta$, the $\hat{\boldsymbol{\theta}}$ part is $-(1/r)\,\partial(\Omega r^2\sin\theta)/\partial r = -2\Omega\sin\theta$, and the $\hat{\boldsymbol{\varphi}}$ part is zero.

(c) The $z$ parts of @eq:crv-spherical-unit give $\hat{\mathbf{r}} \cdot \hat{\mathbf{z}} = \cos\theta$ and $\hat{\boldsymbol{\theta}} \cdot \hat{\mathbf{z}} = -\sin\theta$, so $\hat{\mathbf{z}} = \cos\theta\,\hat{\mathbf{r}} - \sin\theta\,\hat{\boldsymbol{\theta}}$ and the curl is $2\Omega\,\hat{\mathbf{z}} = \qty{1.458e-4}{s^{-1}}$ along the axis, the same at every point. A body that turns has a curl of twice its rate of turning, as in @ex:dvc-rigid.

(d) The only term of @eq:crv-div-sph is $\bigl(1/(r\sin\theta)\bigr)\,\partial F_\varphi/\partial\varphi = 0$.
:::

::: answer exr:crv-harmonic-check
(a), (b) The two terms cancel in each. (c) $z$ and $x^2 - y^2$.
:::

::: solution exr:crv-harmonic-check
(a) The radial term is $(1/r^2)\,\partial(r^2\cos\theta)/\partial r = 2\cos\theta/r$, and the $\theta$ term is $\bigl(1/(r^2\sin\theta)\bigr)\,\partial(-r\sin^2\theta)/\partial\theta = -2\cos\theta/r$. The sum is zero.

(b) The $s$ term is $(1/s)\,\partial(2s^2\cos 2\varphi)/\partial s = 4\cos 2\varphi$, and the $\varphi$ term is $(1/s^2)(-4s^2\cos 2\varphi) = -4\cos 2\varphi$. The sum is zero.

(c) $r\cos\theta = z$, whose second derivatives are all zero. $s^2\cos 2\varphi = s^2(\cos^2\varphi - \sin^2\varphi) = x^2 - y^2$, with $\nabla^2 = 2 - 2 = 0$.
:::

::: answer exr:crv-coax-potential
(a) $V = (\qty{10}{V})\ln(b/s)/\ln(b/a)$. (b) \qty{14.4}{kV/m} and \qty{3.61}{kV/m}. (c) \qty{2.08}{V}. (d) At \qty{1.0}{mm}.
:::

::: solution exr:crv-coax-potential
(a) There is no charge between the conductors, so $V$ is harmonic. It depends only on $s$, so $V = A + B\ln s$. The conditions $V(b) = 0$ and $V(a) = V_0 = \qty{10}{V}$ give $V = V_0\ln(b/s)/\ln(b/a)$, with $\ln(b/a) = \ln 4 = 1.386$.

(b) $E = -\mathrm{d}V/\mathrm{d}s = V_0/\bigl(s\ln(b/a)\bigr)$, pointing out. At $s = a$ it is $(\qty{10}{V})/\bigl((\qty{0.50e-3}{m})(1.386)\bigr) = \qty{14427}{V/m}$, and at $s = b$ it is four times smaller, \qty{3607}{V/m}.

(c) $V = (\qty{10}{V})\ln(4/3)/\ln 4 = (\qty{10}{V})(0.2877)/(1.386) = \qty{2.08}{V}$. Two thirds of the way across the gap, the potential has already fallen by four fifths.

(d) \qty{5}{V} is reached at \qty{1.0}{mm}, the geometric mean $\sqrt{ab}$, not at the midpoint \qty{1.25}{mm}. The potential is linear in $\ln s$, so its middle is the middle of $\ln s$. The field is strongest at the inner wire, and half the drop of the potential happens in the inner third of the gap.
:::

::: answer exr:crv-polar-laplacian
$\nabla^2 f = \partial^2 f/\partial r^2 + (1/r)\,\partial f/\partial r + (1/r^2)\,\partial^2 f/\partial\varphi^2$.
:::

::: hint exr:crv-polar-laplacian
From $r = \sqrt{x^2 + y^2}$ and $\tan\varphi = y/x$, find $\partial r/\partial x = \cos\varphi$ and $\partial\varphi/\partial x = -\sin\varphi/r$, so that $\partial/\partial x = \cos\varphi\,\partial/\partial r - (\sin\varphi/r)\,\partial/\partial\varphi$. Find $\partial/\partial y$ in the same way, and apply each operator twice.
:::

::: solution exr:crv-polar-laplacian
Write $f_r$ for $\partial f/\partial r$, and so on. By the chain rule, $\partial/\partial x = \cos\varphi\,\partial_r - (\sin\varphi/r)\,\partial_\varphi$ and $\partial/\partial y = \sin\varphi\,\partial_r + (\cos\varphi/r)\,\partial_\varphi$. Applying the first twice,
$$ \frac{\partial^2 f}{\partial x^2} = \cos^2\varphi\,f_{rr} + \frac{\sin^2\varphi}{r}\,f_r + \frac{2\sin\varphi\cos\varphi}{r^2}\,f_\varphi - \frac{2\sin\varphi\cos\varphi}{r}\,f_{r\varphi} + \frac{\sin^2\varphi}{r^2}\,f_{\varphi\varphi} . $$
The second gives the same with $\cos\varphi$ in place of $\sin\varphi$ and $-\sin\varphi$ in place of $\cos\varphi$, so the three terms with $\sin\varphi\cos\varphi$ change sign:
$$ \frac{\partial^2 f}{\partial y^2} = \sin^2\varphi\,f_{rr} + \frac{\cos^2\varphi}{r}\,f_r - \frac{2\sin\varphi\cos\varphi}{r^2}\,f_\varphi + \frac{2\sin\varphi\cos\varphi}{r}\,f_{r\varphi} + \frac{\cos^2\varphi}{r^2}\,f_{\varphi\varphi} . $$
In the sum the mixed terms cancel and $\sin^2\varphi + \cos^2\varphi = 1$, so $\nabla^2 f = f_{rr} + f_r/r + f_{\varphi\varphi}/r^2$. Since $(1/r)\,\partial(rf_r)/\partial r = f_{rr} + f_r/r$, this is @eq:crv-laplacian-cyl with $s = r$ and no $z$ term.
:::

::: answer exr:crv-dip-angles
(a) $26.57^\circ$. (b) $40.20^\circ$, with $I = 59.39^\circ$. (c) $60^\circ$, with $I = 73.90^\circ$.
:::

::: solution exr:crv-dip-angles
(a) $\tan\lambda_\mathrm{m} = \tan 45^\circ/2 = 0.5$, so $\lambda_\mathrm{m} = 26.57^\circ$, well below halfway to the pole.

(b) $F/B_0 = \sqrt{1 + 3\sin^2\lambda_\mathrm{m}} = 1.5$ gives $\sin^2\lambda_\mathrm{m} = 1.25/3 = 0.41667$, so $\sin\lambda_\mathrm{m} = 0.64550$ and $\lambda_\mathrm{m} = 40.20^\circ$. There $\tan I = 2\tan 40.20^\circ = 2 \times 0.84515 = 1.69031$, and $I = 59.39^\circ$.

(c) $H = B_0\cos\lambda_\mathrm{m} = B_0/2$ gives $\lambda_\mathrm{m} = 60^\circ$, and $\tan I = 2\tan 60^\circ = 2\sqrt3 = 3.4641$, so $I = 73.90^\circ$. The field there is $B_0\sqrt{1 + 3 \times 0.75} = 1.803\,B_0$, almost all of it down.
:::

::: answer exr:crv-orbit-field
(a) \qty{24.53}{\mu T}. (b) By the factor 0.8257. (c) \qty{182.3}{\mu T}; the factor 774.6.
:::

::: solution exr:crv-orbit-field
(a) At the station $r = \qty{6791.2}{km}$, so $a/r = 0.938155$ and $(a/r)^3 = 0.825704$. On the magnetic equator the field of the dipole is level and has the size $B_0(a/r)^3 = \qty{29.704}{\mu T} \times 0.825704 = \qty{24.53}{\mu T}$.

(b) The term of degree 4 falls as $(a/r)^6 = 0.681786$ and the dipole as $(a/r)^3 = 0.825704$, so their ratio falls by $(a/r)^3 = 0.8257$: the term is 17 percent smaller against the dipole than at the ground. The station sees a field closer to a dipole.

(c) At the top of the core $a/r = 1.830805$ and $(a/r)^3 = 6.13657$, so the field of the dipole on its equator is $\qty{29.704}{\mu T} \times 6.13657 = \qty{182.3}{\mu T}$. The term of degree 12 falls as $(a/r)^{14}$, so against the dipole it grows by $(a/r)^{11} = 774.6$. The terms of high degree are small at the ground, but they grow fast against the dipole on the way down. So the field at the core is far more patchy than at the ground. We have used the same potential all the way down to the core. That is right if the mantle carries no currents and no magnetised rock, which is close to true for the main field.
:::

::: answer exr:crv-dip-go
(a) $B_0 = \qty{29704.0}{nT}$ and the pole at $80.87^\circ$ N, $72.83^\circ$ W; the equator of the dipole reaches $9.13^\circ$ N at $107.17^\circ$ E. (b) At $2.5^\circ$ S, $17.5^\circ$ W: $-34.00^\circ$ from the model against $5.39^\circ$ from the rule, $39.39^\circ$ apart. (c) The wrong sign on 3.9 percent of the globe (65 cells), and more than $10^\circ$ off on 21.5 percent.
:::

::: hint exr:crv-dip-go
The three terms of degree 1 are $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ with $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$, and the unit vector to the north end of the axis is $-\mathbf{g}/B_0$; its $z$ part is $\sin\lambda_\mathrm{p}$. A point on the equator of the dipole has $\sin\lambda_\mathrm{m} = 0$ in @eq:crv-magnetic-latitude: solve it for $\tan\lambda$ and ask where $\cos(\varphi - \varphi_\mathrm{p})$ makes it largest.
:::

::: solution exr:crv-dip-go
(a) At the start of 2027, $g_1^0 = -29351.8 + 2 \times 12.0 = \qty{-29327.8}{nT}$, $g_1^1 = -1410.8 + 2 \times 9.7 = \qty{-1391.4}{nT}$ and $h_1^1 = 4545.4 - 2 \times 21.5 = \qty{4502.4}{nT}$. Then $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$, and $-\mathbf{g}/B_0 = (0.04684, -0.15158, 0.98734)$ gives $\lambda_\mathrm{p} = 80.87^\circ$ and $\varphi_\mathrm{p} = -72.83^\circ$. With $\sin\lambda_\mathrm{m} = 0$, @eq:crv-magnetic-latitude gives $\tan\lambda = -\cos(\varphi - \varphi_\mathrm{p})\cot\lambda_\mathrm{p}$. It is largest where $\cos(\varphi - \varphi_\mathrm{p}) = -1$, at $\varphi = \varphi_\mathrm{p} + 180^\circ = 107.17^\circ$ E, with $\tan\lambda = \cot\lambda_\mathrm{p}$, so $\lambda = 90^\circ - \lambda_\mathrm{p} = 9.13^\circ$ N. The program loops over the 36 latitudes from $-87.5^\circ$ to $87.5^\circ$ and the 72 longitudes from $-177.5^\circ$ to $177.5^\circ$, and computes $\lambda_\mathrm{m}$ and then $I$ at each.

(b) The two differ most at $2.5^\circ$ S, $17.5^\circ$ W, in the Atlantic west of Africa, where the model gives $-34.00^\circ$ and the rule $5.39^\circ$. There the dip equator bends north to about $12^\circ$ N, while the equator of the dipole lies near $5^\circ$ S, so the point lies between the two lines. The whole model uses the ellipsoid and the rule a sphere. This adds up to about $0.4^\circ$ to each difference, as at Hanoi in @ex:crv-field-hanoi, but it does not change the cell.

(c) The rule gets the sign wrong in 65 of the 2592 cells, 3.9 percent of the globe by area, all of them between the two lines of @fig:crv-dip-map. It is off by more than $10^\circ$ on 21.5 percent. (d) The line $I = 0$ of the rule is the smooth dashed wave of the map, and that of the model wanders about it, by about $17^\circ$ over West Africa.
:::

::: answer exr:crv-lab-offset
(a) $H = \qty{19.50}{\mu T}$, $Z = \qty{45.10}{\mu T}$ and $I = 66.62^\circ$. (b) $o_y = \qty{3.60}{\mu T}$ and $o_z = \qty{2.80}{\mu T}$. (c) Yes, within half of the errors. (d) $61.36^\circ$, because the offsets do not cancel.
:::

::: solution exr:crv-lab-offset
(a) $H = (23.1 + 15.9)/2 = \qty{19.50}{\mu T}$ and $Z = (47.9 + 42.3)/2 = \qty{45.10}{\mu T}$, so $I = \arctan(45.10/19.50) = 66.62^\circ$.

(b) $o_y = (23.1 - 15.9)/2 = \qty{3.60}{\mu T}$ and $o_z = (-42.3 + 47.9)/2 = \qty{2.80}{\mu T}$.

(c) Each part is half the difference of two means, so $\sigma_H = \sigma_Z = \sqrt{0.2^2 + 0.2^2}/2 = \qty{0.14}{\mu T}$, and with $F = \qty{49.14}{\mu T}$ the formula of the lab gives $\sigma_I = \sigma_H/F = 0.0029$, that is $0.165^\circ$. The differences from the model are \qty{-0.05}{\mu T} in $H$, \qty{0.02}{\mu T} in $Z$ and $0.07^\circ$ in $I$, all less than half the error. The spot agrees with the model.

(d) In A only, the phone reads $H + o_y = \qty{23.1}{\mu T}$ along $y$ and $-Z + o_z = \qty{-42.3}{\mu T}$ along $z$. Taken as $H$ and $Z$, these give $\arctan(42.3/23.1) = 61.36^\circ$, $5.3^\circ$ too low: the offset adds \qty{3.6}{\mu T} to $H$ and takes \qty{2.8}{\mu T} off $Z$. An app trusts the calibration of the phone to remove the offset. Turning the phone removes what the calibration leaves.
:::

::: answer exr:crv-lab-iron
(a) \qty{1.18}{\mu T}, to the north and up, $55.0^\circ$ above the horizontal. (b) \qty{1.19}{m}; \qty{0.032}{\mu T}. (c) About \qty{0.75}{m}. (d) No.
:::

::: solution exr:crv-lab-iron
(a) The extra field has \qty{0.68}{\mu T} to the north and, since $Z$ counts down, \qty{0.97}{\mu T} up. Its size is $\sqrt{0.68^2 + 0.97^2} = \qty{1.18}{\mu T}$, at $\arctan(0.97/0.68) = 55.0^\circ$ above the horizontal toward the north. The lab does not measure the part to the east.

(b) $B = \qty{4.0}{\mu T}\,(0.50\ \mathrm{m}/r)^3$ is \qty{0.3}{\mu T} at $r = \qty{0.50}{m} \times (4.0/0.3)^{1/3} = \qty{0.50}{m} \times 2.371 = \qty{1.19}{m}$. At \qty{2.5}{m} it is $\qty{4.0}{\mu T} \times 0.2^3 = \qty{0.032}{\mu T}$, ten times below the errors. This is the reason for the rule of \qty{1}{m} in step 3 of the lab, and for the second spot.

(c) $r = \qty{0.50}{m} \times (4.0/1.18)^{1/3} = \qty{0.50}{m} \times 1.500 = \qty{0.75}{m}$.

(d) No. The field of the crust is at most a few hundred nanotesla, less than \qty{1.18}{\mu T}, and it changes over distances of kilometres, so the two spots \qty{2}{m} apart see the same crust. A difference between them must come from something near one of them.
:::
