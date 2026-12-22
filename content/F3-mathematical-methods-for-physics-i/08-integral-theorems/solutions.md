---
title: Solutions
---

## Check yourself

::: answer chk:ith-ready
1. $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. In the curl, only $\partial F_y/\partial x = y$ is not zero, so $\nabla\times\mathbf{F} = y\,\hat{\mathbf{z}}$.
2. On the square $\mathbf{F}\cdot\hat{\mathbf{z}} = z = 2$ at every point, and the area is 1, so the flux is 2.
3. With $x = 2\cos\varphi$ and $y = 2\sin\varphi$, $-y\,\mathrm{d}x + x\,\mathrm{d}y = 4\,\mathrm{d}\varphi$, and the circulation is $8\pi$.
4. $\int_0^{2\pi}\int_0^\pi\int_0^a r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi \times 2 \times a^3/3 = 4\pi a^3/3$.
5. $\hat{\mathbf{n}} = (x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}})/a = \mathbf{r}/a$, the direction away from the centre.
:::

::: answer chk:ith-divergence
1. $\nabla\cdot\mathbf{F} = 3(x^2 + y^2 + z^2) = 3r^2$, so the flux is $\int_0^a 3r^2 \cdot 4\pi r^2\,\mathrm{d}r = 12\pi a^5/5$.
2. $\nabla\cdot\mathbf{c} = 0$, so the flux is zero. For a box with the faces $A_i$ and the normals $\hat{\mathbf{n}}_i$, the flux is $\mathbf{c}\cdot\sum_i A_i\hat{\mathbf{n}}_i = 0$ for every $\mathbf{c}$. So $\sum_i A_i\hat{\mathbf{n}}_i = \mathbf{0}$: the faces of a closed surface, each times its outward normal, add up to zero.
3. $\nabla\cdot\mathbf{F} = 0 + 0 + 0 = 0$, so the flux is zero. Without integrals: on the faces $x = \pm 1$ the normal part is $F_x = y$, which takes opposite values at $y$ and $-y$, so each face gives zero. The faces $y = \pm 1$ and $z = \pm 1$ give zero in the same way.
:::

::: answer chk:ith-gauss-law
1. The flux out of the cube is $q/\varepsilon_0$, and the six faces are alike, so each gives $q/(6\varepsilon_0)$. At a corner inside the cube the faces share the flux unequally, the three faces near the corner taking most of it, but Gauss's law counts only the charge inside, so the sum stays $q/\varepsilon_0$.
2. $\rho_q = \varepsilon_0\,\partial E_x/\partial x = 2\varepsilon_0 E_0 x/a^2$. Its integral over the cube is $(2\varepsilon_0 E_0/a^2)(a^2/2)\,a^2 = \varepsilon_0 E_0 a^2$. By the flux: the face $x = a$ gives $E_0 a^2$, the face $x = 0$ gives 0, and the other faces are parallel to the field. So $Q_\text{enc} = \varepsilon_0 E_0 a^2$ both ways.
3. In the real Earth the curve of @fig:ith-earth-gravity rises as $r$ falls below the surface. PREM gives \qty{9.829}{m/s^2} at a depth of \qty{3}{km} against \qty{9.822}{m/s^2} at the surface, but its top \qty{3}{km} is ocean, which is far lighter than two thirds of the mean density (@exr:ith-core-planet). In rock of \qty{2600}{kg/m^3}, also less than two thirds of the mean density, $g$ grows by about 0.03 percent on the way down \qty{3}{km}. In a uniform Earth $g \propto r$, and $g$ falls by $3/6371$, or 0.05 percent.
:::

::: answer chk:ith-continuity
1. The water is a liquid at the same depth, so by @eq:ith-pipe the width times the speed is the same: $v = 20 \times 1.5/50$ in metres per second, so $v = \qty{0.60}{m/s}$.
2. $\nabla\cdot\mathbf{v} = k - k = 0$, so the flow obeys $\nabla\cdot\mathbf{v} = 0$, the law for a liquid. The second flow has $\nabla\cdot\mathbf{v} = 2k$: liquid would have to be made at every point, so it does not obey the law.
:::

::: answer chk:ith-stokes
1. The edge on the $x$ axis has $y = 0$ and $\mathrm{d}y = 0$, and the edge on the $y$ axis has $x = 0$ and $\mathrm{d}x = 0$: both give zero. On the slanted edge, $x = a(1 - t)$ and $y = bt$ give $x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,\mathrm{d}t$. So $A = \tfrac12 ab$.
2. With $x = \cos\varphi$ and $y = \sin\varphi$, $y\,\mathrm{d}x = -\sin^2\varphi\,\mathrm{d}\varphi$, and the circulation is $-\pi$. By Stokes' theorem, $\nabla\times\mathbf{F} = -\hat{\mathbf{z}}$, and its flux through the unit disc is $-\pi$.
3. For a closed surface $S$ about $V$, $\oint_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot(\nabla\times\mathbf{F})\,\mathrm{d}V = 0$, since the divergence of a curl is zero. Stokes' theorem says the same: a closed surface has no edge, so the circulation round its edge is zero.
:::

::: answer chk:ith-faraday-ampere
1. $E = r\dot{B}/2$ with $r = \qty{0.020}{m}$ gives \qty{0.0050}{V/m}. The square has the area \qty{1.6e-3}{m^2} and lies inside the circle of the example, so the emf is $\qty{1.6e-3}{m^2} \times \qty{0.50}{T/s} = \qty{8.0e-4}{V}$. The emf of a loop in a uniform $\dot{B}$ depends on its area, not on its shape.
2. $\nabla\times\mathbf{B} = k(1 + 1)\,\hat{\mathbf{z}} = 2k\,\hat{\mathbf{z}}$, so $\mathbf{J} = (2k/\mu_0)\,\hat{\mathbf{z}}$: along $+z$ for $k > 0$.
3. In cylindrical coordinates the curl of $F_\varphi\,\hat{\boldsymbol{\varphi}}$ has the $z$ part $(1/s)\,\mathrm{d}(sF_\varphi)/\mathrm{d}s$, and $sF_\varphi = 1$ is constant, so the curl is zero. The circulation is $\int_0^{2\pi} (1/s)\,s\,\mathrm{d}\varphi = 2\pi$. Stokes' theorem does not apply on the disc, because the field is not defined on the axis.
:::

::: answer chk:ith-no-monopoles
1. The first field has the divergence $B_0(1 + 1 - 2)/a = 0$ and could be a magnetic field. The second has $3B_0/a$, and is not one.
2. The flux out of the closed box is zero, so the bottom face gives $0 - 1.2 + 0.3$ in microwebers, \qty{-0.9}{µWb}: into the box.
3. The meter has noise and an offset, it is held at slightly wrong places and angles, and a few readings stand for a whole face, which is the error of a coarse grid. Find the uncertainty of each face, add them in quadrature, and accept zero if the sum is within about two of these uncertainties.
:::

## Exercises

::: answer exr:ith-box-sphere
(a) 6. (b) The divergence 3 at the centre times the volume 2. (c) 0 and $4\pi$.
:::

::: solution exr:ith-box-sphere
(a) On the face $x = 2$ the normal part is $F_x = 2y$, and its integral over $0 \le y \le 2$, $0 \le z \le 1$ is 4. On $x = 1$ it is $-y$, which gives $-2$. On $y = 2$, $F_y = 2z$ gives 1, and on $y = 0$, $F_y = 0$. On $z = 1$, $F_z = x$ gives $1.5 \times 2 = 3$, and on $z = 0$, $F_z = 0$. The sum is $2 + 1 + 3 = 6$. The divergence is $y + z + x$, and its integral over the box is the volume 2 times the mean values $1.5 + 1 + 0.5$, which is 6 again. (b) At the centre $(1.5, 1, 0.5)$ the divergence is 3, and $3 \times 2 = 6$. The divergence is a linear function, and the mean of a linear function over a region symmetric about its centre is its value at the centre. A divergence such as $3r^2$ of @chk:ith-divergence has a mean larger than its value at the centre. (c) Over the ball about the origin, $x + y + z$ is as often negative as positive, so the flux is 0. About $(1, 1, 1)$ the divergence at the centre is 3, and the flux is $3 \times 4\pi/3 = 4\pi$.
:::

::: answer exr:ith-cone-volume
(a) $V = Ah/3$. (b) $\ell^3$. (c) A shift of the origin adds $\mathbf{c}\cdot\oint_S\hat{\mathbf{n}}\,\mathrm{d}A = 0$; the ball gives $4\pi a^3/3$ both ways.
:::

::: solution exr:ith-cone-volume
(a) Each point of the side of a cone or a pyramid lies on a straight line from the tip that stays in the surface. So $\mathbf{r}$ lies in the surface there, and $\mathbf{r}\cdot\hat{\mathbf{n}} = 0$. On the base, $\mathbf{r}\cdot\hat{\mathbf{n}}$ is the distance of the plane from the origin, $h$, at every point. So $V = \tfrac13 hA$, for any shape of the base. (b) The three faces through the corner contain the origin, and give zero. Each of the other three has $\mathbf{r}\cdot\hat{\mathbf{n}} = \ell$ and the area $\ell^2$, so $V = \tfrac13 \times 3\ell^3 = \ell^3$. (c) Move the origin to $\mathbf{c}$: $\mathbf{r}$ becomes $\mathbf{r} - \mathbf{c}$, and the integral changes by $-\mathbf{c}\cdot\oint_S \hat{\mathbf{n}}\,\mathrm{d}A$, which is zero by @chk:ith-divergence. For a ball about the origin, $\mathbf{r}\cdot\hat{\mathbf{n}} = a$, and $V = \tfrac13 a \cdot 4\pi a^2 = 4\pi a^3/3$. With the origin on the surface, the centre is at some $\mathbf{c}$ with $\lvert\mathbf{c}\rvert = a$, and $\mathbf{r} = \mathbf{c} + a\hat{\mathbf{n}}$. The part $\mathbf{c}\cdot\hat{\mathbf{n}}$ averages to zero over the sphere, and the part $a$ gives $4\pi a^3/3$ again.
:::

::: answer exr:ith-cloud-layer
(a) $E_z = \rho_q z/\varepsilon_0$ inside, $\pm\rho_q d/\varepsilon_0$ outside. (b) \qty{5.65e4}{V/m} and \qty{2.82e4}{V/m}. (c) $\mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$. (d) About \qty{20}{C} and \qty{441}{V/m}.
:::

::: solution exr:ith-cloud-layer
(a) By symmetry the field is vertical, points away from the middle plane, and has the same size at $z$ and $-z$. Take a box with two horizontal faces of area $A$ at $z$ and $-z$. The sides give no flux, so $2E A = Q_\text{enc}/\varepsilon_0$. Inside the layer $Q_\text{enc} = \rho_q \cdot 2zA$, which gives
$$ E_z = \frac{\rho_q z}{\varepsilon_0} \quad (\lvert z \rvert \le d) , \qquad \lvert E_z \rvert = \frac{\rho_q d}{\varepsilon_0} \quad (\lvert z \rvert \ge d) . $$
(b) With $\rho_q = \qty{1.0e-9}{C/m^3}$ and $d = \qty{500}{m}$, the field at the edge and beyond is \qty{5.65e4}{V/m}. At $z = \qty{250}{m}$ it is half of that, \qty{2.82e4}{V/m}. (c) $\nabla\cdot\mathbf{E} = \mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$ inside, and 0 outside, where there is no charge. (d) The charge per area is $2\rho_q d = \qty{1.0e-6}{C/m^2}$, and a disc of radius \qty{2.5}{km} holds \qty{19.6}{C}. At \qty{20}{km} it gives $Q/(4\pi\varepsilon_0 r^2) = \qty{441}{V/m}$, more than a hundred times weaker than near the layer. The model of a wide slab holds near the layer and away from its edges, at distances well below \qty{2.5}{km}. The ground, a conductor, and the negative charge lower in the cloud change the field further away.
:::

::: answer exr:ith-geiger
(a) $E = \lambda/(2\pi\varepsilon_0 s)$. (b) $\lambda = \qty{4.64e-9}{C/m}$, \qty{3.34e6}{V/m} at the wire and \qty{8.35e3}{V/m} at the tube. (c) Within \qty{83}{µm} of the axis.
:::

::: solution exr:ith-geiger
(a) The tube is long, so the field points away from the axis and depends only on $s$. On a cylinder of radius $s$ and length $\ell$ the ends give no flux, and the side gives $2\pi s\ell E$. It holds the charge $\lambda\ell$ of the wire, so $2\pi s\ell E = \lambda\ell/\varepsilon_0$. The charge of the tube lies outside the cylinder of radius $s < b$, so it adds nothing to the flux. (b) $V_0 = \int_a^b E\,\mathrm{d}s = \lambda\ln(b/a)/(2\pi\varepsilon_0)$. With $\ln(b/a) = \ln 400 = 5.991$, $\lambda/(2\pi\varepsilon_0) = \qty{83.45}{V}$, so $\lambda = \qty{4.64e-9}{C/m}$. At the wire, $E = \qty{83.45}{V}/a = \qty{3.34e6}{V/m}$, and at the tube, $\qty{83.45}{V}/b = \qty{8.35e3}{V/m}$. (c) $E > \qty{1.0e6}{V/m}$ for $s < \qty{83.45}{V}/\qty{1.0e6}{V/m} = \qty{83}{µm}$. The $1/s$ law puts a strong field in a thin sheath round a thin wire, with a modest voltage: the same \qty{500}{V} over \qty{1}{cm} between flat plates would give only \qty{5e4}{V/m}. The avalanche stays near the wire, wherever the radiation made the first ions.
:::

::: hint exr:ith-shell-hole
The shell with the hole is the whole shell plus a small disc of charge $-\sigma\pi b^2$ at the place of the hole, where $\sigma = Q/(4\pi R^2)$. A flat disc of charge has no field in its own plane at its centre.
:::

::: answer exr:ith-shell-hole
(a) The symmetry is lost. (b) \qty{4.44}{V/m}, toward the hole. (c) \qty{1997}{V/m}, outward, half of \qty{3994}{V/m}.
:::

::: solution exr:ith-shell-hole
(a) For the whole shell, symmetry says that the field inside points along $\hat{\mathbf{r}}$ with one size on each sphere, and zero flux then forces that size to be zero. With the hole, there is no symmetry, and zero flux says only that the field leaves the sphere on one side as much as it enters on the other. (b) $\sigma = Q/(4\pi R^2) = \qty{3.537e-8}{C/m^2}$. The shell with the hole is the whole shell, with no field inside, plus the charge $-\sigma\pi b^2 = \qty{-1.111e-11}{C}$ at the hole. At the centre this small charge gives
$$ E = \frac{\sigma\pi b^2}{4\pi\varepsilon_0 R^2} = \frac{\sigma b^2}{4\varepsilon_0 R^2} = \qty{4.44}{V/m} , $$
toward the hole, since the charge is negative. The charge on the far side is no longer balanced, and it pushes toward the hole. (c) Right outside the whole shell the field is $\sigma/\varepsilon_0 = \qty{3994}{V/m}$, and right inside it is zero. The small disc by itself gives $\sigma/(2\varepsilon_0)$ on each side, away from it, by Gauss's law on a flat box. The rest of the shell must give the other half, $\sigma/(2\varepsilon_0)$ outward, on both sides, so that the sums are $\sigma/\varepsilon_0$ and 0. In the hole only the rest of the shell acts, and the disc gave nothing in its own plane, so the field is $\sigma/(2\varepsilon_0) = \qty{1997}{V/m}$, outward.
:::

::: hint exr:ith-core-planet
The mass inside $r$ has $\mathrm{d}M/\mathrm{d}r = 4\pi r^2\rho(r)$. Write $g = GM(r)/r^2$, and note that $g/r = \tfrac43\pi G\bar\rho$.
:::

::: answer exr:ith-core-planet
(a) $\rho_c = \qty{10990}{kg/m^3}$, $\rho_m = \qty{4447}{kg/m^3}$. (c) It falls, to \qty{9.30}{m/s^2} at \qty{4987}{km}. (d) PREM stays between \qty{9.94}{m/s^2} and \qty{10.02}{m/s^2} in most of the mantle.
:::

::: solution exr:ith-core-planet
(a) $M = GM/G = \qty{5.972e24}{kg}$. The core has the volume $\tfrac43\pi r_c^3 = \qty{1.765e20}{m^3}$, so $\rho_c = \qty{10990}{kg/m^3}$. The mantle has the mass $M - M_c = \qty{4.032e24}{kg}$ in the volume $\tfrac43\pi(R^3 - r_c^3) = \qty{9.07e20}{m^3}$, so $\rho_m = \qty{4447}{kg/m^3}$. (b) Gauss's law on a sphere of radius $r$ gives $g = GM(r)/r^2$. Then
$$ \frac{\mathrm{d}g}{\mathrm{d}r} = \frac{G}{r^2}\frac{\mathrm{d}M}{\mathrm{d}r} - \frac{2GM}{r^3} = 4\pi G\rho - \frac{2g}{r} = 4\pi G\left(\rho - \tfrac23\bar\rho\right) , $$
since $M = \tfrac43\pi r^3\bar\rho$. So $g$ grows outward where the local density is more than two thirds of the mean density inside. (c) Right above the core $\bar\rho = \rho_c$, and $\rho_m/\rho_c = 0.40 < \tfrac23$, so $g$ falls outward from \qty{10.69}{m/s^2}. In the mantle $GM(r) = G(M_c - \tfrac43\pi\rho_m r_c^3) + \tfrac43\pi G\rho_m r^3$, so $g = G(M_c - \tfrac43\pi\rho_m r_c^3)/r^2 + \tfrac43\pi G\rho_m r$. It is smallest where $r^3 = 2(M_c - \tfrac43\pi\rho_m r_c^3)/(\tfrac43\pi\rho_m)$, at $r = \qty{4987}{km}$, where $\bar\rho = \tfrac32\rho_m = \qty{6671}{kg/m^3}$ and $g = \qty{9.30}{m/s^2}$. Then $g$ rises to \qty{9.820}{m/s^2} at the surface. (d) In PREM, $g$ falls from \qty{10.69}{m/s^2} to \qty{9.94}{m/s^2} near \qty{4880}{km}, rises to \qty{10.02}{m/s^2} at the top of the lower mantle, and falls to \qty{9.82}{m/s^2} at the surface. The mantle of PREM is denser at depth, from \qty{5567}{kg/m^3} at the core to about \qty{3400}{kg/m^3} near the top, because the rock is squeezed and changes its crystals. That puts more mass low in the mantle and keeps $g$ higher in the mantle than the model with one density does.
:::

::: answer exr:ith-earth-charge
(a) \qty{-4.5e5}{C}. (b) About \qty{4.3e5}{C}, \qty{8.4e-14}{C/m^3}. (c) About \qty{1000}{A} and 7 minutes.
:::

::: solution exr:ith-earth-charge
(a) On a sphere right above the ground the outward field is $E_r = \qty{-100}{V/m}$, so $Q = 4\pi R^2\varepsilon_0 E_r$. With $4\pi R^2 = \qty{5.10e14}{m^2}$, $Q = \qty{-4.5e5}{C}$. (b) On the sphere at \qty{10}{km}, $E_r = \qty{-5}{V/m}$ gives $Q_\text{enc} = \qty{-2.3e4}{C}$. The air between the two spheres holds the difference, about \qty{4.3e5}{C}, in the volume $4\pi R^2 \times \qty{10}{km} = \qty{5.1e18}{m^3}$. That is \qty{8.4e-14}{C/m^3}, or about $5 \times 10^5$ times \const{e} in each cubic metre. (c) The current is $\qty{2e-12}{A/m^2} \times \qty{5.10e14}{m^2} = \qty{1.0e3}{A}$. By the equation of continuity, it would bring the charge of the Earth to zero in $\qty{4.5e5}{C}/\qty{1.0e3}{A} = \qty{450}{s}$, about 7 minutes. The field does not vanish in fair weather, so something charges the Earth all the time. The thunderstorms of the whole Earth do it, as Feynman, Leighton and Sands explain [@feynman1964, Chapter 9].
:::

::: answer exr:ith-blood
(a) \qty{9.0e-5}{m^3/s}, about \qty{5.4}{L} a minute. (b) \qty{0.18}{m^2}, about $3.6 \times 10^9$ capillaries. (c) About \qty{0.2}{L}.
:::

::: solution exr:ith-blood
(a) The aorta has the area $\pi \times (\qty{0.012}{m})^2 = \qty{4.5e-4}{m^2}$, and the blood brings $\qty{4.5e-4}{m^2} \times \qty{0.20}{m/s} = \qty{9.0e-5}{m^3/s}$, or \qty{5.4}{L} each minute. (b) Blood is a liquid, so $v_1A_1 = v_2A_2$, and the capillaries have the area $\qty{9.0e-5}{m^3/s}/\qty{5e-4}{m/s} = \qty{0.18}{m^2}$, 400 times that of the aorta. One capillary has $\pi \times (\qty{4e-6}{m})^2 = \qty{5.0e-11}{m^2}$, so there are about $3.6 \times 10^9$. (c) $\qty{0.18}{m^2} \times \qty{1e-3}{m} = \qty{1.8e-4}{m^3}$, about \qty{0.2}{L}, a few percent of the blood of an adult. The assumptions: the flow is steady when averaged over a beat, blood does not change its volume, and none leaks out. Also, all the blood passes through one layer of capillaries on each round.
:::

::: answer exr:ith-traffic
(b) 60 cars, 140 per kilometre. (c) About \qty{8.6}{km/h}. (d) A term for the cars that leave.
:::

::: solution exr:ith-traffic
(a) The stretch holds $\int_x^{x + \Delta x} n\,\mathrm{d}x$ cars. Cars come in at $x$ at the rate $j(x)$ and leave at $x + \Delta x$ at the rate $j(x + \Delta x)$, so the number changes at the rate $j(x) - j(x + \Delta x)$. Divide by $\Delta x$ and let it shrink: $\partial n/\partial t = -\partial j/\partial x$. This is @eq:ith-continuity on a line, with cars for mass. (b) At first $j = 20 \times 90 = 1800$ cars an hour. In \qty{0.10}{h} the stretch gains $(1800 - 1200) \times 0.10 = 60$ cars, that is 120 more per kilometre over \qty{0.50}{km}, and the mean is 140 cars per kilometre. (c) $v = j/n = 1200/140$ in kilometres per hour, about \qty{8.6}{km/h}. The cars are not spread evenly: a queue grows back from the accident, with free traffic behind it. (d) An exit removes cars inside the region, so $\partial n/\partial t + \partial j/\partial x = -e$, where $e$ is the number of cars per kilometre per hour that leave the road there.
:::

::: answer exr:ith-capacitor
(a) $Q = I_0\tau(1 - e^{-t/\tau})$: \qty{5.06e-10}{C} at $t = \tau$, \qty{8.0e-10}{C} at the end. (b) \qty{9.04e3}{V/m} and \qty{9.0}{V}. (c) \qty{9.04e4}{V/(m s)} at $t = 0$.
:::

::: solution exr:ith-capacitor
(a) No current leaves the plate, so by the integral form of continuity $\mathrm{d}Q/\mathrm{d}t = I$, and $Q = \int_0^t I_0 e^{-t'/\tau}\,\mathrm{d}t' = I_0\tau(1 - e^{-t/\tau})$. With $I_0\tau = \qty{8.0e-10}{C}$, $Q(\tau) = \qty{8.0e-10}{C} \times 0.632 = \qty{5.06e-10}{C}$, and $Q$ ends at \qty{8.0e-10}{C}. (b) Assume that the field is zero in the metal, which holds in equilibrium, and nearly so while the charge grows this slowly. Assume also that it is zero outside the pair of plates and uniform between them, which holds away from the edges for a gap much smaller than the plates. Then a box with one face of area $A'$ in the metal and one in the gap has the flux $EA'$ and holds the charge $QA'/A$, so $E = Q/(\varepsilon_0 A)$. At the end, $E = \qty{9.04e3}{V/m}$, and $Ed = \qty{9.0}{V}$, the voltage of a small battery. (c) $\varepsilon_0 A\,\partial E/\partial t = \mathrm{d}Q/\mathrm{d}t = I$. At $t = 0$, $\partial E/\partial t = I_0/(\varepsilon_0 A) = \qty{9.04e4}{V/(m s)}$. Maxwell's term $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ has the flux $\mu_0\varepsilon_0 A\,\partial E/\partial t = \mu_0 I$ through the bag between the plates, the same as $\mu_0 I$ through the flat disc that the wire crosses. With it, the two surfaces give one circulation, as Stokes' theorem demands.
:::

::: answer exr:ith-square-circulation
(a) $\tfrac12$. (b) $x_0\ell^2$. (c) The field is stronger on its right side: counterclockwise for $x > 0$.
:::

::: solution exr:ith-square-circulation
(a) The bottom side has $y = 0$, so $F_x = 0$. The right side, $x = 1$, has $F_y = 1$ and gives 1. The top side, run from $x = 1$ to $x = 0$ at $y = 1$, gives $\int_1^0 x\,\mathrm{d}x = -\tfrac12$. The left side has $F_y = 0$. The sum is $\tfrac12$. By Green's theorem, $\partial F_y/\partial x - \partial F_x/\partial y = 2x - x = x$, and its integral over the square is $\tfrac12$. (b) The integral of $x$ over the square is its area $\ell^2$ times its mean, the value at the centre, $x_0$. So the circulation per area is $x_0$ for any size, the curl at the centre. (c) On the $x$ axis the field points along $+y$, and is stronger at larger $x$. A wheel at $x > 0$ is pushed harder on its right side than on its left, so it turns counterclockwise, at the rate set by the curl $x$. Straight lines of different strengths have a curl, as the shear of a river near its bank does.
:::

::: answer exr:ith-field-area
(b) \qty{4350}{m^2}. (c) \qty{-4350}{m^2}. (d) \qty{105}{m^2}, 2.4 percent.
:::

::: solution exr:ith-field-area
(a) On the edge put $x = x_1 + t(x_2 - x_1)$ and $y = y_1 + t(y_2 - y_1)$ for $0 \le t \le 1$. Then $x\,\mathrm{d}y - y\,\mathrm{d}x = [x_1(y_2 - y_1) - y_1(x_2 - x_1)]\,\mathrm{d}t = (x_1 y_2 - x_2 y_1)\,\mathrm{d}t$, the same at each $t$. Half of it, added over the edges, is @eq:ith-area for the polygon. (b) The five edges give 0, 2400, 4400, 1900 and 0, in square metres. Half of the sum is \qty{4350}{m^2}. (c) Each term changes its sign, and the sum gives \qty{-4350}{m^2}: the sign tells the direction of the walk. (d) A change $\delta x$ of corner $i$ changes the two terms that hold $x_i$ by $\tfrac12\,\delta x\,(y_{i+1} - y_{i-1})$. Here $y_{i+1} - y_{i-1} = 70 - 0$ in metres, so $A$ grows by $\tfrac12 \times \qty{3}{m} \times \qty{70}{m} = \qty{105}{m^2}$, 2.4 percent. An error along the line that joins the two neighbours of a corner changes nothing. An error across that line changes the most, and more so when the neighbours are far apart.
:::

::: answer exr:ith-vortex
(b) $2\pi$. (c) 0. (d) Green's theorem gives zero for the region with the hole, so the square and the circle have the same circulation.
:::

::: solution exr:ith-vortex
(a) $\partial F_y/\partial x = \partial_x [x/(x^2 + y^2)] = (y^2 - x^2)/(x^2 + y^2)^2$, and $\partial F_x/\partial y = \partial_y [-y/(x^2 + y^2)] = (y^2 - x^2)/(x^2 + y^2)^2$. They are equal, so the curl is zero away from the origin. (b) On the right side, $x = 1$ and $F_y = 1/(1 + y^2)$, which gives $\int_{-1}^1 \mathrm{d}y/(1 + y^2) = 2\arctan 1 = \pi/2$. The four sides are alike by symmetry, and the sum is $2\pi$. (c) The bottom side has $F_x = 0$. The right side gives $\int_0^1 3\,\mathrm{d}y/(9 + y^2) = \arctan\tfrac13 = 0.32175$. The top side, run from $x = 3$ to 2, gives $\int_2^3 \mathrm{d}x/(1 + x^2) = \arctan 3 - \arctan 2 = 0.14190$. The left side, run down, gives $-\arctan\tfrac12 = -0.46365$. The sum is zero, since $\arctan\tfrac13 = \pi/2 - \arctan 3$ and $\arctan\tfrac12 = \pi/2 - \arctan 2$. Green's theorem applies, because the square does not hold the origin, and it gives zero. (d) The edge of the region between the two loops is the square counterclockwise and the circle clockwise. The curl is zero in the region, so Green's theorem gives $\Gamma_\text{square} - \Gamma_\text{circle} = 0$. On the circle of radius $s$, the field has the size $1/s$ along the circle, so $\Gamma_\text{circle} = 2\pi$. Any loop that goes once round the origin can be compared with a small circle in the same way. The field is that of a straight wire, @ex:ith-wire, outside the wire.
:::

::: answer exr:ith-bowl
(a), (b) and (c) $3\pi/2$. (d) The added curl $(-x, 0, z)$ has the flux $\tfrac{2\pi}{3} - \tfrac{2\pi}{3} = 0$ through the bowl.
:::

::: solution exr:ith-bowl
(a) With $x = \cos\varphi$ and $y = \sin\varphi$, $\mathbf{F}\cdot\mathrm{d}\mathbf{r} = (\sin^4\varphi + \cos^4\varphi)\,\mathrm{d}\varphi$. The mean of $\sin^4\varphi + \cos^4\varphi = 1 - 2\sin^2\varphi\cos^2\varphi$ is $1 - \tfrac14 = \tfrac34$, so the circulation is $3\pi/2$. (b) $\nabla\times\mathbf{F} = 3(x^2 + y^2)\,\hat{\mathbf{z}} = 3s^2\,\hat{\mathbf{z}}$, and its flux through the disc is $\int_0^1 3s^2 \cdot 2\pi s\,\mathrm{d}s = 3\pi/2$. (c) On the bowl $\hat{\mathbf{n}} = \mathbf{r}$, $\hat{\mathbf{z}}\cdot\hat{\mathbf{n}} = \cos\theta$, $s = \sin\theta$ and $\mathrm{d}A = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. The flux is $2\pi\int_0^{\pi/2} 3\sin^3\theta\cos\theta\,\mathrm{d}\theta = 2\pi \times \tfrac34 = 3\pi/2$. (d) The new term is zero on the plane $z = 0$, so the circulation does not change. Its curl is $(-x, 0, z)$, whose $z$ part is zero on the disc. On the bowl its flux is $\int (z^2 - x^2)\,\mathrm{d}A$. Over the whole sphere $x^2$, $y^2$ and $z^2$ each have the integral $4\pi/3$, a third of $\int r^2\,\mathrm{d}A = 4\pi$, and the bowl has half of each. So the change is $2\pi/3 - 2\pi/3 = 0$.
:::

::: answer exr:ith-coax
(a) $\mu_0 Is/(2\pi a^2)$, $\mu_0 I/(2\pi s)$ and 0. (b) \qty{4.0e-4}{T}, \qty{8.0e-4}{T} and \qty{1.74e-4}{T}. (c) \qty{6.10e-7}{Wb/m}.
:::

::: solution exr:ith-coax
(a) By symmetry the field runs round the axis with a size that depends only on $s$, so a circle of radius $s$ has the circulation $2\pi sB$. Inside the wire the circle holds the current $I s^2/a^2$, between the wire and the tube it holds $I$, and outside it holds $I - I = 0$:
$$ B = \frac{\mu_0 I s}{2\pi a^2} \quad (s < a) , \qquad B = \frac{\mu_0 I}{2\pi s} \quad (a < s < b) , \qquad B = 0 \quad (s > b) . $$
(b) $\mu_0 I/(2\pi) = \qty{4.0e-7}{T m}$, so $B(a) = \qty{8.0e-4}{T}$ and $B(a/2) = \qty{4.0e-4}{T}$, and $B(b) = \qty{1.74e-4}{T}$. These are 16, 8 and 3.5 times the field of the Earth. (c) The strip has the length \qty{1}{m} along the axis, and the field crosses it at right angles. So the flux per metre is $\int_a^b \mu_0 I/(2\pi s)\,\mathrm{d}s = (\mu_0 I/2\pi)\ln(b/a)$. With $\ln 4.6 = 1.526$, this is \qty{6.10e-7}{Wb/m}. Divided by the current, it gives the part of the self-inductance of the cable from the gap, about \qty{0.3}{µH} per metre. If the current is spread evenly in the inner wire, the field inside the wire adds $\mu_0/8\pi = \qty{0.05}{µH}$ per metre. (d) A circle round the whole cable holds no net current, so the field outside is zero, and the compass feels only the Earth. A single wire gives \qty{8e-6}{T} at \qty{5}{cm}, a sixth of the field of the Earth.
:::

::: answer exr:ith-magnet-end
(a) \qty{3.14e-5}{Wb} out; it comes back through the cut. (b) A little more than $+$\qty{3.14e-5}{Wb}. (c) No.
:::

::: solution exr:ith-magnet-end
(a) The cut is a disc of area $\pi a^2 = \qty{7.85e-5}{m^2}$, crossed by the field toward the north end, that is into the sphere. The flux in through it is $B\pi a^2 = \qty{3.14e-5}{Wb}$. The flux out of the whole sphere is zero by @eq:ith-no-monopoles-integral, so the part outside the magnet carries \qty{3.14e-5}{Wb} out. The lines that leave the north end come back in through the cut, inside the magnet, and none ends. (b) With a field from north to south inside, the flux through the cut would point out of the sphere too. The whole sphere would give the outside part, $+$\qty{3.14e-5}{Wb}, plus the outward flux through the cut, which is small for a long magnet: the magnetic charge of the north end. The two models differ inside the magnet. A probe in a thin hole along the axis can measure the field there, and so can fast charged particles that pass through magnetised iron. Both show the field from south to north, as in a loop of current. (c) No. The part of the sphere outside the magnet is not a closed surface. The missing part, the cut, carries the same flux in.
:::

::: answer exr:ith-wmm-hemisphere
(a) North \qty{-7.696e9}{Wb}, south \qty{7.696e9}{Wb}. (b) About \qty{7.69e9}{Wb} down through the disc. (c) \qty{-7.486e9}{Wb} and \qty{-1.74e8}{Wb}, together \qty{-7.660e9}{Wb}. (d) The line $B_r = 0$ is not the equator.
:::

::: solution exr:ith-wmm-hemisphere
(a) The 1296 northern cells give \qty{-7.696e9}{Wb} and the 1296 southern cells give \qty{7.696e9}{Wb}. Their sum, \qty{-4.1e5}{Wb}, is the net flux of @ex:ith-earth-flux. The field enters in the north and leaves in the south. (b) The northern half and the disc of the equator make a closed surface. The magnetic field has zero divergence everywhere, in the rock and in the iron of the core too, so the flux out of this surface is zero. The flux out of the half is \qty{-7.696e9}{Wb}, so the flux down through the disc is \qty{7.696e9}{Wb} on this grid; part (c) gives the converged value, about \qty{7.69e9}{Wb}. The field lines cross the plane of the equator from north to south inside the Earth. The assumption is the law $\nabla\cdot\mathbf{B} = 0$ inside the Earth, where no one can measure. (c) A term of order $m$ varies as $\cos m\varphi$ or $\sin m\varphi$, whose integrals over a full turn are zero. For $m = 0$, with $\mu = \cos\theta$ and $\mathrm{d}A = a^2\,\mathrm{d}\mu\,\mathrm{d}\varphi$, the flux through the northern half is $2\pi a^2(n + 1)g_n^0\int_0^1 P_n(\mu)\,\mathrm{d}\mu$. For even $n$, $P_n$ is even, and $\int_{-1}^1 P_n\,\mathrm{d}\mu = 0$ gives $\int_0^1 P_n\,\mathrm{d}\mu = 0$. For $n = 1$ the integral is $\tfrac12$, and the flux is $2\pi a^2 g_1^0 = \qty{-7.486e9}{Wb}$. For $n = 3$ it is $\tfrac54 - \tfrac32$ over 2, that is $-\tfrac18$, and the flux is $-\pi a^2 g_3^0 = \qty{-1.74e8}{Wb}$. Together, \qty{-7.660e9}{Wb}, 0.5 percent below the size of the sum of the cells. The odd terms up to $n = 11$ give \qty{-7.688e9}{Wb}, and the cells of 5 degrees, which take $B_r$ at their centres, add the last \qty{-0.008e9}{Wb}. (d) The cells with $B_r > 0$ do not form the southern half. Some lie in the north, and some southern cells have $B_r < 0$. The southern half counts both signs, and the positive cells count only one, so their flux is larger by \qty{1.6e8}{Wb}.
:::

::: answer exr:ith-go-cube
(a) (i) and (ii) give 24 for every $n$; (iii) gives 18, 23.625 and 23.977. (b) As $24/n^2$. (c) 12.7645, 12.5785 and 12.5671, against $4\pi = 12.5664$; (iii) gives 0.
:::

::: solution exr:ith-go-cube
The package `cubeflux` has the three sums. The sum (ii) adds the fluxes of the small cubes:

```go file=examples/F3/cubeflux/cubeflux.go region=cells
h := 2 / float64(n)
var sum float64
for i := 0; i < n; i++ {
    x := -1 + (float64(i)+0.5)*h
    for j := 0; j < n; j++ {
        y := -1 + (float64(j)+0.5)*h
        for k := 0; k < n; k++ {
            z := -1 + (float64(k)+0.5)*h
            sum += CellFlux(f, x, y, z, h)
        }
    }
}
return sum
```

(a) On the faces $x = \pm 1$ the normal part of $(x^3, y^3, z^3)$ is 1 at every point, so (i) gives $6 \times 4 = 24$ for every $n$. The sum (ii) gives the same to rounding, for this field and for any other, at every $n$. Each inner face of the grid belongs to two small cubes, with opposite normals and the same value at its centre. So its flux cancels, and what is left are the outer faces, taken as in (i). This is the argument of @sec:ith-gauss-theorem, made exact for the sums. The divergence $3(x^2 + y^2 + z^2)$ at the centres gives 18, 23.625 and 23.977 for $n = 2$, 8 and 32. (b) The midpoint rule misses $\int_{-1}^1 x^2\,\mathrm{d}x = \tfrac23$ by $h^2/6$ with $h = 2/n$, and the sum (iii) misses 24 by exactly $24/n^2$. The flux of a small cube, divided by its volume, differs from the divergence at its centre by a term of order $h^2$, and these terms do not cancel. (c) The faces give 12.7645 for $n = 4$, 12.5785 for $n = 16$ and 12.5671 for $n = 64$, with the errors 0.198, 0.0121 and $7.6 \times 10^{-4}$, which fall as $1/n^2$. The sum (iii) gives 0 for every $n$, because the divergence is zero at each centre. The theorem asks for a field with continuous derivatives in the whole region, and this field is infinite at $\mathbf{p}$. The sum (ii) still equals (i). The small cubes near $\mathbf{p}$ give large values of both signs, and these carry the $4\pi$. For $n = 8$ the cube that holds the charge gives 47.75 and its neighbour $-33.04$.
:::

::: answer exr:ith-lab-earth
(a) Opposite faces get opposite fluxes, so the sum is zero. (b) \qty{-0.433}{\mu Wb} on each face and \qty{-2.60}{\mu Wb} in all, more than 40 times the uncertainty. (c) \qty{0.30}{\mu Wb} in both ways; the background of step 3 takes it away.
:::

::: solution exr:ith-lab-earth
(a) The field of the Earth is the same at each point of the box. On the face $+x$ it adds $B_x A$, and on the face $-x$, whose normal is $-\hat{\mathbf{x}}$, it adds $-B_x A$; the same holds for $y$ and $z$. The six terms cancel in pairs. This is the divergence theorem for a uniform field, whose divergence is zero. A single face can get up to $\qty{50}{\mu T} \times \qty{0.01}{m^2} = \qty{0.50}{\mu Wb}$, as much as the faces of the magnet. (b) The phone lies flat, so it reads the vertical part of the field, $-\qty{50}{\mu T} \times \sin 60° = \qty{-43.3}{\mu T}$, on every face. Each face gets $\qty{-43.3}{\mu T} \times \qty{0.01}{m^2} = \qty{-0.433}{\mu Wb}$, and the six give \qty{-2.60}{\mu Wb}, 43 times the uncertainty of the lab. The simulated readings give \qty{-2.61}{\mu Wb}, the same with the net flux of the magnet added. The fluxes no longer cancel because the box turns and the field does not: the normal of each face points up in turn. (c) The offset is along the $z$ axis of the phone, and in both ways that axis points along the outward normal of the face it lies on. So each face gets $\qty{5}{\mu T} \times \qty{0.01}{m^2} = \qty{0.050}{\mu Wb}$ and the net flux \qty{0.30}{\mu Wb}, five times the uncertainty. An error that turns with the normal does not cancel. The readings with the magnet away, in step 3, hold the offset as well as the field of the Earth, and taking them away removes both.
:::

::: answer exr:ith-lab-touch
(a) Integrate $B_z\,2\pi s\,\mathrm{d}s$. (b) At $s = \sqrt{2}\,d = \qty{8.5}{mm}$, $\Phi = \mu_0 m/(3\sqrt{3}\,d) = \qty{10.1}{\mu Wb}$; the field at the centre is \qty{0.23}{T}, 50 to 100 times the range. (c) $\Phi(s)$ falls to zero; the box holds the whole magnet. (d) \qty{93}{\mu Wb}, ten times too much.
:::

::: solution exr:ith-lab-touch
(a) The ring between $s$ and $s + \mathrm{d}s$ has the area $2\pi s\,\mathrm{d}s$, so $\Phi(s) = \int_0^s B_z\,2\pi s'\,\mathrm{d}s'$. The derivative of $s^2/(s^2 + d^2)^{3/2}$ is
$$ \frac{2s}{(s^2 + d^2)^{3/2}} - \frac{3s^3}{(s^2 + d^2)^{5/2}} = \frac{s\,(2d^2 - s^2)}{(s^2 + d^2)^{5/2}} , $$
and $\mu_0 m/2$ times it is $2\pi s\,B_z$. At $s = 0$ both sides are zero, so $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) $\Phi$ grows while $B_z > 0$, up to $s = \sqrt{2}\,d = \qty{8.5}{mm}$, where $\Phi = \mu_0 m \cdot 2d^2/\bigl(2(3d^2)^{3/2}\bigr) = \mu_0 m/(3\sqrt{3}\,d)$. With $m = \qty{0.25}{A.m^2}$ and $d = \qty{0.006}{m}$, $\Phi = \qty{1.01e-5}{Wb}$, about \qty{10.1}{\mu Wb}, eight times the largest face flux of the lab. The field at the centre is $B_z = \mu_0 m/(2\pi d^3) = \qty{0.23}{T}$, 50 to 100 times a range of a few thousand microtesla, so the phone saturates there. (c) For $s \gg d$, $\Phi \approx \mu_0 m/(2s)$, which falls to zero: the flux that leaves through the spot of radius \qty{8.5}{mm} comes back in through the rest of the plane, where $B_z < 0$. On the box, it comes back through the rest of the face and the other faces. The surface of the box does not cut the magnet, so it holds all of it, and each field line that leaves the box comes back into it. The law does not care how close the magnet is. (d) The midpoint rule takes the field at the centre for the whole cell: $\qty{0.23}{T} \times \qty{4e-4}{m^2} = \qty{93}{\mu Wb}$, ten times the true \qty{9.57}{\mu Wb}. The field changes over \qty{8.5}{mm}, less than a cell, so the grid cannot follow it, and the sensor saturates as well. A magnet against a face spoils the measurement, not the law. That is why the lab keeps it more than \qty{3}{cm} from each face.
:::

::: hint exr:ith-lab-grid
Write the field of the dipole as a function of a point, and add $B_z$ times $(L/n)^2$ over the centres of the cells, with $L = \qty{0.10}{m}$. For (b), the errors of the $n^2$ points are independent, and each is multiplied by an area $(L/n)^2$.
:::

::: answer exr:ith-lab-grid
(a) The errors are \qty{-0.0130}{\mu Wb}, \qty{-0.0034}{\mu Wb} and \qty{-0.0008}{\mu Wb}; they fall by a factor of about 4. (b) \qty{0.019}{\mu Wb} and \qty{0.0095}{\mu Wb}. (c) The finer grid gives about \qty{0.029}{\mu Wb}, half; four readings of each point give \qty{0.036}{\mu Wb}, held up by the grid part.
:::

::: solution exr:ith-lab-grid
(a) The sums are \qty{-1.27570}{\mu Wb}, \qty{-1.26611}{\mu Wb} and \qty{-1.26359}{\mu Wb} for $n = 5$, 10 and 20, so the errors are \qty{-0.01295}{\mu Wb}, \qty{-0.00337}{\mu Wb} and \qty{-0.00085}{\mu Wb}. Each time $n$ doubles the error falls by 3.8 and then by 4.0, as for the midpoint rule, whose error goes as the square of the step. At $n = 5$ it is about a third of the place part, \qty{0.038}{\mu Wb}, so the grid of the lab is fine enough on this face. (b) A shift moves the reading of a point by about $g\,\delta$, with $g$ the gradient and $\delta = \qty{2}{mm}$, and the flux by $g\,\delta\,(L/n)^2$. The $n^2$ errors are independent, so they add in quadrature to $\sqrt{n^2}\,\bar{g}\,\delta\,(L/n)^2 = \bar{g}\,\delta L^2/n$, with $\bar{g}$ the root mean square of the gradient over the face. So the place part falls as $1/n$: \qty{0.019}{\mu Wb} at $n = 10$ and \qty{0.0095}{\mu Wb} at $n = 20$. The model, with the exact gradient, gives 0.0187 and \qty{0.0093}{\mu Wb}. (c) For the net flux the lab has the noise \qty{0.004}{\mu Wb}, the place \qty{0.056}{\mu Wb} and the grid \qty{0.023}{\mu Wb}, \qty{0.061}{\mu Wb} in all. The grid of 10 by 10 halves the place part to \qty{0.028}{\mu Wb} and cuts the grid part by four to about \qty{0.006}{\mu Wb}. The noise stays small, so the total is about \qty{0.029}{\mu Wb}, half. Four readings of each point, each with a new place, also halve the place part, since the mean of four independent errors has half the error. But the grid part stays \qty{0.023}{\mu Wb}, and the total is about \qty{0.036}{\mu Wb}. The finer grid is better, because it cuts both large parts.
:::
