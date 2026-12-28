---
title: Solutions
---

## Check yourself

::: answer chk:var-ready
1. $\sqrt{1 + (m + u)^2} \approx \sqrt{1 + m^2} + \dfrac{m}{\sqrt{1 + m^2}}\,u + \dfrac{1}{2(1 + m^2)^{3/2}}\,u^2$. For $m = 0.5$ the three numbers are $1.118$, $0.447$ and $0.358$.
2. $\int_0^1 x^2\eta'\,\mathrm{d}x = \bigl[x^2\eta\bigr]_0^1 - \int_0^1 2x\,\eta\,\mathrm{d}x$, and the bracket is zero because $\eta$ is zero at both ends. Since $\int_0^1 x\sin\pi x\,\mathrm{d}x = 1/\pi$, the value is $-2/\pi = -0.637$.
3. $\partial F/\partial y = \sqrt{1 + p^2} = 1.25$ and $\partial F/\partial p = yp/\sqrt{1 + p^2} = 2\times 0.75/1.25 = 1.2$.
4. $\mathrm{d}y/\sqrt{y^2 - 1} = \mathrm{d}x$ gives $\operatorname{arcosh} y = x + c$. For $y = \cosh x$, $y' = \sinh x = \sqrt{\cosh^2 x - 1}$.
5. $v = \sqrt{2g\times\qty{1.0}{m}} = \qty{4.43}{m/s}$, whatever the shape of the track.
:::

::: answer chk:var-functionals
1. $L[r] = \int\sqrt{r^2 + r'^2}\,\mathrm{d}\theta$, with $r' = \mathrm{d}r/\mathrm{d}\theta$.
2. Here $y = hx/X$ and $y' = h/X$, so $T = \sqrt{(X^2 + h^2)/(2ghX)}\int_0^X x^{-1/2}\,\mathrm{d}x = \sqrt{(X^2 + h^2)/(2ghX)}\times 2\sqrt{X} = \sqrt{2(X^2 + h^2)/(gh)}$. For $X = \qty{2.0}{m}$ and $h = \qty{1.0}{m}$ it gives \qty{1.01}{s}.
3. Every track in the race joins the same start and the same end, so the changed path must too. A change that moves the end would compare races to different finishes.
:::

::: answer chk:var-euler-lagrange
1. $2y - 2y'' = 0$, so $y'' = y$, with the solutions $y = A\cosh x + B\sinh x$.
2. $F$ holds no $x$, so @eq:var-first-integral-x applies: $y\sqrt{1 + y'^2} - yy'^2/\sqrt{1 + y'^2} = y/\sqrt{1 + y'^2} = C$.
3. $\partial^2F/\partial y'^2 = (2gy)^{-1/2}(1 + y'^2)^{-3/2}$. It is positive wherever $y > 0$, so Legendre's condition holds on every track below the start.
:::

::: answer chk:var-brachistochrone
1. $\mathrm{d}x/\mathrm{d}\phi = R(1 - \cos\phi)$ and $\mathrm{d}y/\mathrm{d}\phi = R\sin\phi$, so $y' = \sin\phi/(1 - \cos\phi)$ and $1 + y'^2 = 2(1 - \cos\phi)/(1 - \cos\phi)^2 = 2/(1 - \cos\phi)$. Then $y(1 + y'^2) = R(1 - \cos\phi)\times 2/(1 - \cos\phi) = 2R$.
2. $\pi\sqrt{\qty{1.0}{m}/\qty{9.81}{m/s^2}} = \qty{1.00}{s}$. The lowest point is $\pi R = \qty{3.14}{m}$ along and $2R = \qty{2.0}{m}$ down.
3. The drop stays straight down until the bead has all its speed, and has then made no way along at all; it needs \qty{2.0}{m} more. The cycloid turns along as soon as the bead is moving, and its way is \qty{2.45}{m} against \qty{3.0}{m}.
:::

::: answer chk:var-constraints
1. With $f = x^2 + y^2$ and $g = x + 2y$, $\nabla f = \lambda\nabla g$ gives $2x = \lambda$ and $2y = 2\lambda$. Then $\lambda/2 + 2\lambda = 5$, so $\lambda = 2$ and the point is $(1, 2)$, with $x^2 + y^2 = 5$. For the line $x + 2y = c$ the least value is $c^2/5$, whose rate of change at $c = 5$ is $2c/5 = 2 = \lambda$.
2. $Z' = \sinh(x/a)$, so $\sqrt{1 + Z'^2} = \cosh(x/a)$ and $Z/\sqrt{1 + Z'^2} = a$.
3. The constraint fixes one number, the length of the whole chain, not a value at each $x$. In the steps of @sec:var-constraints, $\lambda$ is fixed by the one change $\eta_2$, the same for the whole path.
:::

## The opening

::: answer exr:var-predict-check
(a) \qty{1.01}{s} and \qty{0.903}{s}. (b) $\theta_\mathrm{e} = 126.9^\circ$, the integral is $3.290$, and the time is \qty{0.830}{s}. (c) Circle, drop, ramp. The cycloid, \qty{0.806}{s}, beats all three.
:::

::: solution exr:var-predict-check
(a) The ramp is \qty{2.24}{m} long, with the acceleration $g\times 1/\sqrt 5 = \qty{4.39}{m/s^2}$, so $t = \sqrt{2\times 2.24/4.39}\ \unit{s} = \qty{1.01}{s}$. The drop takes $\sqrt{2\times\qty{1.0}{m}/g} = \qty{0.452}{s}$, and the bead then runs \qty{2.0}{m} at \qty{4.43}{m/s} in another \qty{0.452}{s}: in all \qty{0.903}{s}.

(b) From the centre, the bead is at $x = r(1 - \cos\theta)$, $y = r\sin\theta$, so a piece of the arc is $r\,\mathrm{d}\theta$ and the speed is $\sqrt{2gr\sin\theta}$. Their ratio is $\sqrt{r/2g}\,\mathrm{d}\theta/\sqrt{\sin\theta}$. The end has $x = \qty{2.0}{m}$, so $\cos\theta_\mathrm{e} = -0.6$ and $\theta_\mathrm{e} = 126.9^\circ = 2.214$ in radians; then $y = 1.25\times 0.8 = \qty{1.0}{m}$, as it should be. With $\theta = u^2$ the integrand $2u/\sqrt{\sin u^2}$ stays finite at the start, and the midpoint rule gives $3.290$. The time is $\sqrt{1.25/19.62}\times 3.290\ \unit{s} = 0.2524\times 3.290\ \unit{s} = \qty{0.830}{s}$.

(c) The circle, \qty{0.830}{s}, beats the drop, \qty{0.903}{s}, which beats the ramp, \qty{1.01}{s}. The cycloid of @ex:var-cycloid, \qty{0.806}{s}, comes first of all, as @fig:var-times shows.
:::

## Numbers from paths

::: answer exr:var-chords
(b) \qty{0.452}{s}. (c) The fastest chord ends where the smallest circle hanging from the point touches the line.
:::

::: hint exr:var-chords
The angle in a semicircle is a right angle. So the chord, the diameter and the line from the chord's end to the bottom make a right triangle.
:::

::: solution exr:var-chords
(a) The chord, the vertical diameter and the line from the end of the chord to the bottom point make a triangle with a right angle at the end of the chord. So the chord is $D\cos\alpha$ long. Along it the bead has the acceleration $g\cos\alpha$, and $\tfrac12 g\cos\alpha\,t^2 = D\cos\alpha$ gives $t = \sqrt{2D/g}$. The factor $\cos\alpha$ cancels.

(b) $\sqrt{2\times\qty{1.0}{m}/\qty{9.81}{m/s^2}} = \qty{0.452}{s}$, the time to fall the diameter.

(c) All chords to one circle take the same time, and a larger circle takes longer. Grow circles that hang from the point until one first touches the slanted line. The chord to the point where it touches is the fastest of all straight tracks to the line. The radius there is at a right angle to the line, so the chord is not, unless the line is level.
:::

::: answer exr:var-length-values
(a) $1.479$. (b) The chord is $\sqrt 2 = 1.414$, shorter by $0.065$. (c) \qty{0.639}{s}.
:::

::: solution exr:var-length-values
(a) $L = \int_0^1\sqrt{1 + 4x^2}\,\mathrm{d}x$. With $2x = \sinh u$ it becomes $\tfrac12\int\cosh^2u\,\mathrm{d}u$, and the result is $\bigl[\tfrac12 x\sqrt{1 + 4x^2} + \tfrac14\operatorname{arsinh}2x\bigr]_0^1 = 1.1180 + 0.3609 = 1.4789$.

(b) The chord is $\sqrt 2 = 1.4142$, so the parabola is longer by $0.065$, about $4.6$ percent.

(c) The result of @chk:var-functionals with $X = h = \qty{1.0}{m}$ gives $\sqrt{4/9.81}\ \unit{s} = \qty{0.639}{s}$.
:::

::: answer exr:var-trial-program
(a) $T = \int_0^{\sqrt 2} 2u\sqrt{(1 + y'^2)/(2gy)}\,\mathrm{d}u$, with $y$ and $y'$ taken at $x = u^2$. (c) $a = 0.52$, \qty{0.830}{s}, \qty{0.025}{s} or 3 percent slower than the cycloid.
:::

::: hint exr:var-trial-program
Near the start $y \approx (\tfrac12 + 2a)\,x$. With $x = u^2$, $\mathrm{d}x = 2u\,\mathrm{d}u$, and the factor $u$ cancels the $1/\sqrt{x} = 1/u$ of the integrand.
:::

::: solution exr:var-trial-program
(a) With $x = u^2$, $\mathrm{d}x = 2u\,\mathrm{d}u$, and $u$ runs from $0$ to $\sqrt 2$. Near the start $y \approx (\tfrac12 + 2a)u^2$, so $2u/\sqrt{2gy}$ tends to $2/\sqrt{2g(\tfrac12 + 2a)}$, a finite number. The integrand in $u$ has no infinity, and the midpoint rule converges as fast as for any smooth function.

(b) With $N = 600$ the program gives $1.0096$, $0.8625$, $0.8302$ and $0.8808$ in seconds for $a = 0$, $0.25$, $0.5$ and $1.0$; with $N = 1200$ the same to four figures.

(c) Stepping $a$ by $0.01$ gives the least time $0.8301$ at $a = 0.52$. The cycloid takes $0.8056$, so the best parabola is \qty{0.025}{s} slower, 3 percent. No parabola can start straight down, and that costs it.
:::

## The Euler-Lagrange equation

::: answer exr:var-el-sinh
(a) $y = \sinh x/\sinh 1$. (b) $1.313$. (c) $4/3 = 1.333$.
:::

::: solution exr:var-el-sinh
(a) The equation is $y'' = y$, with the solutions $A\cosh x + B\sinh x$. The end $y(0) = 0$ gives $A = 0$, and $y(1) = 1$ gives $B = 1/\sinh 1$.

(b) $y'^2 + y^2 = (\cosh^2x + \sinh^2x)/\sinh^21 = \cosh 2x/\sinh^21$, so $J = \sinh 2/(2\sinh^21) = \cosh 1/\sinh 1 = \coth 1 = 1.313$.

(c) $\int_0^1(1 + x^2)\,\mathrm{d}x = 4/3 = 1.333$, larger by $0.020$.

(d) $\partial^2F/\partial y'^2 = 2 > 0$, so Legendre's condition holds. In full, $J[y + \varepsilon\eta] = J[y] + 2\varepsilon\int(y'\eta' + y\eta)\,\mathrm{d}x + \varepsilon^2\int(\eta'^2 + \eta^2)\,\mathrm{d}x$. By parts the middle integral is $\int(y - y'')\eta\,\mathrm{d}x = 0$. The last is positive for every $\eta$ that is not zero, so every change makes $J$ larger.
:::

::: answer exr:var-can-helix
(b) \qty{15.5}{cm}. (c) \qty{18.1}{cm} and \qty{21.9}{cm}.
:::

::: solution exr:var-can-helix
(a) A step $\mathrm{d}\theta$ round the can moves the ant $R\,\mathrm{d}\theta$ sideways and $z'\,\mathrm{d}\theta$ up, so $L = \int_0^\pi\sqrt{R^2 + z'^2}\,\mathrm{d}\theta$. The integrand holds no $z$, so by the first shortcut of @sec:var-euler-lagrange $\partial F/\partial z' = z'/\sqrt{R^2 + z'^2}$ is constant, and so is $z'$. The height grows in step with the angle: a helix.

(b) $\sqrt{(\pi R)^2 + h^2} = \sqrt{10.37^2 + 11.5^2}\ \unit{cm} = \qty{15.5}{cm}$.

(c) Up and across the lid: $11.5 + 6.6 = \qty{18.1}{cm}$. Half round the rim and up: $10.37 + 11.5 = \qty{21.9}{cm}$.

(d) Laid flat, the half of the side that the ant crosses is a rectangle \qty{10.37}{cm} wide and \qty{11.5}{cm} tall. The helix is its diagonal, the straight line between the corners. Rolling the paper does not stretch it, so lengths on the can are lengths on the flat sheet.
:::

::: answer exr:var-polar-line
(c) The line at the distance $C$ from the origin, whose nearest point lies in the direction $\theta_0$.
:::

::: solution exr:var-polar-line
(a) $F - r'\,\partial F/\partial r' = \sqrt{r^2 + r'^2} - r'^2/\sqrt{r^2 + r'^2} = r^2/\sqrt{r^2 + r'^2} = C$.

(b) With $r = C\sec(\theta - \theta_0)$, $r' = C\sec(\theta - \theta_0)\tan(\theta - \theta_0)$, so $r^2 + r'^2 = C^2\sec^4(\theta - \theta_0)$ and $r^2/\sqrt{r^2 + r'^2} = C^2\sec^2/(C\sec^2) = C$.

(c) $r\cos(\theta - \theta_0) = C$ says that the part of the position along the direction $\theta_0$ is always $C$. That is a straight line at right angles to that direction, at the distance $C$ from the origin.
:::

::: answer exr:var-second-n2
(a) $3.53\,\varepsilon^2$, with $\varepsilon$ in metres. (b) Four times the one-hump value $0.883\,\varepsilon^2$.
:::

::: solution exr:var-second-n2
(a) Now $\eta' = \pi\cos\pi x$, and $\int_0^2\cos^2\pi x\,\mathrm{d}x = 1$. So $L(\varepsilon) - L(0) = \tfrac12\varepsilon^2\pi^2/1.25^{3/2} = 3.53\,\varepsilon^2$.

(b) The two humps have twice the slope for the same height, and the cost goes as the square of the slope, $\eta'^2$: four times as much.

(c) The bends with the least slope, one gentle hump over the whole track. For $\sin(n\pi x/2)$ the cost grows as $n^2$.
:::

::: answer exr:var-soap-film
(b) $a = \qty{3.73}{cm}$ and $a = \qty{1.76}{cm}$. (c) \qty{175.0}{cm^2} and \qty{180.2}{cm^2}. (d) \qty{157.1}{cm^2}, less than both. (e) The largest gap is $1.3255R$.
:::

::: hint exr:var-soap-film
The integrand $y\sqrt{1 + y'^2}$ is the one of the hanging chain with no multiplier. For (e), write $u = x_0/a$; then $x_0/R = u/\cosh u$, and you want its largest value.
:::

::: solution exr:var-soap-film
(a) A band of the film between $x$ and $x + \mathrm{d}x$ is a ring of radius $y$ and width $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$, so its area is $2\pi y\,\mathrm{d}s$. The integrand has no $x$, and @eq:var-first-integral-x gives $y/\sqrt{1 + y'^2} = a$, as for the chain: $y = a\cosh(x/a)$, a catenoid.

(b) The film must have the radius \qty{5.0}{cm} at $x = \pm\qty{3.0}{cm}$. The function $a\cosh(3/a)$ is large for small $a$ and for large $a$, with its least value $4.53$ at $a = 2.50$. It crosses $5$ twice, at $a = 1.759$ and $3.725$.

(c) $\pi\times 3.725\times(6 + 3.725\sinh 1.611)\ \unit{cm^2} = \qty{175.0}{cm^2}$ and $\pi\times 1.759\times(6 + 1.759\sinh 3.411)\ \unit{cm^2} = \qty{180.2}{cm^2}$.

(d) $2\pi\times 5^2\ \unit{cm^2} = \qty{157.1}{cm^2}$. Two flat films have less area than either catenoid. The wide catenoid is a minimum among nearby surfaces, so a film in that shape stays, but it is not the least area of all. The thin one is not even a local minimum: a film there would shrink at the waist and snap. A stationary surface need not be the least.

(e) With $u = x_0/a$ the end condition is $x_0/R = u/\cosh u$. Its largest value is where $\tanh u = 1/u$, at $u = 1.1997$, and is $0.6627$. So the gap $2x_0$ can be at most $1.3255R$. Pull the rings farther apart and the film breaks into two flat films.
:::

## The fastest slide

::: answer exr:var-cycloid-11
(a) $\phi = 2.412$, or $138.2^\circ$, and $R = \qty{0.573}{m}$. (b) \qty{0.583}{s} against \qty{0.639}{s}. (c) No; it meets the end $20.9^\circ$ below the level.
:::

::: solution exr:var-cycloid-11
(a) Now $(\phi - \sin\phi)/(1 - \cos\phi) = 1$, which is less than $\pi/2$, so $\phi < \pi$. Halving gives $\phi = 2.412$, and $R = \qty{1.0}{m}/(1 - \cos\phi) = \qty{0.573}{m}$.

(b) $t = 2.412\times\sqrt{0.573/9.81}\ \unit{s} = \qty{0.583}{s}$. The chord takes $\sqrt{2(1 + 1)/9.81}\ \unit{s} = \qty{0.639}{s}$, by @chk:var-functionals.

(c) Since $\phi < \pi$, the bead arrives before the lowest point, still going down. The slope there is $\sin\phi/(1 - \cos\phi) = \cot(\phi/2) = 0.382$, an angle of $20.9^\circ$.
:::

::: answer exr:var-climb
(a) \qty{0.084}{s}. (b) \qty{4.50}{m/s} and \qty{4.43}{m/s}. (c) After \qty{0.721}{s}.
:::

::: solution exr:var-climb
(a) By @eq:var-cycloid-time, $(3.508 - \pi)\times\sqrt{0.517/9.81}\ \unit{s} = 0.367\times 0.2296\ \unit{s} = \qty{0.084}{s}$.

(b) At the depth \qty{1.034}{m}, $\sqrt{2\times 9.81\times 1.034}\ \unit{m/s} = \qty{4.50}{m/s}$; at the end, \qty{1.0}{m} down, \qty{4.43}{m/s}. The bead barely slows on the short climb.

(c) By @eq:var-tautochrone the time to the lowest point is \qty{0.721}{s} from any start, also from \qty{0.90}{m}.
:::

::: answer exr:var-huygens-clock
(b) $R = \qty{0.248}{m}$ and $4R = \qty{0.994}{m}$. (c) About \qty{650}{s}, 11 minutes a day.
:::

::: solution exr:var-huygens-clock
(a) A swing goes from one end to the bottom, to the other end, and back the same way: four quarters, each $\pi\sqrt{R/g}$. So the period is $4\pi\sqrt{R/g} = 2\pi\sqrt{4R/g}$, the period of a simple pendulum of length $4R$ in small swings.

(b) $4\pi\sqrt{R/g} = \qty{2.0}{s}$ gives $R = g/4\pi^2 = \qty{0.248}{m}$, and $4R = \qty{0.994}{m}$, the length of the seconds pendulum.

(c) With $\theta_0 = 20^\circ = 0.349$ the period is longer by the factor $1 + 0.349^2/16 = 1.0076$. In a day of \qty{86400}{s} the clock counts only $86400/1.0076$ periods, so it loses $86400\times(1 - 1/1.0076) = \qty{653}{s}$, about 11 minutes. The cycloid clock keeps its rate whatever the swing.
:::

::: hint exr:var-huygens-clock
A full period is four times the time from an end of the swing to the bottom.
:::

## Constraints

::: answer exr:var-fence
(a) A square \qty{5}{m} on a side, \qty{25}{m^2}. (b) $\lambda = \qty{2.5}{m}$. (c) \qty{10}{m} along the wall and \qty{5}{m} out, \qty{50}{m^2}.
:::

::: solution exr:var-fence
(a) With $A = xy$ and $P = 2x + 2y = 20$, $\nabla A = \lambda\nabla P$ gives $y = 2\lambda$ and $x = 2\lambda$. So $x = y = \qty{5}{m}$ and $A = \qty{25}{m^2}$.

(b) $\lambda = \qty{2.5}{m}$. The best area for any $P$ is $P^2/16$, whose rate is $P/8 = \qty{2.5}{m^2}$ for each metre of fence at $P = \qty{20}{m}$. One more metre buys about \qty{2.5}{m^2}: $21^2/16 - 25 = 2.56$.

(c) With $x$ along the wall, $x + 2y = 20$. Then $y = \lambda$ and $x = 2\lambda$, so $4\lambda = 20$, $\lambda = 5$, $x = \qty{10}{m}$, $y = \qty{5}{m}$ and $A = \qty{50}{m^2}$. The pen is half of a square \qty{10}{m} on a side, the square of $40$ metres of fence cut by the wall.
:::

::: answer exr:var-power-line
(a) $a = \qty{1251}{m}$. (b) \qty{200.213}{m}. (c) \qty{4.0004}{m}, \qty{0.43}{mm} more.
:::

::: solution exr:var-power-line
(a) The sag is $a\cosh(100/a) - a = 4.0$ in metres. For a shallow line it is close to $100^2/2a$, which gives $a \approx \qty{1250}{m}$ to start; halving gives $a = \qty{1250.7}{m}$.

(b) $2a\sinh(100/a) = \qty{200.213}{m}$, \qty{21}{cm} more than the span.

(c) A parabola of that length sags \qty{4.0004}{m}, more by less than half a millimetre.

(d) Here $x/a$ is at most $0.08$. The catenary $a\cosh(x/a)$ differs from $a + x^2/2a$ by the term $x^4/24a^3$, about \qty{2}{mm} at the ends of the span, or one part in 2000 of the sag. For the chain of @ex:var-chain $x/a$ reaches $1.35$, and that term is not small.
:::

::: answer exr:var-short-chain
(a) $a = \qty{0.470}{m}$, the sag \qty{0.292}{m}. (b) \qty{0.296}{m}. (c) Smaller: \qty{4.0}{mm}, $1.4$ percent of the sag, against $1.9$ percent.
:::

::: solution exr:var-short-chain
(a) $2a\sinh(0.5/a) = 1.2$, or with $u = 0.5/a$, $\sinh u = 1.2u$. Halving gives $u = 1.065$, $a = \qty{0.470}{m}$ and the sag $a\cosh u - a = \qty{0.292}{m}$.

(b) The same halving for $z = kx^2$ gives $k = \qty{1.185}{m^{-1}}$ and the sag $k\times 0.5^2 = \qty{0.296}{m}$.

(c) The difference is \qty{4.0}{mm}, $1.4$ percent of the sag; for the chain of @ex:var-chain it was \qty{1.1}{cm}, $1.9$ percent. This chain is shallower, $u = 1.07$ against $1.35$, and the shallower a chain hangs, the nearer it is to a parabola.
:::

::: answer exr:var-loop-tension
(b) \qty{63}{cm}, a circle of radius \qty{10}{cm}.
:::

::: solution exr:var-loop-tension
(a) Cut the circle across a diameter. The film pulls each piece of the half outward with $2\gamma$ on each unit of length, and the parts of these pulls across the diameter add up to $2\gamma\times 2r$. The two cut ends of the thread hold the half back with $2T$. So $T = 2\gamma r$.

(b) $r = T/2\gamma = \qty{0.0050}{N}/\qty{0.050}{N/m} = \qty{0.10}{m}$, a loop of $2\pi r = \qty{63}{cm}$.

(c) A short piece $\mathrm{d}s$ of thread is pulled outward with $2\gamma\,\mathrm{d}s$. The tension at its two ends holds it, and the ends bend through $\mathrm{d}s/\rho$, where $\rho$ is the radius of curvature. The balance is $T/\rho = 2\gamma$. The film cannot pull along the thread, so $T$ is the same all round, and so is $\rho$: the loop can rest only as a circle.
:::
