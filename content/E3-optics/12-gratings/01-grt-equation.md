---
title: The grating equation
---

Two slits send their light into broad fringes, with as much dark as bright between them. A grating of thousands of slits sends nearly all of its light into a few narrow beams. Where do those beams go when the light falls at a slant, or when the grating is a mirror? This section adds the fields of many slits with phasors, finds the beams, and writes one rule for their directions.

## Many slits

A **diffraction grating** is a plate with many equal slits, lines or grooves, all parallel and a fixed distance $d$ apart. The distance $d$ is the period of the grating, and $1/d$ is its number of lines per millimetre. A grating of 600 lines per millimetre has $d = \qty{1.667}{\micro m}$, about three wavelengths of yellow light.

Let a plane wave of wavelength $\lambda$ fall straight onto $N$ slits of width $a$, and look far away in the direction $\theta$. M2 added the waves of $N$ sources in a line as a chain of arrows (@sec:itf-many-sum). Chapter 11 found the same sum as the transform of a row of spikes (@eq:fop-n-slits). Here the chain of phasors gives it by geometry, in a form that also shows where the zeros lie.

Each slit sends a field of the same size, and that of a slit one step further along is turned by the phase
$$ \phi = \frac{2\pi d\sin\theta}{\lambda} . $$ {#eq:grt-phase-step}
Take the field of one slit as a phasor of length 1. The $N$ phasors, head to tail, each turned by $\phi$ from the one before, make part of a regular polygon (@fig:grt-phasors).

::: derivation der:grt-polygon (The sum of $N$ phasors)
The corners of a regular polygon lie on a circle. Call its radius $\rho$. Each phasor is a side of the polygon, a chord of the circle seen from the centre under the angle $\phi$. A chord seen under the angle $\alpha$ has the length $2\rho\sin(\alpha/2)$. Each phasor has the length 1, so $1 = 2\rho\sin(\phi/2)$, and
$$ \rho = \frac{1}{2\sin(\phi/2)} . $$
The sum runs from the tail of the first phasor to the head of the last. It is the chord seen under the angle $N\phi$, so its length is $2\rho\,|\sin(N\phi/2)|$:
$$ |S| = \left|\frac{\sin(N\phi/2)}{\sin(\phi/2)}\right| . $$ {#eq:grt-sum}
:::

::: figure fig:grt-phasors {fig=e3-12-phasors width=1}
The phasors of six slits, head to tail, each turned by $\phi$ from the one before, with the sum drawn thick. (a) $\phi = 0$: the phasors lie on one line, and the sum has the length 6. (b) $\phi = 30^\circ$: the chain bends round a circle, and the sum shrinks to 3.86. (c) $\phi = 60^\circ$: the chain closes into a hexagon, and the sum is zero. (d) $\phi = 90^\circ$: the chain goes round one and a half times, and the sum has the length 1.41.
:::

At $\phi = 0$ the formula reads $0/0$, but the chain is straight and its length is $N$. Each slit is not a point. Its field carries the factor $\sin\beta/\beta$ of Chapter 10, with $\beta = \pi a\sin\theta/\lambda$ (@eq:dif-slit). The irradiance goes as the square of the field. Divide by its value straight ahead, and the pattern of the grating is
$$ I = I_0\left(\frac{\sin\beta}{\beta}\right)^2\left(\frac{\sin(N\phi/2)}{N\sin(\phi/2)}\right)^2 . $$ {#eq:grt-pattern}
The first factor is the envelope of one slit, and the second is the factor of the array. @fig:grt-n-slits draws it for 2, 5 and 20 slits.

The array factor shows three things. First, wherever $\phi$ is a whole number of turns, $\phi = 2\pi m$, the chain is straight again, and the factor is 1. These are the principal maxima. Their irradiance is $N^2$ times that of one slit, and they stay at the same angles for any $N$. Second, between two principal maxima the chain closes $N - 1$ times, so there are $N - 1$ zeros. The first lies at $\phi = 2\pi m + 2\pi/N$, where the chain makes one full turn. Third, between those zeros lie $N - 2$ weak tops. The highest of them has 0.048 of the principal maximum for 20 slits, and 0.047 for a large $N$.

::: figure fig:grt-n-slits {fig=e3-12-n-slits width=1 interactive=grt-slits}
The irradiance of @eq:grt-pattern against $\sin\theta$, in units of $\lambda/d$, for slits a quarter of a period wide, $a = d/4$. The envelope of one slit is dashed. (a) 2 slits. (b) 5 slits, with 4 zeros and 3 weak tops between two orders. (c) 20 slits: the orders are narrow, and the order $\pm 4$ is missing, on the first zero of the envelope. In the moving figure, add slits and change their width, and watch the orders sharpen and the missing orders move.
:::

## The grating equation

Light rarely meets a grating square on, so let the plane wave come in at the angle $\theta_\mathrm{i}$ to the normal (@fig:grt-oblique). Measure every angle from the normal. Count it positive when the light travels towards the side of increasing $x$, the direction across the lines.

::: derivation der:grt-equation (The grating equation)
The incoming wavefront reaches each slit later than the slit before it. The extra path is $d\sin\theta_\mathrm{i}$, so each slit starts its wave with the phase lag $2\pi d\sin\theta_\mathrm{i}/\lambda$. In the outgoing direction $\theta$, the path from each slit is shorter by $d\sin\theta$ than from the slit before it. The phase step between neighbouring slits is therefore
$$ \phi = \frac{2\pi d}{\lambda}\left(\sin\theta - \sin\theta_\mathrm{i}\right) . $$
For $\theta_\mathrm{i} = 0$ this is @eq:grt-phase-step. The principal maxima need $\phi = 2\pi m$, and so
$$ d\left(\sin\theta_m - \sin\theta_\mathrm{i}\right) = m\lambda , \qquad m = 0, \pm 1, \pm 2, \ldots $$ {#eq:grt-equation}
:::

This is the **grating equation**. The whole number $m$ labels the **diffraction order**, and $\theta_m$ is its direction. The order 0 goes straight on, at $\theta_0 = \theta_\mathrm{i}$, for every wavelength. Every other order sends each wavelength in its own direction, so white light leaves it as a spectrum.

::: figure fig:grt-oblique {fig=e3-12-oblique width=1}
The grating equation, not to scale. (a) A transmission grating with the period $d$. The wave comes in at $\theta_\mathrm{i}$ and leaves in the order $m$ at $\theta_m$. The two short paths, $d\sin\theta_\mathrm{i}$ and $d\sin\theta_m$, are the sides of the two small right triangles. (b) A reflection grating. The light leaves on the side it came from, and the order 0 is the mirror direction.
:::

Divide @eq:grt-equation by $\lambda$ and multiply by $2\pi$, and it reads in another way. The component of the wave vector along the grating, $k\sin\theta$, changes by a whole number of steps of $2\pi/d$. The rule asks only that the grating repeat itself after the distance $d$. So the angles of the orders depend only on the period. The shape of the slits or grooves decides only how bright each order is.

A real direction needs $|\sin\theta_m| \le 1$. So the orders that exist are those with
$$ -1 - \sin\theta_\mathrm{i} \le \frac{m\lambda}{d} \le 1 - \sin\theta_\mathrm{i} . $$
The orders are evenly spaced in $\sin\theta$, by the step $\lambda/d$, but not in angle. A slant moves the whole row of $\sin\theta_m$ by $\sin\theta_\mathrm{i}$, so orders disappear on one side and appear on the other.

::: example ex:grt-orders-600 (The orders of 600 lines per millimetre)
Red light of a helium-neon laser, \qty{632.8}{nm}, falls on a grating of 600 lines per millimetre. Find the directions of all the orders when the light falls square on, and when it falls at $\theta_\mathrm{i} = 30^\circ$.

*Estimate.* The step is $\lambda/d$, a little under 0.4. From $-1$ to 1 in $\sin\theta$ there is room for about five orders.

*Solution.* The period is $d = \qty{1666.7}{nm}$, so $\lambda/d = 0.37968$. Square on, @eq:grt-equation gives $\sin\theta_m = 0.37968\,m$:
$$ \theta_{\pm 1} = \pm 22.31^\circ , \qquad \theta_{\pm 2} = \pm 49.41^\circ . $$
For $m = 3$, $\sin\theta = 1.139$ is larger than 1, so there is no third order. With the order 0 there are five beams. At $\theta_\mathrm{i} = 30^\circ$, $\sin\theta_m = 0.5 + 0.37968\,m$. The order 1 leaves at $61.60^\circ$ and the order 0 at $30^\circ$. The orders $-1$, $-2$ and $-3$ leave at $6.91^\circ$, $-15.03^\circ$ and $-39.72^\circ$. The order 2 would need $\sin\theta = 1.259$, so it is gone.

*Check.* There are again five beams, but now three orders lie on the negative side and one on the positive side. The steps in $\sin\theta$ all equal 0.3797. But the angle from the order 0 to the order 1 is $31.60^\circ$, and to the order $-1$ it is $23.09^\circ$.
:::

@fig:grt-orders draws the beams of this example. The tilt of the grating does more than move the beams: it changes which orders exist at all.

::: figure fig:grt-orders {fig=e3-12-orders width=1}
The orders of a grating of 600 lines per millimetre in red light of \qty{632.8}{nm}, at their true angles, for @ex:grt-orders-600. (a) The light falls square on: the orders $-2$ to 2. (b) The light falls at $30^\circ$: the orders $-3$ to 1. Each ray meets a circle of radius 1, and a dotted line drops from there to a line along the grating. The marks on that line lie $\lambda/d$ apart, since the orders take equal steps in $\sin\theta$.
:::

## Missing orders

A principal maximum is bright only if the envelope of one slit lets light go that way. By @eq:grt-pattern the order $m$ lies at $\sin\theta = m\lambda/d$ for light that falls square on. There the envelope has $\beta = \pi m a/d$, and the order carries the share
$$ \frac{I_m}{I_0} = \left(\frac{\sin(\pi m a/d)}{\pi m a/d}\right)^2 $$ {#eq:grt-order-share}
of the order 0. Where $ma/d$ is a whole number, the order falls on a zero of the envelope and is missing.

For $a = d/4$, as in @fig:grt-n-slits, the orders 1, 2 and 3 carry 0.81, 0.41 and 0.090 of the order 0. The orders 4 and 8 are missing. For bars and gaps of equal width, $a = d/2$, every even order is missing, as Chapter 11 found with the convolution theorem (@sec:fop-convolution). A maker of gratings can thus shape the slits to choose which orders are bright. @sec:grt-resolving takes this further, with grooves tilted to send most of the light into one order.

## Reflection gratings

Most gratings in spectrometers reflect. Their grooves are cut or pressed into a surface coated with aluminium. A mirror works over a wider range of wavelengths than glass, from the ultraviolet to the infrared. And the light need not pass through any material. The tracks of a CD, pressed into plastic and coated with metal, make a reflection grating too (@sec:grt-cd-dvd).

The light now leaves on the side it came from, as in panel (b) of @fig:grt-oblique. The phase argument is unchanged if each angle is measured from the normal on the side where the light travels. An angle counts as positive when the light moves towards $+x$. So @eq:grt-equation holds for reflection as well. The order 0 has $\sin\theta_0 = \sin\theta_\mathrm{i}$: it keeps the component of its direction along the grating, which is the law of reflection. Books on spectrometers often write the rule as $m\lambda = d(\sin\alpha + \sin\beta)$. Their angle of incidence $\alpha$ is counted positive on the other side of the normal, so $\alpha = -\theta_\mathrm{i}$, and the two forms agree.

One arrangement of a reflection grating is common enough to have a name. In the Littrow arrangement the order $m$ goes straight back along the incoming beam, $\theta_m = -\theta_\mathrm{i}$. Then @eq:grt-equation gives
$$ 2d\sin\theta_\mathrm{L} = |m|\lambda , $$ {#eq:grt-littrow}
where $\theta_\mathrm{L}$ is the angle between the incoming beam and the normal. A grating at the end of a diode laser sends a chosen wavelength back into the laser in this way. Turning it by a few degrees tunes the laser.

::: check chk:grt-equation
1. A grating has 1000 lines per millimetre. Light of \qty{450}{nm} falls square on. Find the angles of all its orders.
2. Six slits give a principal maximum with the irradiance $36I_1$, where $I_1$ is that of one slit. How many zeros and weak tops lie between two principal maxima?
3. The light falls on a grating at $\theta_\mathrm{i} = 20^\circ$. In which direction does the order 0 leave, for a transmission grating and for a reflection grating?
4. Slits a third of a period wide, $a = d/3$, make a grating. Which orders are missing?
:::
