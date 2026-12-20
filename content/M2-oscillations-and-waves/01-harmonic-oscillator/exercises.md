---
title: Exercises
---

::: exercise exr:sho-read-graph {level=1 kind=computation}
@fig:sho-exr-read shows the position of an oscillator against time. Read off the amplitude, the period and the time of the first crest. Find $\omega_0$, the phase constant, the largest speed and the largest acceleration. Write the motion in the form of @eq:sho-solution.
:::

::: figure fig:sho-exr-read {fig=m2-01-exr-read width=0.9}
The position of an oscillator against time, with a fine grid for reading.
:::

::: exercise exr:sho-trampoline {level=1 kind=computation}
A child stands still on a trampoline, which sags by \qty{12}{cm} under her. Treat the trampoline as a spring. Find the period of her small bounces when she does not leave the surface. Does the answer depend on her mass?
:::

::: exercise exr:sho-start {level=1 kind=computation}
A block of \qty{0.20}{kg} on a spring with $k = \qty{8.0}{N/m}$ passes $x_0 = \qty{-2.0}{cm}$ at $t = 0$, moving toward $+x$ at $v_0 = \qty{0.30}{m/s}$. Find the amplitude and the phase constant. How long before $t = 0$ was the block at its turning point $x = -A$? When does it first pass the middle, $x = 0$? Find its largest speed, and check it with the energy.
:::

::: exercise exr:sho-energy-share {level=1 kind=computation}
At which displacement is the kinetic energy of an oscillator three times its potential energy? How long after a pass through the middle does the body get there, as a fraction of the period?
:::

::: exercise exr:sho-arrows {level=1 kind=computation}
Write $2\cos\omega t + 3\cos(\omega t - \pi/3)$ as one cosine, first by adding the complex amplitudes and then with @eq:sho-cs. Draw the arrows.
:::

::: exercise exr:sho-lab-predict {level=1 kind=data}
Use your result of @lab:sho-phone-spring, or the values from the simulated readings, $k = \qty{24.13}{N/m}$ and $m_\mathrm{eff} = \qty{16.8}{g}$. (a) Predict the period with \qty{300}{g} of water in the bag, so that $m = \qty{0.505}{kg}$. (b) A reader leaves out $m_\mathrm{eff}$ and finds $k = 4\pi^2 m/T^2$ from the first row of the table only. What does the reader get, and by how much is it wrong? (c) The spring has the mass \qty{45}{g}. Which intercept of the line of @fig:sho-lab-fit does @eq:sho-spring-mass predict? Compare it with the intercept of the fit.
:::

::: exercise exr:sho-two-springs {level=2 kind=derivation}
A block of mass $m$ is joined to two springs with the constants $k_1$ and $k_2$ in the two ways of @fig:sho-exr-springs. (a) Show that between two walls the block oscillates with $\omega_0^2 = (k_1 + k_2)/m$, whatever the stretch of the springs at rest. (b) Show that end to end the two springs act as one spring with $1/k = 1/k_1 + 1/k_2$. (c) Take $m = \qty{0.40}{kg}$, $k_1 = \qty{30}{N/m}$ and $k_2 = \qty{50}{N/m}$, and find both periods.
:::

::: figure fig:sho-exr-springs {fig=m2-01-exr-springs width=0.9}
(a) A block between two walls, joined to each by a spring. (b) A block hanging from two springs joined end to end.
:::

::: exercise exr:sho-u-tube {level=2 kind=derivation}
A U-tube of uniform cross-section holds a column of liquid of total length $\ell$. Blow into one arm and let go: the liquid moves to and fro. When the surface in one arm is $x$ above its position of rest, the surface in the other arm is $x$ below it (@fig:sho-exr-u-tube). Leave out friction with the wall. (a) Show that the liquid moves with $\omega_0^2 = 2g/\ell$. (b) Find the period for $\ell = \qty{40}{cm}$. (c) Does the result depend on the density of the liquid, or on the cross-section of the tube?
:::

::: figure fig:sho-exr-u-tube {fig=m2-01-exr-u-tube width=0.5}
Liquid in a U-tube. The dashed line is the level of the liquid at rest.
:::

::: exercise exr:sho-tunnel {level=2 kind=derivation}
Imagine a straight tunnel with no air and no friction between two cities, through a uniform Earth (@fig:sho-exr-tunnel). Inside a uniform ball of radius $R$, gravity points to the centre and has the size $mgr/R$ at the distance $r$ from it. (a) Show that a body let go at one end moves in simple harmonic motion along the tunnel, with $T = 2\pi\sqrt{R/g}$ for every tunnel. (b) Find the time from one city to the other. (c) Find the largest speed for a tunnel through the centre. Compare the period with the period of a satellite that skims the surface.
:::

::: figure fig:sho-exr-tunnel {fig=m2-01-exr-tunnel width=0.55}
A straight tunnel through a uniform Earth. The arrow is the gravity on a body in the tunnel, with its parts along the tunnel and across it.
:::

::: exercise exr:sho-hoop {level=2 kind=computation}
A thin hoop of radius $R = \qty{15}{cm}$ hangs on a nail, and a uniform disc of the same radius hangs on a pin through a hole at its rim (@fig:sho-exr-hoop). Use @eq:sho-physical-pendulum and @eq:parallel-axis to find the period of each for small swings. Which simple pendulum has the same period as the hoop?
:::

::: figure fig:sho-exr-hoop {fig=m2-01-exr-hoop width=0.75}
(a) A hoop on a nail. (b) A disc on a pin through a hole at its rim.
:::

::: exercise exr:sho-phase-read {level=2 kind=computation}
@fig:sho-exr-phase shows one motion of an oscillator in the phase plane. The dot is the state at $t = 0$, at $x_0 = \qty{-1.5}{cm}$. Read the amplitude and the largest speed from the graph, and find $\omega_0$ and the period. Find the velocity at $t = 0$ and the phase constant. Is the body moving toward the middle or away from it?
:::

::: figure fig:sho-exr-phase {fig=m2-01-exr-phase width=0.7}
One motion of an oscillator in the phase plane. The dot is the state at $t = 0$.
:::

::: exercise exr:sho-floating-block {level=1 kind=computation}
A block of wood \qty{10}{cm} high, with a density of \qty{600}{kg/m^3}, floats upright in water. Find the period of its motion up and down. What is the period in sea water, with a density of \qty{1025}{kg/m^3}?
:::

::: exercise exr:sho-space-scale {level=2 kind=context}
In orbit a scale cannot weigh an astronaut, but a spring can still measure her mass. A chair on a spring with $k = \qty{606}{N/m}$ oscillates with a period of \qty{0.90}{s} when it is empty and \qty{2.25}{s} when the astronaut sits in it. Find the mass of the chair and the mass of the astronaut. If she does not hold tight and moves by \qty{1}{cm} relative to the chair, what goes wrong?
:::

::: exercise exr:sho-isotope {level=2 kind=computation}
In a molecule of deuterium chloride, the hydrogen atom of @ex:sho-hcl is replaced by an atom of deuterium of \qty{2.0141}{u}. The well of the molecule is the same, because it comes from the electrons. Find the frequency of small vibrations and the wavelength of light with the same frequency.
:::

::: exercise exr:sho-clock {level=2 kind=estimation}
A pendulum clock is set to keep good time when its pendulum swings with the amplitude $4^\circ$. After a cleaning, the amplitude is $5^\circ$. Estimate how many seconds a day the clock now loses. What length change of the pendulum gives the same error?
:::

::: exercise exr:sho-bottle-note {level=2 kind=estimation}
How much water must you pour into the wine bottle of @sec:sho-examples to make it sound the note C at \qty{131}{Hz}? Explain why the answer is rough.
:::

::: exercise exr:sho-cubic {level=2 kind=derivation}
A body of mass $m$ moves under the force $F_x = -k_3 x^3$, with no linear part. (a) Use units to show that its period has the form $T = C\sqrt{m/k_3}/A$, with a pure number $C$. (b) The body is let go from rest at $x = A$, and then from $x = 2A$. Compare the periods and the largest speeds. (c) Sketch the energy well, and explain from it why a larger swing takes less time here and more time for a pendulum.
:::

::: exercise exr:sho-lab-band {level=2 kind=data}
Use the table of the band in @sec:sho-phone-spring, or your own readings. (a) For the first and the last rows, compute $4\pi^2 m/T^2$ and $mg/x$. (b) The simulated band has the force $F = (\qty{15}{N/m})x + (\qty{400}{N/m^3})x^3$. Find $\mathrm{d}F/\mathrm{d}x$ at the two stretches, and compare it with the two results of (a). (c) Use (b) to explain why the period grows by only 12 percent while the load grows by the factor 2.2.
:::

::: exercise exr:sho-virial {level=3 kind=derivation}
A body moves to and fro in the well $U = c\lvert x\rvert^n$, with $c > 0$ and $n > 0$. (a) Show that $\frac{\mathrm{d}}{\mathrm{d}t}(mx\dot{x}) = m\dot{x}^2 + x F_x$. (b) The motion repeats, so the mean of the left side over a period is zero. Show that $2\langle K \rangle = n\langle U \rangle$. (c) Check the result for $n = 2$ against @eq:sho-mean-energy, and find $\langle K \rangle/E$ for $n = 4$.
:::

::: exercise exr:sho-damped-unique {level=3 kind=derivation}
A body on a spring also feels a drag force $-b\dot{x}$, with $b > 0$, so that $m\ddot{x} = -kx - b\dot{x}$. Adapt @der:sho-uniqueness to show that the position and the velocity at $t = 0$ still fix the motion. Which step changes, and why does the proof still work?
:::
