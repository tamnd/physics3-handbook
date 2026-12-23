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
