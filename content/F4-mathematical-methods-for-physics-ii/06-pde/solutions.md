---
title: Solutions
---

## Check yourself

::: answer chk:pde-ready
1. $\partial f/\partial t = -3x^2 e^{-3t}$ and $\partial^2 f/\partial x^2 = 2e^{-3t}$.
2. $\nabla \cdot \mathbf{F} = 2x + x = 3x$, which is $3$ at $(1, 2, 0)$.
3. By continuity $\partial\rho/\partial t = -\nabla \cdot \mathbf{J} = -k = \qty{-3}{C/(s.m^3)}$. The charge density falls at the same rate everywhere.
4. $kA\,\Delta T/L = \qty{0.80}{W/(m.K)}\times\qty{1.0}{m^2}\times\qty{10}{K}/\qty{4.0e-3}{m} = \qty{2.0}{kW}$.
5. $c = \sqrt{\qty{100}{N}/\qty{0.25}{kg/m}} = \qty{20}{m/s}$.
:::

::: answer chk:pde-diffusion
1. $J = -D\,\partial u/\partial x = -\qty{5e-10}{m^2/s}\times\qty{2}{mol/m^4} = \qty{-1.0e-9}{mol/(s.m^2)}$, towards $-x$, down the slope. The profile is straight, so as much flows in as out, and the concentration does not change.
2. Nine times as long, since the time goes as the square of the width.
3. $D = \qty{16}{W/(m.K)}/(\qty{8000}{kg/m^3}\times\qty{500}{J/(kg.K)}) = \qty{4.0e-6}{m^2/s}$. Copper spreads heat $1.16\times10^{-4}/(4.0\times10^{-6}) = 29$ times faster.
:::

::: answer chk:pde-wave
1. $F_\mathrm{T} = \mu c^2 = \qty{0.25}{kg/m}\times(\qty{10}{m/s})^2 = \qty{25}{N}$.
2. \qty{2.0}{cm}, half the height, with the same width.
3. The first two. They have the forms $f(x - 2t)$ and $g(x + 2t)$. For $e^{-t}\sin x$, $\partial^2 u/\partial t^2 = e^{-t}\sin x$ but $4\,\partial^2 u/\partial x^2 = -4e^{-t}\sin x$. It solves the diffusion equation with $D = 1$ instead.
:::

::: answer chk:pde-laplace
1. The profile is a straight line from \qty{30}{°C} to \qty{70}{°C}, rising \qty{100}{K/m}. At \qty{0.10}{m} it is \qty{40}{°C}.
2. $x^2 - y^2$ and $xy$. For $x^2 + y^2$, $\nabla^2 u = 4$.
3. No. By the mean-value rule the hottest point of a steady plate lies on its edge, so no point inside passes \qty{40}{°C}.
4. The point $(a, a)$ sees the heater under the angle $\varphi = \arctan 2 = 1.10715$, so $T = \qty{20}{°C} + \qty{40}{K} \times 1.10715/\pi = \qty{34.097}{°C}$.
:::

::: answer chk:pde-conditions
1. One for the rod, two for the string (the shape and the velocity), and none for the steady plate.
2. A flux condition: no heat crosses the foam, so $\partial T/\partial x = 0$ there.
3. Infinitely many. The fluxes balance, so a steady state exists, but any constant can be added to it.
4. $k/h = \qty{0.72}{W/(m.K)}/\qty{8}{W/(m^2 K)} = \qty{0.090}{m} = \qty{9.0}{cm}$.
:::

::: answer chk:pde-spreading
1. The width grows as $\sqrt{t}$, so four times the time gives twice the width, \qty{3.3941}{mm}. The area stays, so the peak falls to half.
2. $d = \sqrt{2D/\omega} = \sqrt{2\times\qty{5e-7}{m^2/s}/\qty{1.99102e-7}{s^{-1}}} = \qty{2.2411}{m}$.
3. $e^{-z/d} = 1/3$ gives $z = d\ln 3 = \qty{3.2958}{m}$. The lag is $\ln 3 = 1.0986$ radians, that is \qty{63.864}{d}.
:::

::: answer chk:pde-grids
1. $(1.1^3 - 2 + 0.9^3)/0.01 = (1.331 - 2 + 0.729)/0.01 = 6$, exactly $u''(1)$. The error term has $u'''' = 0$.
2. The mean of the four neighbours, $(20 + 20 + 20 + 60)/4 = \qty{30}{°C}$.
3. $h^2/(2D) = (\qty{1e-3}{m})^2/(2\times\qty{1.16e-4}{m^2/s}) = \qty{4.3103e-3}{s}$, about \qty{4.3}{ms}.
:::

::: answer chk:pde-dye-lab
1. A Gaussian has $\ln A = \ln A_\mathrm{p} - z^2/(2\sigma^2)$, a straight line in $z^2$ with the slope $-1/(2\sigma^2)$.
2. The true time is two hours short, so $\sigma^2$ lies $2D\times\qty{2}{h} = \qty{2.860}{mm^2/h}\times\qty{2}{h} = \qty{5.72}{mm^2}$ below the line, about \qty{4}{\%} of the \qty{138}{mm^2} there.
3. Seen across the glass, the round wall acts as a lens and stretches the image sideways. Along the vertical through the centre the wall is straight, so the ruler and the cloud are at the same scale.
:::

## Exercises

::: answer exr:pde-predict-check
(a) $\sigma = \qty{1.8221}{cm}$, and the peak falls to $0.5488$ of its height. (b) The halves are centred at $x = \pm\qty{10}{cm}$, each half as high as the start, with the same width. (c) The rod gives shape 3 and the string shape 2. Both keep the area. (d) Shape 1 needs a flow that carries the heat along. Shape 4 would need heat to flow up the slope.
:::

::: solution exr:pde-predict-check
(a) By @eq:pde-width, $\sigma^2 = (\qty{1.0e-2}{m})^2 + 2\times\qty{1.16e-4}{m^2/s}\times\qty{1.0}{s} = \qty{3.32e-4}{m^2}$, so $\sigma = \qty{1.8221}{cm}$. The area of a Gaussian is $\sqrt{2\pi}\,\sigma$ times its peak, and the area stays, so the peak falls by $\sigma_0/\sigma = 0.5488$.

(b) With $u_1 = 0$, @eq:pde-dalembert gives two copies of the start, each of half the height, centred at $x = \pm ct = \pm\qty{100}{m/s}\times\qty{1.0e-3}{s} = \pm\qty{10}{cm}$.

(c) The rod keeps its bump in place, wider and lower: shape 3. The string splits it: shape 2. Both keep the area. On the rod the area counts the heat, which is conserved. On the string each half carries half the area, by @eq:pde-dalembert.

(d) Shape 1 keeps its form and moves, which the diffusion equation cannot do (@exr:pde-travelling-diffusion). It needs a flow, such as a stream of water that carries the dye. Shape 4 is narrower, but by @eq:pde-width the width only grows. It would need heat to flow from cold to hot, against @eq:pde-fick.
:::

::: answer exr:pde-scales
(a) \qty{0.0238}{s} for \qty{10}{\mu m}, \qty{2.38e4}{s} or \qty{6.6}{h} for \qty{1}{cm}, and \qty{2.38e8}{s} or 7.5 years for \qty{1}{m}. (c) Diffusion is fast only over small distances. (d) About \qty{4.1}{mm}.
:::

::: solution exr:pde-scales
(a) For \qty{10}{\mu m}, $t = (\qty{1e-5}{m})^2/(2\times\qty{2.1e-9}{m^2/s}) = \qty{0.0238}{s}$. For \qty{1}{cm}, the distance is $1000$ times larger, so the time is $10^6$ times longer, \qty{2.38e4}{s} or \qty{6.6}{h}. For \qty{1}{m}, it is \qty{2.38e8}{s}, about 7.5 years.

(b) On the solid line of @fig:pde-exr-scales, \qty{10}{\mu m} reads a little above \qty{1e-2}{s}. The line gives between an hour and a day for \qty{1}{cm}, and more than a year for \qty{1}{m}.

(c) Within a cell, oxygen arrives in a fraction of a second. Across a few millimetres it needs about an hour, far longer than a working cell can wait. A larger animal brings the oxygen close to each cell by a flow of blood, and diffusion covers only the last few micrometres.

(d) $L = \sqrt{2Dt} = \sqrt{2\times\qty{1.43e-7}{m^2/s}\times\qty{60}{s}} = \qty{4.1}{mm}$.
:::

::: answer exr:pde-spoon
(a) \qty{1250}{s}, about \qty{21}{min}. (b) $D = \qty{1.740e-4}{m^2/s}$, and \qty{28.7}{s}. (c) Silver is $43.5$ times faster.
:::

::: solution exr:pde-spoon
(a) Steel has $D = \qty{4.0e-6}{m^2/s}$, so $t = (\qty{0.10}{m})^2/(2\times\qty{4.0e-6}{m^2/s}) = \qty{1250}{s}$, about \qty{21}{min}. The air cools the handle on the way, so the far end stays warm, not hot.

(b) $D = \qty{429}{W/(m.K)}/(\qty{10490}{kg/m^3}\times\qty{235}{J/(kg.K)}) = \qty{1.740e-4}{m^2/s}$, and $t = (\qty{0.10}{m})^2/(2\times\qty{1.740e-4}{m^2/s}) = \qty{28.7}{s}$.

(c) The ratio of the times is the ratio of the diffusivities, $\qty{1.740e-4}{m^2/s}/\qty{4.0e-6}{m^2/s} = 43.5$. A silver spoon is hot at the top in half a minute. A handle of steel stays cool for the time of the cooking.
:::

::: answer exr:pde-gaussian-solves
(a) Both sides equal $u\,\bigl(x^2/(4D^2t^2) - 1/(2Dt)\bigr)D$. (b) The integral is $N$, and $\sigma^2 = 2Dt$. (c) The shifted function solves the same equation, and at $t = 0$ its width is $\sigma_0$. (d) $\qty{40}{K}\times\qty{2.0}{mm}/\qty{7.0993}{mm} = \qty{11.269}{K}$.
:::

::: solution exr:pde-gaussian-solves
(a) Write $u = N(4\pi Dt)^{-1/2}e^{-x^2/(4Dt)}$. Then
$$ \frac{\partial u}{\partial t} = u\left(-\frac{1}{2t} + \frac{x^2}{4Dt^2}\right) , \qquad \frac{\partial u}{\partial x} = -\frac{x}{2Dt}\,u , \qquad \frac{\partial^2 u}{\partial x^2} = u\left(\frac{x^2}{4D^2t^2} - \frac{1}{2Dt}\right) . $$
$D$ times the last equals the first, so @eq:pde-diffusion holds.

(b) With $x = \sqrt{4Dt}\,s$, the integral is $N\pi^{-1/2}\int e^{-s^2}\,\mathrm{d}s = N$. The function is a Gaussian $e^{-x^2/(2\sigma^2)}$ with $2\sigma^2 = 4Dt$, so $\sigma^2 = 2Dt$.

(c) The equation does not contain $t$ itself, so a shift in time gives a solution too. At $t = 0$ the shifted function has $\sigma^2 = 2Dt_0 = \sigma_0^2$. Later $\sigma^2 = \sigma_0^2 + 2Dt$, which is @eq:pde-width.

(d) The area is $\sqrt{2\pi}\times\qty{40}{K}\times\qty{2.0}{mm} = \qty{200.53}{K.mm}$, and it stays. At \qty{0.2}{s}, $\sigma^2 = \qty{4.0}{mm^2} + 2\times\qty{116}{mm^2/s}\times\qty{0.2}{s} = \qty{50.4}{mm^2}$, so $\sigma = \qty{7.0993}{mm}$. The peak is the area divided by $\sqrt{2\pi}\,\sigma$, that is $\qty{40}{K}\times\qty{2.0}{mm}/\qty{7.0993}{mm} = \qty{11.269}{K}$, the \qty{11.3}{K} of @fig:pde-profiles.
:::

::: answer exr:pde-travelling-diffusion
(a) $-vf' = Df''$. (b) $f = A + B\,e^{-vs/D}$. (c) A bump would need $f \to 0$ on both sides, which forces $A = B = 0$. (d) The profile changes by the factor $e$ over $D/v$, which is \qty{1.16}{cm} for copper.
:::

::: solution exr:pde-travelling-diffusion
(a) With $s = x - vt$, $\partial u/\partial t = -vf'(s)$ and $\partial^2 u/\partial x^2 = f''(s)$. So @eq:pde-diffusion reads $-vf' = Df''$, that is $Df'' + vf' = 0$.

(b) The equation is linear with constant coefficients. Try $f = e^{rs}$: $Dr^2 + vr = 0$, so $r = 0$ or $r = -v/D$. The general solution is $f = A + B\,e^{-vs/D}$.

(c) As $s \to +\infty$, $f \to A$, so a bump needs $A = 0$. As $s \to -\infty$, $e^{-vs/D}$ grows without bound, so it needs $B = 0$ too. Only $u = 0$ is left. Diffusion cannot carry a bump at a fixed speed, and the only shape that travels is an exponential wall, fed from behind.

(d) Over the length $D/v$ the exponential changes by the factor $e$. For heat in copper at \qty{1}{cm/s}, $D/v = \qty{1.16e-4}{m^2/s}/\qty{0.01}{m/s} = \qty{1.16}{cm}$. A slower front has a longer foot, because diffusion has more time to run ahead of it.
:::

::: answer exr:pde-pluck
(a) At \qty{0.025}{s} the rope is a trapezoid with a flat top, and at \qty{0.050}{s} two triangles that touch at $x = 0$. At \qty{0.10}{s} it is two separate triangles centred at $\pm\qty{0.80}{m}$. (b) The two halves overlap there, and their slopes cancel. (c) At $t = a/c = \qty{0.050}{s}$.
:::

::: solution exr:pde-pluck
(a) With $u_1 = 0$, @eq:pde-dalembert adds two triangles \qty{2.5}{cm} high, centred at $x = \pm ct$. At $t = a/(2c) = \qty{0.025}{s}$ they are centred at $\pm\qty{0.20}{m}$ and overlap. The sum is a trapezoid, flat at \qty{2.5}{cm} for $|x| < \qty{0.20}{m}$ and falling to $0$ at $|x| = \qty{0.60}{m}$. At $t = a/c = \qty{0.050}{s}$ they are centred at $\pm\qty{0.40}{m}$ and touch at $x = 0$. At $t = 2a/c = \qty{0.10}{s}$ they are centred at $\pm\qty{0.80}{m}$, each from $|x| = \qty{0.40}{m}$ to \qty{1.20}{m}, with a flat rope between them.

(b) For $|x| < a/2$ both $x - a/2$ and $x + a/2$ lie in $(-a, a)$, so
$$ u = \frac{h}{2}\left(1 - \frac{a/2 - x}{a}\right) + \frac{h}{2}\left(1 - \frac{a/2 + x}{a}\right) = \frac{h}{2} = \qty{2.5}{cm} . $$

(c) At the middle $u(0, t) = \tfrac{1}{2}\bigl[u_0(-ct) + u_0(ct)\bigr] = h(1 - ct/a)$, which falls in a straight line and reaches $0$ at $t = a/c = \qty{0.050}{s}$. It stays at $0$ after that.
:::

::: hint exr:pde-hammer
With $u_0 = 0$, only the integral in @eq:pde-dalembert is left. Use @fig:pde-exr-hammer: the integral is $v_0$ times the length of the part of the window $[x - ct, x + ct]$ that lies in $[-a, a]$. In (d), differentiate @eq:pde-dalembert in $t$ first.
:::

::: answer exr:pde-hammer
(a) $u(0, t) = v_0 t$ for $t < a/c = \qty{0.050}{ms}$, and $v_0 a/c = \qty{0.10}{mm}$ after that. (b) A plateau \qty{0.10}{mm} high for $|x| < \qty{0.19}{m}$, with straight ramps down to $0$ at $|x| = \qty{0.21}{m}$. (c) A raised plateau that widens at the speed $c$ on both sides. (d) It stays $2\mu a v_0$.
:::

::: solution exr:pde-hammer
(a) With $u_0 = 0$, $u(x, t) = (v_0/2c)\,\ell$, where $\ell$ is the length of the window $[x - ct, x + ct]$ inside $[-a, a]$. At $x = 0$ the window is $[-ct, ct]$. For $t < a/c = \qty{0.010}{m}/\qty{200}{m/s} = \qty{0.050}{ms}$ it lies inside, so $\ell = 2ct$ and $u = v_0 t$. After that $\ell = 2a$, so $u = v_0 a/c = \qty{2.0}{m/s}\times\qty{0.050e-3}{s} = \qty{0.10}{mm}$.

(b) At \qty{1.0}{ms}, $ct = \qty{0.20}{m}$. For $|x| < ct - a = \qty{0.19}{m}$ the window covers the whole stretch, so $u = \qty{0.10}{mm}$. For $\qty{0.19}{m} < x < \qty{0.21}{m}$ it covers $[x - ct, a]$, of the length $a + ct - x$, so $u$ falls in a straight line to $0$ at $x = ct + a = \qty{0.21}{m}$. The left side is the mirror image. Beyond $|x| = \qty{0.21}{m}$ the string has not moved yet.

(c) The pluck gave a shape, which splits into two halves that leave. The hammer gave a velocity, and the string is lifted by \qty{0.10}{mm} over a plateau whose edges run out at the speed $c$. Behind the edges the string is still, but it does not come back to $u = 0$. On a real string the fixed ends later send the edges back.

(d) Differentiate @eq:pde-dalembert in $t$: $\partial u/\partial t = \tfrac{1}{2}\bigl[u_1(x + ct) + u_1(x - ct)\bigr]$. Each term has the integral $\int u_1\,\mathrm{d}x = 2av_0$, so $\mu\int \partial u/\partial t\,\mathrm{d}x = 2\mu a v_0$ for every $t$. The blow gave the string this momentum, and no outside force on an endless string takes it away.
:::

::: answer exr:pde-helium
(a) $c = \qty{1007.4}{m/s}$. (b) By $2.935$, to \qty{1007.4}{Hz}. (c) The helium changes the resonances of the throat and mouth, not the rate of the vocal cords.
:::

::: solution exr:pde-helium
(a) $c = \sqrt{\gamma p_0/\rho_0} = \sqrt{(5/3)\times\qty{101325}{Pa}/\qty{0.1664}{kg/m^3}} = \qty{1007.4}{m/s}$.

(b) The note is $c/(2L)$, so it rises with $c$, by $\qty{1007.4}{m/s}/\qty{343.25}{m/s} = 2.935$. The pipe now sounds \qty{1007.4}{Hz}, about an octave and a half higher.

(c) The cords still set the pitch of the voice. The throat and mouth are pipes, and their resonances pick which overtones are loud. In helium these resonances rise by the factor $2.935$, so the voice keeps its pitch but sounds thin and high.
:::

::: answer exr:pde-laplace-test
(a), (b), (d) and (e) obey it. (c) fails, with $\nabla^2 u = 6x - 6y$.
:::

::: solution exr:pde-laplace-test
(a) All second derivatives of a linear function are zero. (b) $u_{xx} = 6x$ and $u_{yy} = -6x$, which cancel. It is the real part of $z^3$. (c) $u_{xx} = 6x - 6y$ and $u_{yy} = 0$, so $\nabla^2 u = 6x - 6y$, which is not zero off the line $y = x$. (d) $u_{xx} = e^x\cos y$ and $u_{yy} = -e^x\cos y$, which cancel. It is the real part of $e^z$. (e) $u_{xx} + u_{yy} + u_{zz} = 2 + 2 - 4 = 0$.
:::

::: answer exr:pde-heated-slab
(a) $T = \qty{20}{°C} + (p/2k)\,x(L - x)$. (b) $\qty{20}{°C} + pL^2/(8k) = \qty{36.071}{°C}$. (c) \qty{150}{W/m^2} out of each face, which adds to the $pL = \qty{300}{W}$ made under each square metre.
:::

::: solution exr:pde-heated-slab
(a) Integrate $T'' = -p/k$ twice: $T = -(p/2k)\,x^2 + Bx + C$. The face $x = 0$ at \qty{20}{°C} gives $C = \qty{20}{°C}$, and the face $x = L$ at \qty{20}{°C} gives $B = pL/2k$. So $T = \qty{20}{°C} + (p/2k)\,x(L - x)$.

(b) The peak is at $x = L/2$, where $T - \qty{20}{°C} = pL^2/(8k) = \qty{500}{W/m^3} \times (\qty{0.60}{m})^2/(8 \times \qty{1.4}{W/(m.K)}) = \qty{16.071}{K}$. So the middle is at \qty{36.071}{°C}.

(c) At $x = 0$ the slope is $pL/2k$, so the flux $-k\,T'$ is $pL/2 = \qty{150}{W/m^2}$, towards $-x$, out of the slab. At $x = L$ the same flux leaves towards $+x$. Together they carry \qty{300}{W/m^2}, and a column of the slab \qty{0.60}{m} long under each square metre makes $\qty{500}{W/m^3} \times \qty{0.60}{m^3} = \qty{300}{W}$. The heat balances, as a steady state must.
:::

::: answer exr:pde-mean-check
(a) The mean is $-3$, equal to $u(1, 2)$. (b) The mean is $5 + r^2$, against $u(1, 2) = 5$. (c) By $r^2 = (\nabla^2 u)\,r^2/4$, since $\nabla^2 u = 4$.
:::

::: solution exr:pde-mean-check
On the circle $x = 1 + r\cos\theta$ and $y = 2 + r\sin\theta$. The means of $\cos\theta$ and $\sin\theta$ are zero, and the means of $\cos^2\theta$ and $\sin^2\theta$ are $\tfrac{1}{2}$. So the mean of $x^2$ is $1 + r^2/2$, and the mean of $y^2$ is $4 + r^2/2$.

(a) The mean of $x^2 - y^2$ is $1 - 4 = -3$, for every $r$. This is $u(1, 2)$, as @eq:pde-mean-value says, since $x^2 - y^2$ is harmonic.

(b) The mean of $x^2 + y^2$ is $5 + r^2$, more than $u(1, 2) = 5$.

(c) The excess is $r^2$. Here $\nabla^2 u = 4$, so the excess is $(\nabla^2 u)\,r^2/4$. A function that curves up on average, like the bottom of a bowl, lies above its centre value on every circle.
:::

::: hint exr:pde-hot-spot
Follow the proof of @eq:pde-mean-value, but now $\iint \nabla^2 u\,\mathrm{d}A$ over the disc of radius $r$ is $-f\pi r^2$. Then integrate $M'(r)$ from $0$. In (b), $f = p/k$.
:::

::: answer exr:pde-hot-spot
(a) $M'(r) = -fr/2$, so $M(r) = u(x_0, y_0) - fr^2/4$. (b) $p = \qty{1.5e6}{W/m^3}$.
:::

::: solution exr:pde-hot-spot
(a) As in @sec:pde-laplace, $M'(r) = (1/2\pi r)\iint \nabla^2 u\,\mathrm{d}A$, the integral over the disc of radius $r$. With $\nabla^2 u = -f$ the integral is $-f\pi r^2$, so $M'(r) = -fr/2$. As $r \to 0$, $M$ tends to $u(x_0, y_0)$. Integrating gives $M(r) = u(x_0, y_0) - fr^2/4$. A source makes the centre stand above the mean around it, and with $f = 0$ the rule of @eq:pde-mean-value comes back.

(b) In a thin plate with insulated faces, the steady temperature obeys $\nabla^2 T = -p/k$ in the plane, so $f = p/k$. The centre stands $fr^2/4 = \qty{3}{K}$ above the mean, so
$$ p = \frac{4k \times \qty{3}{K}}{r^2} = \frac{4 \times \qty{50}{W/(m.K)} \times \qty{3}{K}}{(\qty{0.02}{m})^2} = \qty{1.5e6}{W/m^3} . $$
:::

::: answer exr:pde-count-conditions
(a) The wave equation, two initial conditions, a value $u = 0$ at each end. (b) The heat equation, one, a value of \qty{100}{°C} at one end and a zero flux at the other. (c) Laplace's equation, none, a mixed condition on each face. (d) Laplace's equation, none, values on every wall.
:::

::: solution exr:pde-count-conditions
(a) A string obeys the wave equation, of second order in time, so it needs its shape and its velocity at the start. The velocity is zero, since it is let go from rest. Fixed ends are value conditions. (b) The heat equation needs one profile at the start, room temperature everywhere. Boiling water holds its end at \qty{100}{°C}, a value condition, and foam stops the flux, a flux condition. (c) A steady wall obeys Laplace's equation and needs no initial condition. Each face exchanges heat with the air by @eq:pde-robin, a mixed condition. (d) A potential in a region with no charge obeys Laplace's equation. The walls fix its values, and @sec:pde-conditions shows that they fix the potential inside.
:::

::: answer exr:pde-wall-air
(b) $R = \qty{0.44278}{m^2 K/W}$ and $q = \qty{33.877}{W/m^2}$. The faces are at \qty{15.765}{°C} and \qty{6.3551}{°C}. (c) It is $0.63$ of \qty{54}{W/m^2}, because the two layers of air add their resistance.
:::

::: solution exr:pde-wall-air
(a) In the steady state the same flux $q$ crosses the inner air layer, the wall and the outer air layer. By @eq:pde-robin the room air sits $q/h_\mathrm{in}$ above the inner face. By @ex:pde-wall the inner face sits $qL/k$ above the outer face. The outer face sits $q/h_\mathrm{out}$ above the outside air. Adding the three drops gives $\qty{15}{K} = q\,(1/h_\mathrm{in} + L/k + 1/h_\mathrm{out}) = qR$.

(b) $R = 0.125 + 0.27778 + 0.04 = \qty{0.44278}{m^2 K/W}$, so $q = \qty{15}{K}/R = \qty{33.877}{W/m^2}$. The inner face is at $\qty{20}{°C} - q/h_\mathrm{in} = \qty{20}{°C} - \qty{4.2346}{K} = \qty{15.765}{°C}$. The outer face is at $\qty{5}{°C} + q/h_\mathrm{out} = \qty{5}{°C} + \qty{1.3551}{K} = \qty{6.3551}{°C}$. The drop across the wall is \qty{9.4103}{K}, and $qL/k$ gives the same.

(c) The ratio is $33.877/54 = 0.62735$. @ex:pde-wall fixed the faces at the air temperatures, as if $h$ were infinite. Real air takes part of the drop, so less is left across the brick. The tangents in @fig:pde-exr-wall-air reach the air at $k/h = \qty{9.0}{cm}$ and \qty{2.88}{cm} beyond the faces, as @sec:pde-conditions says.
:::

::: answer exr:pde-neumann
(a) The fluxes do not balance. (b) \qty{1.2346}{K/min}. (c) The heat in the plate, that is, its mean temperature at one moment.
:::

::: solution exr:pde-neumann
(a) A steady state needs $\oint \partial T/\partial n\,\mathrm{d}s = 0$, so the heat in must equal the heat out. Here \qty{1}{W} more enters than leaves, so the heat in the plate grows without end.

(b) The plate holds $\rho V = \qty{2700}{kg/m^3} \times \qty{2e-5}{m^3} = \qty{0.054}{kg}$, and its heat capacity is $C = \qty{0.054}{kg} \times \qty{900}{J/(kg.K)} = \qty{48.6}{J/K}$. The extra \qty{1}{W} raises the mean temperature at $\qty{1}{W}/\qty{48.6}{J/K} = \qty{0.020576}{K/s}$, which is \qty{1.2346}{K/min}.

(c) The steady states differ by constants, so one number fixes the choice: the temperature at one point, or the mean temperature. The heat in the plate stays constant once the fluxes balance, so its mean temperature at the start fixes the mean for all later times.
:::

::: hint exr:pde-backward-ripple
Backwards in time the mode $\sin(n\pi x/L)$ grows by $e^{n^2\pi^2 s}$. Set $0.001\,e^{100\pi^2 s} = e^{\pi^2 s}$ and take logarithms.
:::

::: answer exr:pde-backward-ripple
(a) $s = \ln 1000/(99\pi^2) = 0.0070697$. (b) \qty{5655.8}{s}, which is \qty{1.5710}{h}. (c) The ripple in the data is too small to measure, yet an hour back it is \qty{8.1}{\%} of the answer. Before two hours it outgrows the hump, so the answer cannot be trusted.
:::

::: solution exr:pde-backward-ripple
(a) Forward in time the mode $n$ decays as $e^{-n^2\pi^2 s}$, so backward it grows as $e^{n^2\pi^2 s}$. The main mode is $e^{\pi^2 s}$ and the ripple is $0.001\,e^{100\pi^2 s}$. They are equal when $e^{99\pi^2 s} = 1000$, that is at $s = \ln 1000/(99\pi^2) = 6.90776/977.091 = 0.0070697$.

(b) $t = sL^2/D = 0.0070697 \times (\qty{0.02}{m})^2/(\qty{5e-10}{m^2/s}) = \qty{5655.8}{s} = \qty{1.5710}{h}$.

(c) An hour back, at $s = 0.0045$, the ripple is already \qty{8.1}{\%} of the hump, 81 times its share now. Any noise of \qty{0.1}{\%} at $n = 10$ would do the same, and finer ripples grow faster still. The data of now cannot fix the profile of two hours ago, which is what an ill-posed problem means.
:::

::: answer exr:pde-daily-wave
(a) $d = \qty{0.24092}{m}$ from the swing and \qty{0.23873}{m} from the lag, so $D = \qty{2.110e-6}{m^2/s}$ and \qty{2.072e-6}{m^2/s}. (b) $d = \qty{0.05440}{m}$ and \qty{0.06366}{m}, so $D = \qty{1.076e-7}{m^2/s}$ and \qty{1.474e-7}{m^2/s}. (c) $\qty{4.2}{m}/\sqrt{365.25} = \qty{0.21976}{m}$. The layer from \qty{10}{cm} to \qty{20}{cm} agrees with it; the top layer conducts far less.
:::

::: solution exr:pde-daily-wave
The daily wave has $\omega = 2\pi/\qty{86400}{s} = \qty{7.2722e-5}{s^{-1}}$. Between two depths a distance $\Delta z$ apart, @eq:pde-thermal-wave gives the swing ratio $e^{\Delta z/d}$ and the lag $\Delta z/d$ radians, where one hour is $2\pi/24 = 0.26180$ radians.

(a) From \qty{10}{cm} to \qty{20}{cm} the swing falls by $1.045/0.69$, so $d = \qty{0.10}{m}/\ln(1.5145) = \qty{0.10}{m}/0.41508 = \qty{0.24092}{m}$. The lag is \qty{1.6}{h}, that is $0.41888$ radians, so $d = \qty{0.10}{m}/0.41888 = \qty{0.23873}{m}$. The two agree to \qty{1}{\%}. Then $D = \omega d^2/2 = \qty{2.110e-6}{m^2/s}$ and \qty{2.072e-6}{m^2/s}.

(b) From \qty{5}{cm} to \qty{10}{cm} the swing falls by $2.62/1.045$, so $d = \qty{0.05}{m}/0.91916 = \qty{0.05440}{m}$. The lag of \qty{3.0}{h} is $0.78540$ radians, so $d = \qty{0.05}{m}/0.78540 = \qty{0.06366}{m}$. Then $D = \qty{1.076e-7}{m^2/s}$ and \qty{1.474e-7}{m^2/s}, more than ten times smaller, and the two values differ by \qty{37}{\%}.

(c) The skin depth goes as $1/\sqrt{\omega}$, so the yearly $d$ predicts $\qty{4.2}{m}/\sqrt{365.25} = \qty{0.21976}{m}$ for the daily wave. The layer from \qty{10}{cm} to \qty{20}{cm} gives values about \qty{9}{\%} above it. The top few centimetres dry out in summer, and dry soil full of air conducts heat poorly, so $D$ there is small. The sun also heats the surface for only part of the day, so the wave near the top is no pure cosine.
:::

::: answer exr:pde-point-release
(b) $t^* = \qty{43.103}{s}$. (c) At \qty{1}{ms} the ratio is $e^{-21552}$, about $10^{-9360}$; at \qty{1}{s} it is $4.367\times10^{-10}$. The heat reaches \qty{10}{cm} at once only on paper.
:::

::: solution exr:pde-point-release
(a) At a fixed $x$, write $\ln G = -\tfrac{1}{2}\ln(4\pi Dt) - x^2/(4Dt)$. Its derivative in $t$ is $-1/(2t) + x^2/(4Dt^2)$, which is zero at $t^* = x^2/(2D)$. Before that time the exponential grows, and after it the factor $1/\sqrt{t}$ wins.

(b) $t^* = (\qty{0.10}{m})^2/(2\times\qty{1.16e-4}{m^2/s}) = \qty{43.103}{s}$.

(c) At the same time, the ratio of $G$ at $x$ to $G$ at the centre is $e^{-x^2/(4Dt)}$. At \qty{1}{ms} the exponent is $(\qty{0.10}{m})^2/(4\times\qty{1.16e-4}{m^2/s}\times\qty{1e-3}{s}) = 21552$, so the ratio is $10^{-9360}$. At \qty{1}{s} the exponent is $21.552$ and the ratio $4.367\times10^{-10}$. No thermometer sees a part in $10^{9}$ of the centre heat, so for any practical purpose the heat arrives over tens of seconds.
:::

::: answer exr:pde-cold-snap
(b) \qty{0.19826}{m}, \qty{0.52454}{m} and \qty{1.04909}{m}. (c) \qty{25.441}{d}. (d) The depth of a fixed temperature grows as $\sqrt{t}$.
:::

::: solution exr:pde-cold-snap
(a) At $z = 0$ the error function is $0$, so $T = \qty{-5}{°C}$ at the surface for every $t > 0$. For $t \to 0$ at a fixed $z > 0$, its argument goes to infinity and $\mathrm{erf} \to 1$, so $T \to \qty{5}{°C}$, the start. The error function of $z/(2\sqrt{Dt})$ is a sum of kernels by @eq:pde-superposition, as for the band of @sec:pde-spreading, so $T$ solves the heat equation.

(b) $T = 0$ asks for $\mathrm{erf}\bigl(z/(2\sqrt{Dt})\bigr) = 0.5$, so $z = 2\times0.476936\sqrt{Dt} = 0.953873\sqrt{Dt}$. A day is \qty{86400}{s}, so $\sqrt{Dt} = \qty{0.20785}{m}$ and $z = \qty{0.19826}{m}$. A week gives \qty{0.52454}{m}, and four weeks \qty{1.04909}{m}.

(c) $t = (\qty{1}{m}/0.953873)^2/D = \qty{2.1981e6}{s} = \qty{25.441}{d}$.

(d) The depth enters only as $z/\sqrt{Dt}$, so each temperature sits at a depth that grows as $\sqrt{t}$. Twice the depth needs four times the time, as for every spread by diffusion.
:::

::: answer exr:pde-pipe-depth
(a) $z = \pi d/2 = \qty{6.5973}{m}$, where the swing is \qty{2.349}{K}. (b) \qty{3.994}{°C}, on day 38 of the next year, early February. (c) Yes in the model, by \qty{4}{K}. The model leaves out cold spells, snow and a dry or frozen top layer.
:::

::: solution exr:pde-pipe-depth
(a) Three months are a quarter of the period, a lag of $\pi/2$ radians. With $z/d = \pi/2$, $z = \pi\times\qty{4.2}{m}/2 = \qty{6.5973}{m}$. The swing there is $\qty{11.3}{K}\times e^{-\pi/2} = \qty{11.3}{K}\times0.20788 = \qty{2.349}{K}$.

(b) At \qty{1}{m} the swing is $\qty{11.3}{K}\times e^{-1/4.2} = \qty{11.3}{K}\times0.78813 = \qty{8.906}{K}$, so the lowest temperature is $\qty{12.9}{°C} - \qty{8.906}{K} = \qty{3.994}{°C}$. The surface minimum comes half a year after day 207, on day $207 + 182.625 - 365.25 = 24.375$ of the next year. The lag at \qty{1}{m} is $(1/4.2)\times\qty{58.131}{d} = \qty{13.841}{d}$, so the minimum comes on day 38.216, early February.

(c) The model keeps the pipe \qty{4}{K} above freezing. The real ground follows the weather as well. A fortnight of hard frost sends a cold snap down on top of the yearly wave, as in @exr:pde-cold-snap. Snow insulates, and a frozen top layer changes $D$.
:::

::: answer exr:pde-quadratic-exact
(a) $2a$. (b) $6x$, exact. (c) $2h^2$ against $u'' = 0$; the error term gives $\tfrac{1}{12}h^2\times24 = 2h^2$, the whole error.
:::

::: solution exr:pde-quadratic-exact
(a) $u(x + h) + u(x - h) - 2u(x) = a\bigl((x + h)^2 + (x - h)^2 - 2x^2\bigr) + b\,(h - h) = 2ah^2$, so the second difference is $2a = u''$ for every $h$.

(b) For $u = x^3$, $(x + h)^3 + (x - h)^3 - 2x^3 = 6xh^2$, since the odd powers of $h$ cancel. The second difference is $6x = u''$. The cubic has $u'''' = 0$, so the error term of @eq:pde-second-difference is zero.

(c) For $u = x^4$ at $x = 0$, $(h^4 + h^4 - 0)/h^2 = 2h^2$, while $u''(0) = 0$. With $u'''' = 24$, the term $\tfrac{1}{12}h^2u''''$ is $2h^2$. The next terms of the series hold higher derivatives, which vanish for $x^4$, so this term is the whole error.
:::

::: answer exr:pde-jacobi-hand
(a) After one sweep the top row is $25, 25, 25$ and the rest $0$. After two the top row is $31.25, 37.5, 31.25$, the middle row $6.25$ each and the bottom row $0$. (b) $a = \qty{42.857}{°C}$, $b = \qty{52.679}{°C}$, $c = \qty{18.75}{°C}$, $d = \qty{25}{°C}$, $e = \qty{7.143}{°C}$ and $f = \qty{9.821}{°C}$. (c) Four turned copies add to a plate at \qty{100}{°C} all round.
:::

::: solution exr:pde-jacobi-hand
(a) A sweep replaces each inner value by the mean of its four old neighbours. In the first sweep only the top row has a neighbour at \qty{100}{°C}, so it becomes $100/4 = 25$. In the second, $a = (100 + 0 + 25 + 0)/4 = 31.25$ and $b = (100 + 25 + 25 + 0)/4 = 37.5$. In the middle row each point sees one $25$ above it, so $c = d = 6.25$, and the bottom row stays at $0$.

(b) The five-point rule at each kind of point gives
$$ 4a = 100 + b + c , \quad 4b = 100 + 2a + d , \quad 4c = a + d + e , $$
$$ 4d = b + 2c + f , \quad 4e = c + f , \quad 4f = d + 2e . $$
Eliminating step by step gives $a = 300/7 = 42.857$, $b = 52.679$, $c = 18.75$, $d = 25$, $e = 50/7 = 7.143$ and $f = 9.821$, all in \unit{°C}. Each value is the mean of its neighbours: for $d$, $(52.679 + 18.75 + 18.75 + 9.821)/4 = 25$.

(c) Turn the plate by a right angle three times and add the four problems, as in @sec:pde-grids. The sum has every edge at \qty{100}{°C}, so it is \qty{100}{°C} everywhere. The centre is the same point in all four, so each gives a quarter, \qty{25}{°C}.
:::

::: answer exr:pde-halve-cost
(a) For \qty{1}{mm}: \qty{0.125}{s}, 800 steps and 99 points. For \qty{0.5}{mm}: \qty{0.03125}{s}, 3200 steps and 199 points. (b) The work grows by $8.04$, about 8, and the error falls by 4. (c) 16 for a plate and 32 for a block.
:::

::: solution exr:pde-halve-cost
(a) By @eq:pde-stability the largest step is $h^2/(2D)$. For $h = \qty{1}{mm}$ it is $(\qty{1e-3}{m})^2/(\qty{8e-6}{m^2/s}) = \qty{0.125}{s}$, so \qty{100}{s} takes 800 steps on the 99 inner points of the rod. For $h = \qty{0.5}{mm}$ the step is a quarter, \qty{0.03125}{s}, and the run takes 3200 steps on 199 points.

(b) The work is the number of updates, $99\times800 = 79200$ against $199\times3200 = 636800$, a factor $8.04$. The error of the second difference goes as $h^2$, so it falls by 4. Each halving buys a factor 4 in accuracy for a factor 8 in work.

(c) In a plate the number of points grows by 4 and the steps by 4, a factor 16. In a block the points grow by 8, a factor 32. This cost is why methods that are stable for any step, such as that of Crank and Nicolson, are used on fine grids.
:::

::: hint exr:pde-stability-2d
For the checkerboard each of the four neighbours of P has the value $-u_\mathrm{P}$, so the bracket is $-8u_\mathrm{P}$.
:::

::: answer exr:pde-stability-2d
(a) $g = 1 - 8r$. (b) $|g| \le 1$ asks for $r \le 1/4$. (c) $\Delta t_\mathrm{max} = h^2/(4D) = \qty{1.7483}{s}$, half the step of the rod in @ex:pde-grid-step.
:::

::: solution exr:pde-stability-2d
(a) For $u_{ij} = (-1)^{i+j}$ each neighbour of P differs by one in $i$ or in $j$, so it has the opposite sign. The bracket is $-4u_\mathrm{P} - 4u_\mathrm{P} = -8u_\mathrm{P}$, and one step gives $u_\mathrm{P}^{n+1} = (1 - 8r)\,u_\mathrm{P}^n$. The checkerboard keeps its shape and is multiplied by $g = 1 - 8r$.

(b) The run stays bounded only if $|1 - 8r| \le 1$, that is $0 \le r \le 1/4$. Every other pattern on the grid has a factor between this one and $1$, as in one dimension, so the checkerboard sets the limit. In one dimension the zigzag gave $1 - 4r$ and the limit $1/2$. Each extra dimension adds two neighbours, so a block allows only $r \le 1/6$.

(c) $\Delta t_\mathrm{max} = h^2/(4D) = (\qty{1e-3}{m})^2/(4\times\qty{1.43e-7}{m^2/s}) = \qty{1.7483}{s}$. The rod of @ex:pde-grid-step allowed \qty{3.4965}{s}, twice as much.
:::

::: answer exr:pde-wave-cfl
(a) $c = 2Lf = \qty{427.20}{m/s}$. (b) $h = \qty{6.48}{mm}$ and $\Delta t_\mathrm{max} = \qty{1.51685e-5}{s}$, so 65926 steps each second. (c) 200 steps. (d) The wave step halves; the heat step falls by 4.
:::

::: solution exr:pde-wave-cfl
(a) The fundamental has the wavelength $2L$, so $c = 2Lf = 2\times\qty{0.648}{m}\times\qty{329.63}{Hz} = \qty{427.20}{m/s}$.

(b) $h = \qty{0.648}{m}/100 = \qty{6.48}{mm}$, and $c\,\Delta t \le h$ gives $\Delta t \le \qty{6.48e-3}{m}/\qty{427.20}{m/s} = \qty{1.51685e-5}{s}$. One second of sound takes 65926 steps.

(c) The period is $1/f = 2L/c = \qty{3.0337e-3}{s}$. In steps it is $(2L/c)/(h/c) = 2L/h = 200$, the time for the wave to cross the 100 cells and come back.

(d) The wave limit is $\Delta t \le h/c$, so halving $h$ halves the step and doubles the steps. The heat limit is $\Delta t \le h^2/(2D)$, which falls by 4. A fine grid costs more for diffusion than for waves, because diffusion across one small cell is fast.
:::

::: hint exr:pde-lab-edge
Write $s = \sigma^2$ and $r_\mathrm{e}^2 = 2s\ln(\sigma_*^2/s)$. Set the derivative in $s$ to zero.
:::

::: answer exr:pde-lab-edge
(a) $\sigma = \sigma_*/\sqrt{e} = \qty{18.196}{mm}$, and $r_\mathrm{e} = \sigma_*\sqrt{2/e} = \qty{25.733}{mm}$. (b) At $t = \qty{115.37}{h}$, about \qty{4.8}{d}. (c) When $\sigma = \sigma_*$, at \qty{314.3}{h}, about \qty{13.1}{d}.
:::

::: solution exr:pde-lab-edge
(a) The derivative of $2s\ln(\sigma_*^2/s)$ in $s$ is $2\ln(\sigma_*^2/s) - 2$, which is zero at $s = \sigma_*^2/e$. There $\sigma = \qty{30}{mm}/\sqrt{e} = \qty{18.196}{mm}$, and $r_\mathrm{e}^2 = 2\sigma_*^2/e$, so $r_\mathrm{e} = \qty{30}{mm}\times\sqrt{2/e} = \qty{25.733}{mm}$.

(b) $\sigma^2 = \qty{900}{mm^2}/e = \qty{331.09}{mm^2}$ is reached at $t = (331.09 - 1.14)/2.860 = \qty{115.37}{h}$, about \qty{4.8}{d}. This is the turn that the lab saw after about five days.

(c) The edge is at $r_\mathrm{e} = 0$ when $\sigma = \sigma_*$: the peak itself has fallen to the faint level. That is at $t = (900 - 1.14)/2.860 = \qty{314.3}{h}$, about \qty{13.1}{d}. The dye is all still in the glass, but too thin to see, so the cloud seems to vanish. The width from a fit of the profile has no such limit while the camera can read the absorbance.
:::
