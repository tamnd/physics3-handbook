---
title: Swell and wakes
---

A [storm]{.idx key="storm!swell from"} far out at sea makes waves of many periods at once. Days later, long smooth waves reach a coast where the wind is calm. This is [swell]{.idx}. Surfers know that the first swell from a far storm has the longest period, and that the period gets shorter over the next days. A boat on a calm lake leaves a wake of a fixed shape, and the wake of a duck has the same angle as the wake of a ship. Both facts come from one property of deep water: the energy of the waves moves at half the speed of the crests. This section uses the deep-water relation $\omega^2 = gk$ of @sec:dsp-water. That section states the relation and does not derive it; Volume M5 (Fluid Mechanics) derives it from the flow of the water.

## The group velocity of deep-water waves {#sec:dsp-swell-speed}

In deep water $\omega = \sqrt{gk}$, with $g = \const{g}$. The phase velocity is $v_\mathrm{p} = \omega/k = g/\omega$. The group velocity is the derivative, as in @eq:dsp-gravity-group, written here with $\omega$:
$$ v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{g}{2\sqrt{gk}} = \frac{g}{2\omega} = \frac{v_\mathrm{p}}{2}. $$ {#eq:dsp-deep-group}
With $\omega = 2\pi/T$, both speeds grow in proportion to the period $T$:
$$ v_\mathrm{p} = \frac{gT}{2\pi}, \qquad v_\mathrm{g} = \frac{gT}{4\pi}. $$ {#eq:dsp-swell-vg}
For $T = \qty{10}{s}$, $\omega = \qty{0.628}{rad/s}$, $k = \omega^2/g = \qty{0.0402}{rad/m}$ and $\lambda = 2\pi/k = \qty{156}{m}$. The crests move at $v_\mathrm{p} = \qty{15.6}{m/s}$ and the energy at $v_\mathrm{g} = \qty{7.8}{m/s}$. A useful rule: in metres per second, $v_\mathrm{g}$ is about $0.8$ times the period in seconds. @fig:dsp-swell-speeds shows both lines.

::: figure fig:dsp-swell-speeds {fig=m2-10-swell-speeds width=0.9}
Deep water. Left: the phase velocity $v_\mathrm{p} = gT/(2\pi)$ and the group velocity $v_\mathrm{g} = gT/(4\pi)$ against the period $T$. Waves of long period are fast, and the energy always moves at half the speed of the crests. Right: the wavelength $\lambda = gT^2/(2\pi)$ grows as the square of the period.
:::

Water is deep for a wave when the depth is more than about half the wavelength (@sec:dsp-water). A swell of $\qty{20}{s}$ has $\lambda = \qty{625}{m}$, so it is in deep water over the open ocean, which is about $\qty{4}{km}$ deep. It feels the bottom only near the coast.

## A far storm sorts its waves {#sec:dsp-swell-sorting}

A storm blows for a day or so over a region of the ocean. Treat it as a point at the distance $D$ from a buoy, and as an event at the time $t_0$. The storm makes waves of all periods. Each period travels as a group at its own $v_\mathrm{g}$, so the period $T$ reaches the buoy at
$$ t - t_0 = \frac{D}{v_\mathrm{g}} = \frac{4\pi D}{gT}. $$ {#eq:dsp-swell-arrival}
Long periods arrive first. The storm sends out one mixed sea, and the ocean sorts it by period on the way, as a prism sorts white light by colour. @fig:dsp-swell-sorting shows the groups as straight lines in the plane of distance and time.

::: figure fig:dsp-swell-sorting {fig=m2-10-swell-sorting width=0.9}
Computed swell from a storm at the distance $0$ at the time $0$. Left: the groups of each period travel at their own $v_\mathrm{g}$, so their lines in the plane of distance $x$ and time $t$ fan out. A buoy at $D = \qty{3000}{km}$ sees the period $\qty{20}{s}$ after $\qty{53.4}{h}$ and $\qty{14}{s}$ after $\qty{76.2}{h}$. Right: the frequency at the buoy is a straight line in time from the time of the storm. The farther the storm, the smaller the slope.
:::

::: example ex:dsp-swell-arrival (Swell from a storm 3000 km away)
A storm at $D = \qty{3000}{km}$ from a coast makes waves of all periods. When do the waves of the period $\qty{20}{s}$ and of $\qty{14}{s}$ reach the coast? Take the path in deep water, and $g = \const{g}$.

*Estimate.* By the rule above, $v_\mathrm{g} \approx \qty{16}{m/s}$ for $\qty{20}{s}$, about $\qty{58}{km/h}$. That gives $3000/58 \approx 52$ hours, about two days.

*Solution.* By @eq:dsp-swell-vg,
<!-- phb:allow N002 the period in brackets is the argument of v_g, not a factor -->
$$ v_\mathrm{g}(\qty{20}{s}) = \frac{gT}{4\pi} = \qty{15.61}{m/s}, \qquad v_\mathrm{g}(\qty{14}{s}) = \qty{10.93}{m/s}. $$
By @eq:dsp-swell-arrival the travel times are
$$ t_{20} = \frac{\qty{3.0e6}{m}}{\qty{15.61}{m/s}} = \qty{1.922e5}{s} = \qty{53.4}{h}, \qquad t_{14} = \frac{\qty{3.0e6}{m}}{\qty{10.93}{m/s}} = \qty{2.745e5}{s} = \qty{76.2}{h}. $$

The swell of $\qty{20}{s}$ arrives $\qty{53.4}{h}$ after the storm, and the swell of $\qty{14}{s}$ arrives $\qty{22.9}{h}$ later, after $\qty{76.2}{h}$.

*Check.* The time is in proportion to $1/T$: $53.4 \times 20/14 = 76.3$, which agrees to the rounding. A coast that sees swell of $\qty{20}{s}$ on Monday morning can expect swell of $\qty{14}{s}$ early on Tuesday.
:::

At the buoy, use the frequency $f = 1/T$ in place of the period. Then the arrival time is a linear function of $f$, and so $f$ is a linear function of the time.

::: derivation der:dsp-swell-ridge (The frequency of the swell rises on a straight line)
Put $T = 1/f$ in @eq:dsp-swell-arrival: $t - t_0 = 4\pi D f/g$. Solve for $f$:
$$ f = \frac{g\,(t - t_0)}{4\pi D}. $$ {#eq:dsp-swell-ridge}
The frequency at the buoy rises on a straight line in time, with the slope $\dot{f} = \mathrm{d}f/\mathrm{d}t = g/(4\pi D)$. The line crosses $f = 0$ at the time $t_0$ of the storm. So a measured slope gives the distance, $D = g/(4\pi \dot{f})$, and the line gives the time of the storm.
:::

For $D = \qty{3000}{km}$ the slope is $g/(4\pi D) = \qty{2.60e-7}{Hz/s}$, or $\qty{0.0225}{Hz}$ per day. A storm twice as far gives half the slope. The buoy needs no weather map. It only needs a clock and a spectrum.

In 1963, [Munk]{.idx key="Munk, Walter H."}, [Miller]{.idx key="Miller, Gaylord R."}, [Snodgrass]{.idx key="Snodgrass, Frank E."} and [Barber]{.idx key="Barber, Norman F."} used this rule [@munk1963]. They recorded the swell at [San Clemente Island]{.idx}, off southern California, with a frequency resolution good enough to see the straight ridges. From the slopes and from the directions of the waves they traced the summer swell of California to winter storms of the Southern Hemisphere. Some of the storms were in the Indian Ocean, on the far side of the Earth.

## Swell at a real buoy {#sec:dsp-swell-buoy}

The buoy 46086 of the US [National Data Buoy Center]{.idx} floats in the San Clemente Basin, about $\qty{50}{km}$ from the island where Munk worked, over water $\qty{1862}{m}$ deep [@ndbc2026]. Every 30 minutes it measures the [spectral density]{.idx} of the waves, the energy of the waves per unit frequency, in 47 frequency bands. The data set `data/M2/ndbc-spectra` of this book keeps five days of these spectra, from 26 to 30 November 2024, and the mean direction from which the swell comes. @fig:dsp-buoy-spectrogram shows the spectra as a map of time and frequency.

::: figure fig:dsp-buoy-spectrogram {fig=m2-10-buoy-spectrogram width=0.95}
Measured wave spectra at buoy 46086, San Clemente Basin, California, from 26 November 2024, 00:00 UTC ($t = 0$) to the end of 30 November [@ndbc2026]. Each cell is the mean spectral density over one hour in one frequency band of the buoy; the darker the cell, the more energy. A ridge of swell appears near $\qty{0.05}{Hz}$ on 27 November and rises on a slant to about $\qty{0.07}{Hz}$. The dashed line is the fit of the ridge, and the dotted lines show the spread of the fit when the time window changes.
:::

The ridge is the frequency of the peak of each spectrum in the swell band, from $\qty{0.045}{Hz}$ to $\qty{0.080}{Hz}$. The bands of the buoy are $\qty{0.005}{Hz}$ wide there, so we take the mean frequency of the peak band and its two neighbours, weighted by the density. @fig:dsp-buoy-fit shows the ridge, one point each half hour.

::: example ex:dsp-swell-buoy (The distance to a storm from a buoy record)
Fit a straight line to the ridge of @fig:dsp-buoy-fit from $t = \qty{36}{h}$ to $t = \qty{102}{h}$ (12:00 UTC on 27 November to 06:00 UTC on 30 November), and find the distance $D$ to the storm and the time $t_0$ of the storm.

*Estimate.* The ridge climbs from about $\qty{0.052}{Hz}$ at $t = \qty{36}{h}$ to about $\qty{0.070}{Hz}$ at $t = \qty{102}{h}$: $\qty{0.018}{Hz}$ in 2.75 days, about $\qty{0.0065}{Hz}$ per day. That is $0.0065/0.0225 \approx 0.29$ of the slope for $\qty{3000}{km}$, so the storm is about $3000/0.29 \approx 10000$ km away.

*Solution.* The [least squares]{.idx key="least squares fit"} fit to the 132 points gives the slope $\dot{f} = \qty{7.81e-8}{Hz/s}$: the frequency rises by $\qty{0.0067}{Hz}$ each day. By @eq:dsp-swell-ridge,
$$ D = \frac{g}{4\pi \dot{f}} = \frac{\const{g}}{4\pi \times \qty{7.81e-8}{Hz/s}} = \qty{1.00e7}{m}. $$
The scatter of the points about the line gives a standard uncertainty of only $\qty{200}{km}$. But the points are not independent, and the result depends on where the window starts and ends. With the start from $\qty{30}{h}$ to $\qty{42}{h}$ and the end from $\qty{90}{h}$ to $\qty{108}{h}$, the 20 fits give $D$ from $\qty{9200}{km}$ to $\qty{10600}{km}$. The line crosses $f = 0$ at $t_0 = \qty{-149}{h}$, and the 20 fits put $t_0$ between $\qty{-163}{h}$ and $\qty{-133}{h}$.

The storm was $D = \qty{10000(700)}{km}$ from the buoy, and it made the swell on about 19 November 2024, give or take most of a day.

*Check.* At $D = \qty{10000}{km}$, the swell of $\qty{20}{s}$ needs $D/v_\mathrm{g} = \qty{1.0e7}{m}/(\qty{15.61}{m/s}) = \qty{178}{h}$, a little over a week. The fitted line reaches $\qty{0.05}{Hz}$ at $t = \qty{29}{h}$, which is $\qty{178}{h}$ after $t_0$.
:::

::: figure fig:dsp-buoy-fit {fig=m2-10-buoy-fit width=0.95}
Left: the ridge frequency of the swell at buoy 46086, one point each 30 minutes, with $t = 0$ at 26 November 2024, 00:00 UTC. The full points lie in the fit window, between the dashed lines, and the line is the least squares fit, with the slope $\dot{f} = \qty{0.0067}{Hz}$ per day. Right: the distance $D = g/(4\pi \dot{f})$ from fits on 20 windows, against the end of the window. The band shows the range from $\qty{9200}{km}$ to $\qty{10600}{km}$; the coloured point is the fit on the left.
:::

The directions in the same data set show that the swell came from about $186^\circ$, close to due south. So the storm was some $\qty{10000}{km}$ to the south, deep in the South Pacific, in the southern spring. This is the kind of source that Munk found from the same coast. We did not check a weather map of November 2024, so we do not name the storm or its exact place.

The model has limits. A real storm covers hundreds of kilometres and blows for a day or more, so the waves leave from a region and over a time, and the ridge has a width. Near the end of the record the swell is weak, and the sea of the local wind starts to cover it. The slope of the ridge still gives the distance to about 7 percent, from five days of a buoy that only measures the up and down motion of the sea and its direction.

## The Kelvin wake {#sec:dsp-kelvin}

A boat moves at the steady speed $U$ over deep water. Seen from the boat, the wake does not change: it is a fixed pattern that travels with the boat. @fig:dsp-kelvin-wake shows it. This is the [Kelvin wake]{.idx}, after [William Thomson]{.idx key="Thomson, William"}, Lord Kelvin, who found its shape in 1887 [@kelvin1887].

For a wave to keep its place in the pattern, its crests must keep pace with the boat. Take a plane wave whose crests move at the angle $\theta$ to the track of the boat. The boat moves along the track at $U$, and the part of its velocity at right angles to the crests is $U\cos\theta$. So the crests keep pace if
$$ v_\mathrm{p} = U\cos\theta. $$ {#eq:dsp-kelvin-pace}
The waves straight behind the boat, with $\theta = 0$, have $v_\mathrm{p} = U$; by @eq:dsp-swell-vg their wavelength is $\lambda = 2\pi U^2/g$. These are the transverse waves, with crests across the track. At $\qty{5}{m/s}$ they are $\qty{16.0}{m}$ apart; at $\qty{10}{m/s}$, $\qty{64.0}{m}$ apart. The waves at larger $\theta$ are shorter and slower.

The energy of each wave moves at $v_\mathrm{g} = v_\mathrm{p}/2$, by @eq:dsp-deep-group. So the waves fill only a wedge behind the boat, and @fig:dsp-kelvin-construction finds its angle.

::: derivation der:dsp-kelvin-angle (The half-angle of the Kelvin wake)
<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
Let the boat be at the point $O$ at the time $0$ and at $B$ at the time $t$, so $OB = Ut$. Take the wave made at $O$ whose crests move at the angle $\theta$ to the track.

<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
*Step 1: where the crest is.* By @eq:dsp-kelvin-pace the crest moves $v_\mathrm{p}t = Ut\cos\theta$ from $O$, to the point $P$ with $OP = OB\cos\theta$. So the angle $OPB$ is a right angle, and $P$ is on the circle with the diameter $OB$. The crest line, at right angles to $OP$, passes through $B$: the crest is still attached to the boat.

<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
*Step 2: where the energy is.* The energy moves at $v_\mathrm{g} = v_\mathrm{p}/2$, so it is only at the point $E$ half way from $O$ to $P$, with $OE = \tfrac12 Ut\cos\theta$. As $\theta$ changes, $E$ moves on the circle with the diameter from $O$ to the mid-point of $OB$: a circle of radius $Ut/4$ whose centre is $3Ut/4$ behind $B$.

*Step 3: the edge of the wake.* Waves made at all earlier points behave in the same way, with all circles in proportion to the distance back from $B$. So the energy fills the cone from $B$ that touches all the small circles. Its [half-angle]{.idx key="Kelvin wake!half-angle"} $\theta_\mathrm{K}$ has
$$ \sin\theta_\mathrm{K} = \frac{Ut/4}{3Ut/4} = \frac{1}{3}, \qquad \theta_\mathrm{K} = \arcsin\frac{1}{3} = 19.47^\circ. $$ {#eq:dsp-kelvin-angle}
:::

::: lean der:dsp-kelvin-angle
<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
Lean checks the result of Steps 2 and 3 in coordinates. It puts $B$ at the origin and $O$ at $(-D, 0)$, with $D = Ut > 0$, and the energy of the wave $\theta$ at the point $E = O + \tfrac12 D\cos\theta\,(\cos\theta, \sin\theta)$ of Step 2. For every $\theta$ it shows $3\lvert E_y\rvert \le \lvert BE\rvert$, so the line from $B$ to $E$ makes an angle of at most $\arcsin(1/3)$ with the track. It also shows that one $\theta$ gives equality. Step 1 and $v_\mathrm{g} = v_\mathrm{p}/2$ are assumptions in Lean: they give the point $E$.
:::

::: figure fig:dsp-kelvin-construction {fig=m2-10-kelvin-construction width=0.8}
The construction of the Kelvin angle. The boat moved from $O$ to $B$. A wave made at $O$ at the angle $\theta$ has its crest at $P$, on the dashed circle with the diameter $OB$, and the crest line passes through $B$. Its energy is only at $E$, half way to $P$. For all $\theta$ the points $E$ lie on the small circle, and the two lines from $B$ that touch it are the edges of the wake.
:::

Note well: $19.47^\circ$ is the *half-angle*, between the track and one edge. The full angle of the wake, from edge to edge, is $2\theta_\mathrm{K} = 38.9^\circ$, about $39^\circ$. The speed $U$ cancels in @eq:dsp-kelvin-angle. In deep water a duck, a canoe and a ship all make wakes with the same angle. A faster boat makes a larger copy of the pattern, larger as $U^2$, with the same angle, as @fig:dsp-kelvin-wake shows. The angle comes only from the factor $\tfrac12$ in $v_\mathrm{g} = v_\mathrm{p}/2$, the mark of deep-water dispersion.

::: figure fig:dsp-kelvin-wake {fig=m2-10-kelvin-wake width=0.95 interactive=dsp-wake}
The crests of the Kelvin wake on deep water, computed by stationary phase and drawn at one scale. Left: a boat at $\qty{5}{m/s}$; the crests across the track are $\qty{16}{m}$ apart. Right: at $\qty{10}{m/s}$ they are $\qty{64}{m}$ apart, and the whole pattern is four times larger. The half-angle is $19.47^\circ$ in both, a full angle of about $39^\circ$.
:::

Two cases break the rule. In shallow water the relation of @sec:dsp-water is less dispersive, and the angle changes when $U$ comes near $\sqrt{gh}$. For fast boats, [Rabaud]{.idx key="Rabaud, Marc"} and [Moisy]{.idx key="Moisy, Frédéric"} measured the wakes on airborne images [@rabaud2013]. When $U$ is more than about half of $\sqrt{gL}$, with $L$ the length of the hull, the brightest crests lie in a wedge narrower than the Kelvin wedge, with an angle that falls roughly as $1/U$. A hull of length $L$ makes only weak waves much longer than $L$, and at high speed these long waves are the ones that make the edge of the Kelvin wedge.

::: check chk:dsp-swell-wake
1. A storm far away makes waves of $\qty{12}{s}$ and of $\qty{18}{s}$. Which arrive first at a coast, and why?
2. At buoy X the frequency of the swell rises by $\qty{0.01}{Hz}$ per day. At buoy Y it rises by $\qty{0.02}{Hz}$ per day. Which buoy is closer to its storm, and by what factor?
3. A boat on deep water doubles its speed. What happens to the angle of its wake, and to the distance between the crests across the track?
4. Why is $19.47^\circ$ not the full angle of a Kelvin wake?
:::
