---
title: Solutions
---

## Check yourself

::: answer chk:grn-ready
1. The delta picks out $x = 2$, so the first integral is $2^2 + 1 = 5$. The point $x = 2$ lies outside $0 < x < 1$, so the second is $0$.
2. Right after the kick $x = 0$ and $\dot{x} = \qty{0.10}{N s}/\qty{0.50}{kg} = \qty{0.20}{m/s}$. Then $x = (0.20/20)\sin 20t = 0.010\sin 20t$ metres, with the largest swing \qty{1.0}{cm}.
3. $\partial^2(1/r)/\partial x^2 = (3x^2 - r^2)/r^5$, and the three such terms add up to $(3r^2 - 3r^2)/r^5 = 0$. At $r = 0$ the Laplacian is $-4\pi\,\delta^3(\mathbf{r})$: a point of weight $-4\pi$.
4. With $u_{tt} = 0$ the equation is $u'' = 0$, whose solutions are the straight lines $u = a + bx$.
5. $(1\cdot u')' - m^2u = 0$ is @eq:stl-form with $p = 1$, $q = m^2$ and no $\lambda$ term. $(\sinh mx)'' = m^2\sinh mx$, and $\bigl(\sinh m(L - x)\bigr)'' = m^2\sinh m(L - x)$, since the two minus signs of the chain rule cancel.
:::

::: answer chk:grn-string
1. $F = \qty{0.981}{N}$, so the middle goes down $FL/(4F_\mathrm{T}) = 0.981\times 1.20/24$ metres, \qty{49.1}{mm}. The slopes are $\qty{49.1}{mm}/\qty{0.60}{m} = 0.082$, still small.
2. Between the bags the cord carries no load. A piece with no load feels only the two pulls of the cord at its ends, and they balance only if they lie on one line.
3. The sag is $wL^2/(8F_\mathrm{T})$, so $w = 8F_\mathrm{T}d/L^2 = 8\times 6.0\times 0.0050/1.44 = \qty{0.167}{N/m}$, the weight of \qty{17}{g} on each metre.
:::

::: answer chk:grn-construction
1. $C = 1\cdot(L - x) - x\cdot(-1) = L$, at $x = 0$ and at $x = L$ and everywhere between. So $G = x_<(L - x_>)/L$, the tent of @eq:grn-string.
2. $p = kA$ is in \unit{W m/K}, $q = hP$ in \unit{W/(m K)}, and $G$ in \unit{K/W}, a rise in temperature for each watt of heat.
3. By reciprocity it is the same, \qty{8.37}{K}.
:::

::: answer chk:grn-causal
1. Before $t'$ the force is zero and the mass is at rest, and the only free motion that starts at rest is no motion. The condition is that the oscillator is at rest at the start.
2. The oscillator is the same at every moment, so moving the kick in time moves the ring by as much. The cord has its nails at fixed places, so moving the bag changes the tent.
3. Twice the end sag, $2\times\qty{500}{N}/\qty{2.0e4}{N/m} = \qty{5.0}{cm}$.
:::

::: answer chk:grn-poisson
1. Above the sheet the potential must solve $-\nabla^2\phi = \rho/\varepsilon_0$ with the real charge only. A charge added there would change the problem.
2. Within $\sqrt{3}\times\qty{1.0}{cm} = \qty{1.7}{cm}$.
3. The force goes as $1/z_0^2$, so it falls to a quarter, \qty{1.2e-9}{N}. The work goes as $1/z_0$, so it halves, to \qty{9.8e-15}{J}.
:::

## The opening

::: answer exr:grn-predict-check
(a) \qty{12.3}{mm}. (b) \qty{12.3}{mm}. (c) \qty{18.4}{mm} with the bag at A, \qty{24.5}{mm} with the bag at B. (d) Reciprocity, @eq:grn-reciprocity.
:::

::: solution exr:grn-predict-check
The weight is $F = \qty{0.4905}{N}$, and $F/F_\mathrm{T} = 0.08175$. (a) B at \qty{60}{cm} lies to the right of A, so $G = x'(L - x)/L = 0.30\times 0.60/1.20 = \qty{0.15}{m}$, and the dip is $0.08175\times\qty{0.15}{m} = \qty{12.3}{mm}$. (b) Now A lies to the left of the bag, so $G = x(L - x')/L = 0.30\times 0.60/1.20 = \qty{0.15}{m}$ again, and the dip is \qty{12.3}{mm}. (c) Under the bag at A, $G = 0.30\times 0.90/1.20 = \qty{0.225}{m}$, so \qty{18.4}{mm}. Under the bag at B, $G = 0.60\times 0.60/1.20 = \qty{0.30}{m}$, so \qty{24.5}{mm}. (d) The tent at A and the tent at B are different shapes. But $G(x, x')$ is the same when $x$ and $x'$ swap, since $x_<$ and $x_>$ do not change: that is reciprocity, @eq:grn-reciprocity.
:::

## The point load

::: answer exr:grn-two-bags
(a) \qty{30.7}{mm} under the bag at \qty{30}{cm}, \qty{36.8}{mm} at the middle, \qty{42.9}{mm} under the bag at \qty{90}{cm}. (b) $0.102$, $0.020$ and $-0.143$. (c) $\qty{0.613}{N} + \qty{0.858}{N} = \qty{1.472}{N}$, the two weights. (d) Yes, to about one per cent.
:::

::: solution exr:grn-two-bags
(a) The weights are \qty{0.4905}{N} and \qty{0.981}{N}. At \qty{30}{cm}: the first bag gives $0.4905\times 0.225/6.0 = \qty{18.4}{mm}$, and the second, with $G(0.30, 0.90) = 0.30\times 0.30/1.20 = \qty{0.075}{m}$, gives $0.981\times 0.075/6.0 = \qty{12.3}{mm}$; together \qty{30.7}{mm}. At the middle: $0.4905\times 0.15/6.0 + 0.981\times 0.15/6.0 = \qty{36.8}{mm}$. At \qty{90}{cm}: $0.4905\times 0.075/6.0 + 0.981\times 0.225/6.0 = \qty{42.9}{mm}$. (b) The pieces are straight, so the slopes are $30.7/300 = 0.102$, $(42.9 - 30.7)/600 = 0.020$ and $-42.9/300 = -0.143$. (c) At the left nail the cord pulls up with $6.0\times 0.102 = \qty{0.613}{N}$, at the right nail with $6.0\times 0.143 = \qty{0.858}{N}$. Their sum is $0.150\times 9.81 = \qty{1.472}{N}$. (d) The model takes the slope in place of the sine of the angle. For a slope of $0.143$ the two differ by about $0.143^2/2$, one per cent.
:::

::: answer exr:grn-slackline
(a) About \qty{2.6}{kN}. (b) $0.13$; the model is a fair guess, good to about one per cent. (c) \qty{2.2}{m} from either tree.
:::

::: solution exr:grn-slackline
(a) At the middle $d = FL/(4F_\mathrm{T})$, so $F_\mathrm{T} = FL/(4d) = \qty{687}{N}\times\qty{15}{m}/(4\times\qty{1.0}{m}) = \qty{2.6}{kN}$. (b) Each half drops \qty{1.0}{m} over \qty{7.5}{m}, a slope of $0.13$. The sine and the slope differ by less than one per cent, so the model is fair. (c) The dip under the walker is $(F/F_\mathrm{T})\,x'(L - x')/L$. Setting it to \qty{0.50}{m} gives $x'(L - x')/L = \qty{1.875}{m}$, so $x'^2 - 15x' + 28.1 = 0$ in metres, and $x' = \qty{2.2}{m}$.
:::

::: answer exr:grn-washing-line
(a) $u = \bigl[F\,G(x, 1.5) + w\int_{3.0}^{5.0}G(x, x')\,\mathrm{d}x'\bigr]/F_\mathrm{T}$, with $F = \qty{11.8}{N}$ and $w = \qty{9.81}{N/m}$. (b) \qty{9.2}{cm} and \qty{10.9}{cm}. (c) Straight from \qty{0}{m} to \qty{1.5}{m}, from \qty{1.5}{m} to \qty{3.0}{m} and from \qty{5.0}{m} to \qty{6.0}{m}; curved under the sheet. (d) At \qty{3.37}{m}, \qty{11.6}{cm} down.
:::

::: solution exr:grn-washing-line
(a) The towel is a point load $F = 1.2\times 9.81 = \qty{11.77}{N}$ and the sheet a load of $w = 2.0\times 9.81/2.0 = \qty{9.81}{N/m}$ from \qty{3.0}{m} to \qty{5.0}{m}. (b) Under the towel its own tent gives $11.77\times(1.5\times 4.5/6.0)/250 = \qty{5.30}{cm}$. The sheet lies to the right, where $G = x(L - x')/L$, so it gives $(9.81/250)\times 1.5\times\int_{3}^{5}(6 - x')\,\mathrm{d}x'/6 = 0.0392\times 1.5\times 4/6 = \qty{3.92}{cm}$; together \qty{9.22}{cm}. At \qty{4.0}{m} the towel gives $11.77\times(1.5\times 2.0/6.0)/250 = \qty{2.35}{cm}$. The sheet gives $(9.81/250)\bigl[(2/6)\int_3^4 x'\,\mathrm{d}x' + (4/6)\int_4^5(6 - x')\,\mathrm{d}x'\bigr] = 0.0392\times(1.167 + 1.0) = \qty{8.50}{cm}$; together \qty{10.86}{cm}. (c) Where there is no load, $u'' = 0$. Under the sheet $u'' = -w/F_\mathrm{T} = \qty{-0.0392}{m^{-1}}$, a parabola. (d) At \qty{3.0}{m} the dip is \qty{11.38}{cm}, and the straight piece from the towel still falls by $(11.38 - 9.22)/150 = 0.0144$ per unit length. Under the sheet the slope shrinks by $0.0392$ per metre, so it is zero after $0.0144/0.0392 = \qty{0.37}{m}$, at \qty{3.37}{m}. The line has gone down by another $0.0144^2/(2\times 0.0392) = \qty{0.26}{cm}$ there, so the lowest point is \qty{11.6}{cm} down.
:::

::: answer exr:grn-kink-check
(a) and (b) are shown in the solution. (c) $\int_0^L G\,\mathrm{d}x' = x(L - x)/2$, so $u = (w/F_\mathrm{T})\,x(L - x)/2$, which is @eq:grn-sag.
:::

::: solution exr:grn-kink-check
(a) At $x = 0$, $x_< = 0$; at $x = L$, $x_> = L$. In both cases $G = 0$. At $x = x'$ both forms give $x'(L - x')/L$. (b) For $x < x'$, $G = x(L - x')/L$ with the slope $(L - x')/L$. For $x > x'$, $G = x'(L - x)/L$ with the slope $-x'/L$. The drop is $(L - x')/L + x'/L = 1$. (c) For $x' < x$ the integrand is $x'(L - x)/L$, which gives $(L - x)x^2/(2L)$. For $x' > x$ it is $x(L - x')/L$, which gives $x(L - x)^2/(2L)$. The sum is $x(L - x)\bigl[x + (L - x)\bigr]/(2L) = x(L - x)/2$.
:::

## Building a Green's function

::: answer exr:grn-recipe-string
(a) $C = L$ and $G = x_<(L - x_>)/L$. (b) $C = 6L$, and the factor $6$ cancels. (c) $u = x(L - x)/2$.
:::

::: solution exr:grn-recipe-string
(a) With $p = 1$, $C = u_1'u_2 - u_1u_2' = (L - x) + x = L$, so $G = x_<(L - x_>)/L$. (b) Now $C = 2\cdot 3(L - x) - 2x\cdot(-3) = 6L$, and $u_1(x_<)\,u_2(x_>) = 6\,x_<(L - x_>)$. The quotient is the same. Scaling $u_1$ or $u_2$ scales $C$ by the same factor, so the recipe does not depend on how the two solutions are scaled. (c) $u = \int_0^L G(x, x')\,\mathrm{d}x' = x(L - x)/2$ by @exr:grn-kink-check. Then $u'' = -1$, so $-u'' = 1$, and $u$ is zero at both ends.
:::

::: answer exr:grn-wire-end
(a) \qty{17.0}{K} and \qty{0.76}{K}. (b) \qty{0.099}{W} into the near block, \qty{0.004}{W} into the far one. (c) \qty{0.097}{W}. (d) It lies \qty{25}{cm}, three and a half lengths $1/m$, from the heater.
:::

::: solution exr:grn-wire-end
(a) With $m = \qty{14.14}{m^{-1}}$ and $kA\,m\sinh mL = 3.1416\times 10^{-4}\times 14.14\times\sinh 4.243 = 0.1543$ in \unit{W/K}, the rise under the heater is $Q\sinh(0.707)\sinh(3.536)/0.1543 = \qty{17.0}{K}$, and at \qty{25}{cm} it is $Q\sinh(0.707)\sinh(0.707)/0.1543 = \qty{0.76}{K}$. (b) On the left $\theta = Q\sinh mx\,\sinh m(L - x')/(kA\,m\sinh mL)$, so $kA\,\theta'(0) = Q\sinh m(L - x')/\sinh mL = \qty{0.20}{W}\times 0.4928 = \qty{0.0986}{W}$. On the right in the same way $Q\sinh mx'/\sinh mL = \qty{0.0044}{W}$. (c) The rest, $0.20 - 0.0986 - 0.0044 = \qty{0.097}{W}$, leaves through the surface. (d) Along \qty{25}{cm} of wire the air takes almost all of the heat that sets out toward the far block: the temperature falls by about $e^{-mx}$, which is $e^{-3.5} = 0.03$.
:::

::: answer exr:grn-free-end
(a) The ring has no weight, so the pull of the cord on it can have no upward part. (b) $C = F_\mathrm{T}$, so $G = x_</F_\mathrm{T}$. (c) \qty{24.5}{mm} under the bag at \qty{30}{cm}, and the same at the ring; \qty{73.6}{mm} under the bag at \qty{90}{cm} and at the ring. (d) Yes: $\min(x, x')$ does not change when $x$ and $x'$ swap.
:::

::: solution exr:grn-free-end
(a) The ring feels the pull of the cord and the push of the pole, and nothing else that counts. The pole is smooth, so its push is level. The two forces balance only if the pull is level too, so $u'(L) = 0$. (b) $u_1 = x$ is zero at the nail, and $u_2 = 1$ has $u_2' = 0$ at the ring. Then $C = F_\mathrm{T}(1\cdot 1 - x\cdot 0) = F_\mathrm{T}$, and $G = x_<\cdot 1/F_\mathrm{T}$. The cord runs straight down to the bag with the slope $F/F_\mathrm{T}$, and then level to the ring: the nail carries all of the weight. (c) With $F/F_\mathrm{T} = 0.08175$, the dip under the bag at \qty{30}{cm} is $0.08175\times\qty{0.30}{m} = \qty{24.5}{mm}$, and the cord stays at that depth to the ring. At \qty{90}{cm} it is \qty{73.6}{mm}, three times as much: now the slope $0.082$ runs for three times the length. (d) The response at $x$ to a bag at $x'$ is $\min(x, x')/F_\mathrm{T}$, which is symmetric, as it must be: both functions in Green's identity meet $u = 0$ at the nail and $u' = 0$ at the ring.
:::

## A response that waits

::: answer exr:grn-causal-check
(a) $G = \Theta(t - t')\sin\omega_0(t - t')/(m\omega_0)$, with $\omega_0 = \sqrt{k/m}$. (b) It is @eq:grn-causal with $\gamma = 0$ and $\omega_\mathrm{d} = \omega_0$. (c) No; one of the two is zero.
:::

::: solution exr:grn-causal-check
(a) Before $t'$, $G = 0$. After it, $G = A\cos\omega_0(t - t') + B\sin\omega_0(t - t')$. Continuity at $t'$ gives $A = 0$. The jump $\dot{G}(t'^+) = 1/m$ gives $B\omega_0 = 1/m$. (b) With $\gamma = 0$ the factor $e^{-\gamma(t - t')}$ is $1$, and $\omega_\mathrm{d} = \omega_0$. (c) For $t > t'$, $G(t, t')$ is a sine, but $G(t', t)$ is the effect at the earlier time $t'$ of a kick at $t$, which is zero. Both conditions sit at the start, so the end values in @eq:stl-green do not cancel.
:::

::: answer exr:grn-ramp-period
(a) and (b) are shown in the solution. (c) \qty{7.06}{cm} for \qty{0.2}{s}, \qty{6.05}{cm} for half a period. (d) $\sin(\omega_0\tau/2) = \sin\pi = 0$.
:::

::: solution exr:grn-ramp-period
(a) A unit step of force gives $(1 - \cos\omega_0t)/k$ with no damper, and the ramp $F_0t/\tau$ is the running integral of steps of the size $F_0\,\mathrm{d}t'/\tau$. Adding them gives $(F_0/k\tau)(t - \sin\omega_0t/\omega_0)$ while the load grows. The ramp that stops at $\tau$ is that ramp minus the same ramp started at $\tau$. Their difference is the formula, valid for $t > \tau$. (b) $\sin\omega_0t - \sin\omega_0(t - \tau) = 2\cos\omega_0(t - \tau/2)\,\sin(\omega_0\tau/2)$, so the ring has the amplitude $(F_0/k)\cdot 2\lvert\sin(\omega_0\tau/2)\rvert/(\omega_0\tau)$. (c) With $\omega_0 = \qty{7.540}{s^{-1}}$ and $\tau = \qty{0.2}{s}$, $\omega_0\tau/2 = 0.754$ and the factor is $0.908$, so the deepest point is $\qty{3.70}{cm}\times 1.908 = \qty{7.06}{cm}$. For half a period, $\omega_0\tau/2 = \pi/2$ and the factor is $2/\pi = 0.637$, so \qty{6.05}{cm}. (d) For $\tau = 2\pi/\omega_0$, $\omega_0\tau/2 = \pi$, and the ring has no amplitude. Each small step starts a ring, and over one whole period the rings take every phase equally and cancel. It is the same cancellation as for the push of a whole period in @ex:dlt-square-push.
:::

::: answer exr:grn-laplace
(a) $H(s) = 1/\bigl(m((s + \gamma)^2 + \omega_\mathrm{d}^2)\bigr) = 1/\bigl(m(s^2 + 2\gamma s + \omega_0^2)\bigr)$. (b) $X = F_0H(s)/(\tau s^2)$. (c) Shown in the solution. (d) \qty{0.080}{s}.
:::

::: solution exr:grn-laplace
(a) The transform of $e^{-\gamma t}\sin\omega_\mathrm{d}t$ is $\omega_\mathrm{d}/\bigl((s + \gamma)^2 + \omega_\mathrm{d}^2\bigr)$, and $\omega_\mathrm{d}^2 + \gamma^2 = \omega_0^2$. Dividing by $m\omega_\mathrm{d}$ gives $H$. (b) The transform of $t$ is $1/s^2$, so $X = (F_0/\tau)H(s)/s^2$. (c) Near $s = 0$, $H = (1/k)\bigl(1 + 2\gamma s/\omega_0^2 + \dots\bigr)^{-1} \approx (1/k)(1 - 2\gamma s/\omega_0^2)$. So $X \approx (F_0/k\tau)\bigl(1/s^2 - (2\gamma/\omega_0^2)/s\bigr)$, whose inverse is $(F_0/k\tau)(t - 2\gamma/\omega_0^2)$. The terms dropped give damped rings, which die away. (d) $2\gamma/\omega_0^2 = 2\times 2.262/56.85 = \qty{0.080}{s}$. When the load stops growing, the corner is still a little short of the end sag and still moving down at the speed $F_0/(k\tau)$. The spring must stop that motion, and it does so past the end sag. The slower the ramp, the slower the corner moves and the smaller the overshoot, but some is left for any $\tau$.
:::

## The potential of any charge

::: answer exr:grn-ball-check
All three parts are shown in the solution.
:::

::: solution exr:grn-ball-check
(a) $\partial(1/r)/\partial x = -x/r^3$, since $\partial r/\partial x = x/r$. Then $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. With the same for $y$ and $z$ the sum is $(3r^2 - 3r^2)/r^5 = 0$. (b) A mirror keeps distances and undoes itself, so $\lvert\mathbf{r} - \mathbf{r}'^*\rvert = \lvert\mathbf{r}^* - \mathbf{r}'\rvert = \lvert\mathbf{r}' - \mathbf{r}^*\rvert$. Swapping $\mathbf{r}$ and $\mathbf{r}'$ therefore leaves both terms as they are. (c) On the sheet $\mathbf{r}^* = \mathbf{r}$, so $\lvert\mathbf{r} - \mathbf{r}'^*\rvert = \lvert\mathbf{r}^* - \mathbf{r}'\rvert = \lvert\mathbf{r} - \mathbf{r}'\rvert$, and the two terms cancel.
:::

::: answer exr:grn-surface-total
(a) $-q$. (b) Shown in the solution. (c) $\sqrt{99}\,z_0 = 9.95\,z_0$. (d) The flux through a large box round both falls to zero.
:::

::: solution exr:grn-surface-total
(a) A ring of radius $s$ and width $\mathrm{d}s$ has the area $2\pi s\,\mathrm{d}s$. So the total is $-q z_0\int_0^\infty s\,(s^2 + z_0^2)^{-3/2}\,\mathrm{d}s = -q z_0\bigl[-(s^2 + z_0^2)^{-1/2}\bigr]_0^\infty = -q z_0/z_0 = -q$. (b) The same integral up to $s$ gives $-q z_0\bigl(1/z_0 - 1/\sqrt{s^2 + z_0^2}\bigr)$, so the share is $1 - z_0/\sqrt{s^2 + z_0^2}$. (c) The share is $0.9$ when $\sqrt{s^2 + z_0^2} = 10\,z_0$, so $s = \sqrt{99}\,z_0$. (d) Below the sheet the field is zero. Above it, far away, the charge and its image look like two close opposite charges, whose field falls as $1/r^3$, faster than the area grows. So the flux out of a large box round the charge and the sheet tends to zero, and the charge inside, $q$ plus the charge on the sheet, is zero.
:::

::: answer exr:grn-corner
(a) Shown in the solution. (b) \qty{2.05e-5}{N}, along the diagonal toward the corner. (c) One sheet gives \qty{2.25e-5}{N}; the corner gives $0.91$ of that. (d) The angles $180°/n$ with $n$ whole, with $2n - 1$ images.
:::

::: hint exr:grn-corner
Place the images so that each sheet sees mirror pairs: $-q$ at $(-a, a)$ and at $(a, -a)$, and $+q$ at $(-a, -a)$. For (b), add the three forces as vectors: two pulls along the axes and one push along the diagonal. For (d), reflect the images again in each sheet and ask when the reflections close up into a finite set.
:::

::: solution exr:grn-corner
(a) On the sheet $x = 0$, the charge $q$ at $(a, a)$ and the image $-q$ at $(-a, a)$ are mirror points, and so are $-q$ at $(a, -a)$ and $+q$ at $(-a, -a)$. Each pair has the potential zero on the plane $x = 0$. The same pairing across $y = 0$ makes the potential zero there. In the corner, $x > 0$ and $y > 0$, there is only the real charge. (b) Write $K = q^2/(4\pi\varepsilon_0a^2) = \qty{8.99e-5}{N}$. Each $-q$ is at the distance $2a$ and pulls with $K/4$, one along $-x$, one along $-y$. The $+q$ is at $2\sqrt{2}\,a$ and pushes with $K/8$ along the diagonal, away from the corner, which gives $K/(8\sqrt{2}) = 0.0884\,K$ along each axis. Each part is then $(-0.25 + 0.0884)K = -0.1616\,K$, and the size is $\sqrt{2}\times 0.1616\,K = 0.2286\,K = \qty{2.05e-5}{N}$, toward the corner. (c) One sheet at the distance $a$ gives $K/4 = \qty{2.25e-5}{N}$. The corner pulls less, since the second sheet also pulls sideways and the third image pushes back. (d) The images are the reflections of $q$ in the two sheets, again and again. They close up into a finite set only when the angle fits a whole number of times into $180°$: $90°$ needs three images, $60°$ five. For $120°$ the reflected images would land inside the corner, where no extra charge may be.
:::
