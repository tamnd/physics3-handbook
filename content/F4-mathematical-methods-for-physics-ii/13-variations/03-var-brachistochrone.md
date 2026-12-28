---
title: The fastest slide
---

In June 1696 Johann Bernoulli put a problem to the mathematicians of Europe [@bernoulli1696]. Given two points, not one straight below the other, find the track on which a bead slides from the first to the second in the shortest time. Galileo had thought that an arc of a circle was fastest [@galileo1638]. Bernoulli said the answer was a curve well known to geometers, and that it was not the circle. This section finds that curve with the shortcut of @sec:var-euler-lagrange, times the bead on it, and meets a second gift of the same curve.

## The first integral of the time

The travel time @eq:var-time has $F = \sqrt{(1 + y'^2)/(2gy)}$. The factor $1/\sqrt{2g}$ multiplies every path's time by the same number, so it does not change which path is stationary, and we drop it. What is left holds no $x$, so the shortcut @eq:var-first-integral-x applies:

$$ F - y'\frac{\partial F}{\partial y'} = \sqrt{\frac{1 + y'^2}{y}} - \frac{y'^2}{\sqrt{y}\sqrt{1 + y'^2}} = \frac{1}{\sqrt{y}\sqrt{1 + y'^2}} = C . $$

Square it and name the constant $1/C^2 = 2R$:

$$ y\,(1 + y'^2) = 2R . $$ {#eq:var-brach-first}

The equation says how the best track must lean. Near the start $y$ is small, so $y'$ must be large: the track starts straight down. As the bead gets deeper the track levels off, and at the depth $2R$ it runs level, with $y' = 0$. The bead buys speed early, when it has none, and pays for it with a slightly longer way.

## The cycloid

Solve @eq:var-brach-first for the slope, $\mathrm{d}y/\mathrm{d}x = \sqrt{(2R - y)/y}$, and separate the variables: $\mathrm{d}x = \sqrt{y/(2R - y)}\,\mathrm{d}y$. The root suggests $y = 2R\sin^2(\phi/2) = R(1 - \cos\phi)$, for which $\sqrt{y/(2R - y)} = \tan(\phi/2)$ and $\mathrm{d}y = 2R\sin(\phi/2)\cos(\phi/2)\,\mathrm{d}\phi$. Then $\mathrm{d}x = 2R\sin^2(\phi/2)\,\mathrm{d}\phi = R(1 - \cos\phi)\,\mathrm{d}\phi$, and with $x = 0$ at the start

$$ x = R(\phi - \sin\phi) , \qquad y = R(1 - \cos\phi) . $$ {#eq:var-cycloid}

This is a cycloid. Roll a wheel of radius $R$ along the underside of the level line through the start, and watch a point on its rim that begins at the start (@fig:var-cycloid). When the wheel has turned by $\phi$, its centre has moved $R\phi$ along, and the point is $R\sin\phi$ behind the centre and $R\cos\phi$ above it. Its place is @eq:var-cycloid. The curve of fastest descent is the **brachistochrone**, from the Greek for shortest time, and it is a cycloid upside down.

::: figure fig:var-cycloid {fig=f4-13-cycloid width=1}
The cycloid as the track of a point on a wheel of radius $R$ that rolls along the underside of the level line through the start. The wheel is drawn at four turns, $\phi = 0.8$, $\pi/2$, $\pi$ and $4.5$ in radians, with the point on its rim (dot). The track starts straight down and runs level at the depth $2R$, where $\phi = \pi$.
:::

One cycloid passes through any end point. All cycloids from the start have the same shape and differ only in size, so the end fixes $R$ and the angle $\phi$ at which the bead arrives. Dividing the two parts of @eq:var-cycloid, $\phi$ must solve

$$ \frac{\phi - \sin\phi}{1 - \cos\phi} = \frac{x_\mathrm{end}}{y_\mathrm{end}} . $$ {#eq:var-cycloid-end}

The left side grows from $0$ to $\pi/2$ as $\phi$ goes from $0$ to $\pi$. An end farther along than $\pi/2$ times its depth lies beyond the lowest point, and the track must dip below the end and climb back to it.

## The time on the cycloid

On the cycloid a short piece of the track is $\mathrm{d}s = R\sqrt{(1 - \cos\phi)^2 + \sin^2\phi}\,\mathrm{d}\phi = 2R\sin(\phi/2)\,\mathrm{d}\phi$. The speed at the depth $y$ is $\sqrt{2gR(1 - \cos\phi)} = 2\sqrt{gR}\,\sin(\phi/2)$. Their ratio is $\mathrm{d}t = \sqrt{R/g}\,\mathrm{d}\phi$, the same for every piece, so the wheel turns at a steady rate as the bead slides, and

$$ t = \phi\sqrt{R/g} . $$ {#eq:var-cycloid-time}

The bead reaches the lowest point, $\phi = \pi$, after $\pi\sqrt{R/g}$.

::: example ex:var-cycloid (The cycloid through the same ends)
*Problem.* Find the cycloid from the start to the end of the opening, \qty{2.0}{m} along and \qty{1.0}{m} lower. Find the time of the bead on it and how far the track dips below the end.

*Estimate.* The best parabola of @sec:var-functionals took \qty{0.830}{s}. The best track of all should be a little faster.

*Solution.* By @eq:var-cycloid-end, $(\phi - \sin\phi)/(1 - \cos\phi) = 2.0$. At $\phi = \pi$ the left side is $1.57$, too small, so the end lies past the lowest point. Halving the interval between $\pi$ and $2\pi$ a few dozen times gives $\phi = 3.508$, or $201.0^\circ$. Then $R = \qty{1.0}{m}/(1 - \cos\phi) = \qty{0.517}{m}$. By @eq:var-cycloid-time the time is

$$ t = 3.508\times\sqrt{\frac{\qty{0.517}{m}}{\qty{9.81}{m/s^2}}} = \qty{0.806}{s} . $$

The lowest point is at the depth $2R = \qty{1.034}{m}$, at $x = \pi R = \qty{1.625}{m}$, so the track dips \qty{3.4}{cm} below the end. The bead gets there after $\pi\sqrt{R/g} = \qty{0.721}{s}$ and climbs the last \qty{3.4}{cm} in \qty{0.084}{s}. The track is $4R(1 - \cos(\phi/2)) = \qty{2.45}{m}$ long.

*Check.* The time is less than \qty{1.01}{s} on the ramp and \qty{0.830}{s} on the best parabola, as it must be. At the end the bead moves at $\sqrt{2g\times\qty{1.0}{m}} = \qty{4.43}{m/s}$, the same as on the ramp, since only the drop sets the speed. The unit of $\sqrt{\unit{m}/(\unit{m/s^2})}$ is the second.
:::

Galileo's circle is not far behind. The arc of the circle of @fig:var-predict takes \qty{0.830}{s}, and the drop with a level run \qty{0.903}{s} (@fig:var-times). The drop is steeper than the cycloid all the way down, and it still loses. Steep is good only while the bead is slow. The cycloid is not the steepest track at each point: it is the one that shares the drop best over the whole way.

::: figure fig:var-times {fig=f4-13-times width=1 interactive=var-race}
The four tracks from the start to the end of the opening and the times of a bead on them. (a) The ramp, \qty{1.010}{s}; the drop with a level run, \qty{0.903}{s}; the arc of a circle, \qty{0.830}{s}; the cycloid, \qty{0.806}{s}. (b) How far along each bead has come against the time. For the first \qty{0.3}{s} the bead on the ramp is ahead. The bead on the cycloid is deeper by then, and faster, and passes it. The bead on the drop makes no way along until \qty{0.45}{s}. In the moving figure, bend a track of your own and race it against the cycloid.
:::

## The tautochrone

Let the bead start from rest partway down the cycloid, at the angle $\phi_0$. Its speed is now $\sqrt{2g(y - y_0)} = \sqrt{2gR(\cos\phi_0 - \cos\phi)}$, and with $\cos\phi = 2\cos^2(\phi/2) - 1$ the time to the lowest point is

$$ t = \int_{\phi_0}^{\pi} \frac{2R\sin(\phi/2)\,\mathrm{d}\phi}{2\sqrt{gR}\,\sqrt{\cos^2(\phi_0/2) - \cos^2(\phi/2)}} . $$

Put $u = \cos(\phi/2)$, so that $\mathrm{d}u = -\tfrac12\sin(\phi/2)\,\mathrm{d}\phi$, and let $u_0 = \cos(\phi_0/2)$:

$$ t = 2\sqrt{\frac{R}{g}}\int_0^{u_0} \frac{\mathrm{d}u}{\sqrt{u_0^2 - u^2}} = 2\sqrt{\frac{R}{g}}\times\frac{\pi}{2} = \pi\sqrt{\frac{R}{g}} . $$ {#eq:var-tautochrone}

The start has dropped out. From any point of the cycloid the bead reaches the bottom in the same time, so the cycloid is also the *tautochrone*, the curve of equal time. A bead from higher up moves faster on its longer way, and the two effects cancel exactly. Huygens found this in 1659, long before Bernoulli's problem. He hung a pendulum between two curved cheeks that make its bob swing on a cycloid, so that its period stays the same for large and small swings [@huygens1986].

::: example ex:var-tautochrone (The same time from any start)
*Problem.* On the cycloid of @ex:var-cycloid, find the time to the lowest point for a bead let go from the start, from the depth \qty{0.52}{m} and from the depth \qty{0.78}{m}.

*Solution.* By @eq:var-tautochrone all three take $\pi\sqrt{\qty{0.517}{m}/\qty{9.81}{m/s^2}} = \qty{0.721}{s}$. The depth \qty{0.52}{m} is $\phi_0 = \pi/2$, and \qty{0.78}{m} is $\phi_0 = 2\pi/3$. A computer that adds up $\mathrm{d}s/v$ along the track from each start gives \qty{0.721}{s} three times.

*Check.* Near its lowest point the cycloid bends like a circle of radius $4R = \qty{2.07}{m}$. A bead on that circle swings like a pendulum of that length, and reaches the bottom in a quarter of its period, $\tfrac14\times 2\pi\sqrt{4R/g} = \pi\sqrt{R/g}$, the same. For the cycloid the rule holds for swings of any size, not only small ones.
:::

@fig:var-tautochrone shows the three beads. Measured along the track from the lowest point, each moves exactly as a mass on a spring, and the three arrive together.

::: figure fig:var-tautochrone {fig=f4-13-tautochrone width=1}
The tautochrone. (a) The cycloid of @ex:var-cycloid with beads let go together from the start and from the depths \qty{0.52}{m} and \qty{0.78}{m}, drawn when they are let go (hollow dots). The filled dots show them \qty{0.30}{s} later. (b) The distance $s$ of each bead from the lowest point, measured along the track, against the time. All three are cosines of one period, and they reach zero together at \qty{0.721}{s}.
:::

::: check chk:var-brachistochrone
1. Show that the cycloid @eq:var-cycloid satisfies @eq:var-brach-first. Use $y' = (\mathrm{d}y/\mathrm{d}\phi)/(\mathrm{d}x/\mathrm{d}\phi)$.
2. A cycloid has $R = \qty{1.0}{m}$. Find the time of a bead from the start to the lowest point, and how far along that point is.
3. At the start the cycloid runs straight down, as steep as a track can be. Why does that not make it lose to the drop of @fig:var-predict, which is also straight down at first?
:::
