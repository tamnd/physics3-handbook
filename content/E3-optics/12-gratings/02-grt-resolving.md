---
title: Dispersion and resolving power
---

A grating sends red light and yellow light in different directions. The two D lines of sodium, \qty{0.597}{nm} apart, leave in nearly the same direction, and each order has a width of its own. When does a grating show two lines rather than one? This section finds how fast the angle of an order changes with the wavelength, and how wide the order is. Their ratio gives the resolving power. Then it looks at the overlap of the orders and at grooves that send most of the light into one order.

## Angular dispersion

Keep the light coming in at the fixed angle $\theta_\mathrm{i}$, and change the wavelength by a small step $\mathrm{d}\lambda$. The order $m$ turns by a small angle $\mathrm{d}\theta$. Differentiate @eq:grt-equation: the left side changes by $d\cos\theta_m\,\mathrm{d}\theta$, and the right side by $m\,\mathrm{d}\lambda$. The ratio of the two steps is the **angular dispersion**,
$$ \frac{\mathrm{d}\theta_m}{\mathrm{d}\lambda} = \frac{m}{d\cos\theta_m} . $$ {#eq:grt-dispersion}
It grows with the order and with the number of lines per millimetre. It also grows towards grazing angles, where $\cos\theta_m$ is small. The order 0 has no dispersion at all.

Put $m/d = (\sin\theta_m - \sin\theta_\mathrm{i})/\lambda$ from @eq:grt-equation into @eq:grt-dispersion. The dispersion becomes $(\sin\theta_m - \sin\theta_\mathrm{i})/(\lambda\cos\theta_m)$. So two gratings used at the same two angles have the same dispersion, whatever their periods and orders. A coarse grating in a high order spreads the light as much as a fine grating in the first order.

A lens of focal length $f$ behind the grating brings each direction to its own place in its focal plane, as a camera does (@sec:fop-lens). A small turn $\mathrm{d}\theta$ moves the image by $f\,\mathrm{d}\theta$. So the colours spread across the focal plane at the rate $f\,\mathrm{d}\theta_m/\mathrm{d}\lambda$, in millimetres per nanometre.

::: example ex:grt-dispersion-na (The D lines on a grating of 600 lines per millimetre)
Light from a sodium lamp falls square onto a grating of 600 lines per millimetre. Find the angle of the D lines in the first order, the angular dispersion there, and the angle between D1 and D2. A lens of \qty{100}{mm} forms the spectrum. How far apart are the two lines in its focal plane?

*Estimate.* The order lies near $20^\circ$, where $\cos\theta$ is close to 1. So the dispersion is close to $1/d$, about $\qty{6e-4}{rad}$ per nanometre.

*Solution.* With $d = \qty{1666.7}{nm}$ and the mean wavelength \qty{589.29}{nm}, $\sin\theta_1 = 0.35357$, so $\theta_1 = 20.71^\circ$ and $\cos\theta_1 = 0.9354$. By @eq:grt-dispersion,
$$ \frac{\mathrm{d}\theta_1}{\mathrm{d}\lambda} = \frac{1}{\qty{1666.7}{nm} \times 0.9354} = \qty{6.41e-4}{rad/nm} , $$
which is $0.0368^\circ$ per nanometre. The D lines are \qty{0.597}{nm} apart, so they leave $\qty{3.83e-4}{rad}$ apart, or $0.022^\circ$. In the focal plane they lie $\qty{100}{mm} \times \qty{3.83e-4}{rad} = \qty{38}{\micro m}$ apart.

*Check.* The angles of the two lines from @eq:grt-equation, $20.697^\circ$ and $20.719^\circ$, differ by $0.022^\circ$.
:::

## The width of an order

Dispersion by itself does not split two lines, since each order has a width. Take the light square on, so that $\phi = 2\pi d\sin\theta/\lambda$. The order $m$ sits at $\phi = 2\pi m$, and the first zero beside it at $\phi = 2\pi m + 2\pi/N$ (@sec:grt-equation). So from the top of the order to its first zero, $\sin\theta$ grows by $\lambda/(Nd)$. A small change of angle $\Delta\theta$ changes $\sin\theta$ by $\cos\theta_m\,\Delta\theta$. The half width of the order is therefore
$$ \Delta\theta = \frac{\lambda}{Nd\cos\theta_m} = \frac{\lambda}{W\cos\theta_m} , $$ {#eq:grt-width}
where $W = Nd$ is the width of the lit part of the grating. The same result holds at any angle of incidence.

The product $W\cos\theta_m$ is the width of the grating as seen from the direction of the order. So an order is as narrow as the central band of a single slit of that width (@eq:dif-slit-zeros). A grating sends light into narrow beams for the reason that a wide slit makes a narrow pattern. In both, the light comes from a wide aperture.

The beam of the last example lights $W = \qty{2.0}{mm}$ of the grating, about 1200 lines. By @eq:grt-width, each D line then has the half width $\qty{3.15e-4}{rad}$. That is less than the angle of $\qty{3.83e-4}{rad}$ between the two lines, so the two orders do not merge.

## Resolving power

How close may two lines be? Take Rayleigh's rule of Chapter 10 (@sec:dif-circle). Two equal lines are resolved, at the limit, when the top of one falls on the first zero of the other [@rayleigh1879]. The smallest step $\delta\lambda$ that a grating resolves then turns the order by exactly its half width. The ratio $\lambda/\delta\lambda$ is the **chromatic resolving power** of the grating.

::: derivation der:grt-resolving (The resolving power of a grating)
Two lines $\delta\lambda$ apart leave in directions that differ by $(\mathrm{d}\theta_m/\mathrm{d}\lambda)\,\delta\lambda$. At the limit this equals the half width of @eq:grt-width:
$$ \frac{m}{d\cos\theta_m}\,\delta\lambda = \frac{\lambda}{Nd\cos\theta_m} . $$
The factor $d\cos\theta_m$ appears on both sides and cancels. What remains is $m\,\delta\lambda = \lambda/N$, so
$$ \mathcal{R} = \frac{\lambda}{\delta\lambda} = mN . $$ {#eq:grt-resolving}
:::

A1 found the same rule from the phase of the first zero (@eq:spc-resolving-power). The resolving power holds neither the period nor the angles: only the order and the number of lit lines count.

The rule can be read in a second way. In the direction of the order $m$, the path from the last lit slit is longer than from the first by $Nd(\sin\theta_m - \sin\theta_\mathrm{i}) = mN\lambda$. So $\mathcal{R}$ is the largest difference of path across the grating, counted in wavelengths. The light of the last slit arrives a time $\tau = mN\lambda/c$ after that of the first. In frequency, @eq:grt-resolving then reads $\delta\nu = 1/\tau$. The etalon of Chapter 9 obeys the same law, with the light delayed by its many trips between the mirrors (@sec:fpi-etalon).

The difference of path also sets a ceiling. It is $W(\sin\theta_m - \sin\theta_\mathrm{i})$, and each sine lies between $-1$ and 1. So
$$ \mathcal{R} \le \frac{2W}{\lambda} . $$ {#eq:grt-resolving-max}
A grating \qty{25}{mm} wide can resolve at most $\lambda/84\,800$ at \qty{589}{nm}, whatever its lines. For a grating of a given width used at given angles, more lines per millimetre do not help. What helps is a wider grating, or larger angles.

::: example ex:grt-sodium-r (The resolving power for the D lines)
Find the resolving power needed to split the D lines of sodium, at \qty{588.995}{nm} and \qty{589.592}{nm}. How wide a part of a grating of 600 lines per millimetre must the light fill in the first order? How wide a part of a DVD, with 1351 lines per millimetre?

*Estimate.* The lines differ by about a thousandth of their wavelength. So about a thousand lines must be lit in the first order.

*Solution.* The mean wavelength is \qty{589.29}{nm} and the step is \qty{0.597}{nm}. So
$$ \mathcal{R} = \frac{\qty{589.29}{nm}}{\qty{0.597}{nm}} = 987 . $$
By @eq:grt-resolving the first order needs about 987 lit lines. At 600 lines per millimetre these fill $987/\qty{600}{mm^{-1}} = \qty{1.65}{mm}$. On the DVD they fill $987/\qty{1351}{mm^{-1}} = \qty{0.73}{mm}$. In the second order half as many lines would do.

*Check.* The light of the last example fills \qty{2.0}{mm}, or 1200 lines. That is more than 987, as its two separate orders showed.
:::

@fig:grt-resolve shows the D lines in the first order through 500, 987 and 2000 lit lines. With 500 lines the two make one broad peak. With 987 lines the weaker line D1 shows only as a shoulder on the side of D2. The dip before it is 1 to 2 percent deep. That is why Rayleigh's rule is stated for two equal lines, whose dip falls to 0.81 of the tops. With 2000 lines the two lines stand apart, with a zero between them.

::: figure fig:grt-resolve {fig=e3-12-resolve width=1 interactive=grt-resolve}
The D lines of sodium in the first order, computed from @eq:grt-pattern, with D2 twice as bright as D1. (a) 500 lit lines: one peak. (b) 987 lit lines, the limit $\mathcal{R} = 987$: D1 shows as a shoulder, with a dip of 1 to 2 percent before it. (c) 2000 lit lines: two separate peaks. In the moving figure, change the number of lit lines, the order and the distance of the two lines, and find where the pair merges.
:::

So the grating of a DVD can split the D lines, if the light fills a millimetre of it and nothing else blurs the lines. The DVD spectroscope of A1 blurred them all the same. The cause lies in its slit and its camera, as @sec:grt-spectrometer shows.

This also answers the question of @fig:grt-predict. The card leaves half of the lines lit, so $\mathcal{R}$ falls by half. The peaks keep their places, since the angles of @eq:grt-equation do not depend on $N$. But each one becomes twice as wide, and if $\mathcal{R}$ drops below 987, the two merge into one. A grating of the same width with twice as many lines per millimetre doubles $N$. In the first order it also doubles $\sin\theta_m$, so @eq:grt-resolving-max allows the larger $\mathcal{R}$. You see the two peaks more than twice as far apart, since both $m/d$ and $1/\cos\theta_m$ grow. Each order gets only a little wider, by about a third for 600 against 1200 lines per millimetre.

## Free spectral range

By @eq:grt-equation, the angle of an order depends only on the product $m\lambda$. So the wavelength $\lambda$ in the order $m + 1$ leaves in the same direction as $\lambda(m + 1)/m$ in the order $m$. A detector at that angle receives both. Going from $\lambda$ upwards in the order $m$, the overlap starts at $\lambda(m + 1)/m$. The range of wavelengths free of overlap is the free spectral range of Chapter 9, here
$$ \Delta\lambda_\mathrm{FSR} = \frac{\lambda}{m} . $$ {#eq:grt-fsr}

@fig:grt-overlap shows the overlap. In the first order, light from \qty{400}{nm} to \qty{800}{nm} is free. The second order of \qty{400}{nm} starts where the first order of \qty{800}{nm} lies. A phone camera records little light beyond about \qty{700}{nm}, so its first order is free of overlap. A spectrometer that reads both blue and infrared light needs a colour filter that removes the shorter waves of the higher orders.

::: figure fig:grt-overlap {fig=e3-12-overlap width=0.9}
The wavelength that reaches each direction, for a grating of 600 lines per millimetre with the light square on. Each line is one order, $\lambda = d\sin\theta/m$. A detector at a fixed angle, the dashed vertical line, receives \qty{800}{nm} in the first order, \qty{400}{nm} in the second and \qty{267}{nm} in the third. The shaded band marks the light from 400 to \qty{700}{nm} that a phone camera records.
:::

Compare the grating with the etalon of Chapter 9. The etalon has a high order and a tiny free spectral range, \qty{0.035}{nm} for a gap of \qty{5}{mm}. A grating in the first order has a free spectral range of hundreds of nanometres, but a much smaller resolving power. The ratio of the free spectral range to the smallest step resolved is $(\lambda/m)/(\lambda/mN) = N$. For a grating the number of lit lines plays the part of the finesse. This is why the two instruments work together: the grating finds the rough wavelength, and the etalon then reads it finely.

## The blaze

A grating of thin slits or plain grooves sends most of its light into the order 0. That order carries no dispersion, so its light is wasted in a spectrometer. A **blazed grating** puts the light where it is useful. Its grooves have a sawtooth profile. Each groove is a small flat facet, tilted by the blaze angle $\theta_\mathrm{B}$ from the surface of the grating (@fig:grt-blaze).

Each facet is a small mirror about $d$ wide. Like a slit, it sends its light into an envelope, here centred on the direction of mirror reflection from the facet itself. The orders keep the angles of @eq:grt-equation, which depend only on $d$. The blaze moves the envelope onto one chosen order. The usual choice is the Littrow arrangement, where the facet faces the incoming beam and its mirror direction points straight back. Then $\theta_\mathrm{L} = \theta_\mathrm{B}$, and @eq:grt-littrow gives the blaze wavelength:
$$ 2d\sin\theta_\mathrm{B} = m\lambda_\mathrm{B} . $$ {#eq:grt-blaze}

At $\lambda_\mathrm{B}$ the envelope of one facet has its zeros exactly on all the other orders. So in this simple picture all of the light goes into the order $m$. At other wavelengths the share falls. In the first order it drops to one half at $0.69\lambda_\mathrm{B}$ and at $1.80\lambda_\mathrm{B}$ (@exr:grt-blaze-range). A grating of 1200 lines per millimetre blazed for \qty{500}{nm} in the first order has $\sin\theta_\mathrm{B} = \qty{500}{nm}/(2 \times \qty{833.3}{nm}) = 0.300$. Its facets are tilted by $17.5^\circ$, and it works well from about 350 to \qty{900}{nm}.

::: figure fig:grt-blaze {fig=e3-12-blaze width=1}
A blazed grating, a sketch not to scale. (a) The sawtooth grooves, each a facet tilted by $\theta_\mathrm{B}$. In the Littrow arrangement the light comes in along the normal of the facets, and the first order of $\lambda_\mathrm{B}$ goes straight back. (b) The share of the light in the orders $-1$, 0 and 1 against $\lambda/\lambda_\mathrm{B}$, in the simple picture of one facet as a mirror. At $\lambda_\mathrm{B}$ the order 1 takes all of it.
:::

::: check chk:grt-resolving
1. A grating of 1200 lines per millimetre is used in the first order at \qty{500}{nm}, with the light square on. Find the angular dispersion in degrees per nanometre.
2. A beam lights \qty{5.0}{mm} of a grating of 300 lines per millimetre. Find the resolving power in the first and the third orders.
3. A grating is used in the second order. Find its free spectral range at \qty{600}{nm}.
4. A grating of 600 lines per millimetre is blazed for \qty{1000}{nm} in the first order. For which wavelength is it blazed in the second order?
:::
