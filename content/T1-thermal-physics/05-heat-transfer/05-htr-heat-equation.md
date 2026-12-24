---
title: The heat equation
---

Draw a bucket of water from a well six metres deep. In July it is pleasantly cool on the arms. In January, with a cold wind over the yard, water from the same well feels warm. People have wondered at this for as long as there have been wells. A thermometer on a rope shows that this is only half an illusion. The bottom of the well is indeed a little warmer in January than in July. The ground down there runs half a year late.

So far each slab in this chapter had a steady flow through it. Now we ask what happens on the way to the steady state, when the temperature at each place still changes.

## Where the heat stays behind

Cut a thin slice out of a wall, of thickness $\Delta x$, at right angles to the flow. Heat enters through one face and leaves through the other. If as much leaves as enters, the slice keeps its temperature. If less leaves, the rest stays behind and warms the slice (@fig:htr-slice).

::: figure fig:htr-slice {fig=t1-05-slice width=0.95}
The temperature in a wall at one moment, and thin slices at two places. The slope of the curve sets the flux density. (a) The curve bends upward. The slope is steeper on the warm side, so more heat enters than leaves, and the slice warms. (b) The curve bends downward, and the slice cools.
:::

Fourier's law gives the flux density at each face from the slope of the temperature there. So the slice warms when the slope differs from one face to the other, that is, when the curve of the temperature is bent.

::: derivation der:htr-heat-equation (The heat equation)
The slice has the area $A$, the density $\rho$ and the specific heat capacity $c$, so its heat capacity is $\rho c A\,\Delta x$. In the time $\Delta t$ it takes in the heat $q(x)A\,\Delta t$ and gives out $q(x + \Delta x)A\,\Delta t$. No work is done, so the difference warms it by $\Delta T$:
$$ \rho c A\,\Delta x\,\Delta T = -\bigl(q(x + \Delta x) - q(x)\bigr)A\,\Delta t . $$
Divide by $A\,\Delta x\,\Delta t$, and let the slice and the time shrink:
$$ \rho c\,\frac{\partial T}{\partial t} = -\frac{\partial q}{\partial x} . $$
For a thin layer Fourier's law (@eq:htr-fourier) reads $q = -k\,\partial T/\partial x$. The minus sign says that heat runs down the slope. Put it in, with the same $k$ everywhere:
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , \qquad D = \frac{k}{\rho c} . $$ {#eq:htr-heat-equation}
:::

This is the **heat equation** in one dimension. On the left stands how fast a place warms, and on the right how strongly the curve of the temperature bends there. A place on a straight stretch keeps its temperature, however steep the stretch is. In the steady state the curve is straight everywhere, and we are back at @fig:htr-slab.

Only one number of the material is left in it, the *thermal diffusivity* $D$, in \unit{m^2/s}. B1 finds the same equation for heat in food, and uses it for steaks and eggs (@sec:cok-diffusion, @sec:cok-egg). It holds for a solid at rest in which no heat is made and in which $k$, $\rho$ and $c$ are constant.

## How long the heat takes

Pull a thick wall out of its steady state, and how long does it need to settle again? A solution of the equation tells us. Take a slab of thickness $d$ whose two faces are held at $T_0$, and let its middle be warmer, in the shape of an arch.

::: derivation der:htr-arch (An arch that sinks)
Try
$$ T = T_0 + a\,\sin\!\left(\frac{\pi x}{d}\right) e^{-t/\tau_d} . $$ {#eq:htr-arch}
At the faces, $x = 0$ and $x = d$, the sine is zero, as it must be. A derivative in time brings down the factor $-1/\tau_d$. Two derivatives in $x$ bring down $-\pi^2/d^2$ and give the sine back. So both sides of @eq:htr-heat-equation are the same function, and they are equal if
$$ \tau_d = \frac{d^2}{\pi^2 D} . $$ {#eq:htr-slab-time}
:::

The arch keeps its shape and sinks, and in each time $\tau_d$ it falls to $1/e$ of its height. A finer pattern dies sooner: three arches side by side on the same thickness die nine times as fast. So any pattern of hot and cold soon loses its fine details, and the single arch lives longest. F4 and Mathematics 3.0 (math3:N9) build every solution from such arches.

The square matters more than anything else here. Twice the thickness takes four times the time. The same law came out in @sec:htr-contact, where the warmth of a finger went $\sqrt{Dt}$ deep in the time $t$. Turn it round, and heat needs a time of about $t = d^2/D$ to go through a thickness $d$ (@fig:htr-times). For \qty{10}{cm} of copper this is a minute and a half. For steel it is 42 minutes, for brick 6 hours and for oak nearly a day.

::: figure fig:htr-times {fig=t1-05-times width=0.9}
The time $d^2/D$ that heat needs to go through a thickness $d$, on logarithmic axes. All the lines have the same slope: ten times the thickness takes a hundred times as long.
:::

Glass wool lets little heat through and brick lets much. Yet brick is slow, since it must be warmed itself, and every cubic metre of it takes \qty{1.6}{MJ} for each kelvin. A good insulator and a slow wall are two different things. @fig:htr-slab-times shows a brick wall after one of its faces has been heated. At first only the skin of the wall takes part. After a day the profile is almost the straight line of the steady state.

::: figure fig:htr-slab-times {fig=t1-05-slab-times width=0.8 interactive=htr-slab}
The temperature in a brick wall \qty{22}{cm} thick that was at \qty{20}{°C}. At $t = 0$ its left face is brought to \qty{40}{°C} and held there, and the right face is held at \qty{20}{°C}. The curves show it at four times. In the moving figure you choose the material, the thickness and the time.
:::

## Waves of heat in the ground

The Sun heats the ground by day, and the ground cools by night. The same goes on over the year, only 365 times as slowly. So the surface goes up and down like a sine, and the change creeps into the ground.

::: derivation der:htr-ground (The ground in summer and winter)
Let the surface $x = 0$ have the temperature $T_0 + a\cos\omega t$, with $\omega = 2\pi/P$ for the period $P$. For the ground at the depth $x$ we try a wave that gets weaker and later on its way down:
$$ T = T_0 + a\,e^{-x/\ell}\cos\!\left(\omega t - \frac{x}{\ell}\right) . $$ {#eq:htr-ground}
Its derivative in time is $-\omega a\,e^{-x/\ell}\sin(\omega t - x/\ell)$. The first derivative in $x$ is $(a/\ell)\,e^{-x/\ell}\bigl(\sin(\omega t - x/\ell) - \cos(\omega t - x/\ell)\bigr)$. In the second the terms with the cosine cancel, and $-(2a/\ell^2)\,e^{-x/\ell}\sin(\omega t - x/\ell)$ is left. So the heat equation holds if $\omega = 2D/\ell^2$, or
$$ \ell = \sqrt{\frac{2D}{\omega}} . $$ {#eq:htr-ell}
:::

::: lean der:htr-ground
Lean checks that @eq:htr-ground solves the heat equation at each depth and time, for any $\ell \ne 0$ with $\omega\ell^2 = 2D$. It also checks the arch of @der:htr-arch with $\tau_d = d^2/(\pi^2 D)$. From the balance of the energy and Fourier's law it derives @eq:htr-heat-equation itself. Those two laws are assumptions here.
:::

One length, $\ell$, does two jobs. At the depth $\ell$ the swing has fallen to $1/e$ of that at the surface, or \qty{37}{\%}. And it comes later by $\ell/\ell = 1$ radian, about a sixth of the period. For dry soil $k = \qty{1.0}{W/(m.K)}$, $\rho = \qty{1500}{kg/m^3}$ and $c = \qty{1840}{J/(kg.K)}$ [@lienhard2024, Appendix A], so $D = \qty{3.6e-7}{m^2/s}$. Then $\ell$ is \qty{10}{cm} for the day and \qty{1.9}{m} for the year.

::: example ex:htr-cellar (A cellar in summer)
The ground at the surface has a mean of \qty{10}{°C} over the year and swings by \qty{10}{K} up and down, warmest on 20 July. A cellar lies \qty{3.0}{m} deep in dry soil. How far does its temperature swing, and when is it warmest?

*Solve.* With $\ell = \qty{1.91}{m}$ the depth is $x/\ell = 3.0/1.91 = 1.57$. The swing is $\qty{10}{K} \times e^{-1.57} = \qty{2.1}{K}$, so the cellar stays between about \qty{8}{°C} and \qty{12}{°C}. The delay is 1.57 radians of the $2\pi$ of a year, which is
$$ \frac{1.57}{2\pi} \times \qty{365}{d} = \qty{91}{d} . $$
The cellar is warmest a quarter of a year after the surface, about 19 October.

*Check.* Go one $\ell$ deeper, and the swing should fall once more to \qty{37}{\%}. At \qty{4.9}{m} it is $10 \times e^{-2.57} = \qty{0.77}{K}$, and $0.77/2.1 = 0.37$. The model leaves out water that seeps down and the air that goes in and out of the cellar.
:::

On 20 July, when the street is at its hottest, the cellar is at its mean of \qty{10}{°C} and still warming (@fig:htr-ground). Nobody cools it. It holds what is left of the last winter and the first of this summer. The well of our opening lies twice as deep. There the delay is \qty{183}{d}, half a year. The bottom of the well is warmest in January, though only by \qty{0.4}{K} above its mean.

::: figure fig:htr-ground {fig=t1-05-ground width=1}
The ground of @ex:htr-cellar. (a) The temperature against the depth in four months. All curves stay inside the dashed envelope. (b) The temperature over the year at the surface, at \qty{1}{m} and at \qty{3}{m}. The deeper the place, the smaller and the later its swing.
:::

::: example ex:htr-west-wall (The wall that faces the evening sun)
The west wall of a house in Hanoi is \qty{22}{cm} of brick. On a hot day its outer face swings between \qty{25}{°C} and \qty{45}{°C}, and it is hottest at 16:00. When is the inner side hottest, and how much of the swing is left? Treat the wall as part of a thick body of brick.

*Solve.* Brick has $D = 0.72/(1920 \times 835)\ \unit{m^2/s} = \qty{4.5e-7}{m^2/s}$. With $P = \qty{86400}{s}$, $\omega = \qty{7.27e-5}{s^{-1}}$, and @eq:htr-ell gives $\ell = \qty{11.1}{cm}$. So $x/\ell = 1.98$. The swing of \qty{10}{K} falls to $10 \times e^{-1.98} = \qty{1.4}{K}$. The delay is
$$ \frac{x/\ell}{\omega} = \frac{1.98}{\qty{7.27e-5}{s^{-1}}} = \qty{27200}{s} , $$
about 7.6 hours. The inner side is hottest at half past eleven at night, when people want to sleep.

*Check.* A delay of $\omega t = 1.98$ rad is 0.32 of a day, and $0.32 \times 24 = 7.6$ hours. The real wall ends at the room, so its numbers are a little different. But the late hour is well known to all who live behind such a wall.
:::

::: check chk:htr-heat-equation
1. At one moment the temperature along a rod is a straight line from \qty{80}{°C} to \qty{20}{°C}. How fast does the middle of the rod warm or cool?
2. Pottery clay \qty{1}{cm} thick is warm all through after 10 minutes in a kiln. How long does a wall \qty{3}{cm} thick need?
3. Use $\ell$ for the day to find the depth in dry soil at which the daily swing has fallen to \qty{5}{\%}. Why do desert animals dig burrows?
4. Two walls have the same resistance, one of thick stone and one of thin foam. Which one keeps a room cooler through a hot afternoon, and why?
5. In @eq:htr-ground, set $t = 0$. At which depth is the ground at its mean temperature while the surface is hottest?
:::
