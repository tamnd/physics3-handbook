---
title: Exercises
---

## The opening

::: exercise exr:bsl-predict-check {level=1 kind=computation}
Go back to @fig:bsl-predict and to your prediction. (a) Why does a strike at the centre C set no mode with $n \ge 1$ ringing? (b) Use @eq:bsl-strike with $J_1(2.4048) = 0.5191$ and $J_1(5.5201) = -0.3403$ to find the energy of mode $(0, 2)$ over that of mode $(0, 1)$ after a strike at C. (c) For the strike at H, halfway to the rim, use $J_0(1.2024) = 0.6699$ and $J_0(2.7601) = -0.1684$ to find the same ratio. (d) Why is mode $(0, 2)$ weak after the strike at H?
:::

## Round problems

::: exercise exr:bsl-head-press {level=2 kind=computation}
A drum head of radius $a = \qty{18}{cm}$ is pressed at its centre with a force of \qty{15}{N}, through a coin of radius \qty{1}{cm}. A dial gauge reads the dip \qty{2.1}{mm} at \qty{3}{cm} from the centre and \qty{1.1}{mm} at \qty{7}{cm} (@fig:bsl-exr-press). (a) Use the shape $u = (F/2\pi S)\ln(r/a)$ of @sec:bsl-cylinder to write the difference of the two dips. (b) Find the tension $S$. (c) Check the dip at \qty{3}{cm} with this $S$. (d) Why is the difference of two dips a better measure than one dip?
:::

::: figure fig:bsl-exr-press {fig=f4-10-exr-press width=0.8}
The press of @exr:bsl-head-press, in a cut through the centre, with the dip drawn much deeper than it is. A coin presses the centre down with \qty{15}{N}, and the head runs up to the rim at \qty{18}{cm} along a logarithm. A dial gauge reads the dip at \qty{3}{cm} and at \qty{7}{cm}.
:::

## The Bessel functions

::: exercise exr:bsl-series-check {level=1 kind=derivation}
(a) Put the first three terms of $J_0$, $1 - x^2/4 + x^4/64$, into $x^2y'' + xy' + x^2y$, and show that every power up to $x^4$ cancels. (b) Differentiate the series of $J_0$ term by term and show that $J_0' = -J_1$. (c) Show from the series that $(xJ_1)' = xJ_0$.
:::

::: exercise exr:bsl-zeros-estimate {level=1 kind=computation}
(a) Use @eq:bsl-zeros-large to estimate $j_{2,1}$, $j_{2,4}$ and $j_{3,1}$, and compare with @tbl:bsl-zeros. (b) For which zeros is the estimate good to \qty{1}{\%}? (c) Why is it worse for a larger order at the same $k$?
:::

::: exercise exr:bsl-half-order {level=2 kind=derivation}
(a) Use $\Gamma(\tfrac{1}{2}) = \sqrt{\pi}$ and @eq:bsl-gamma to find $\Gamma(\tfrac{3}{2})$ and $\Gamma(\tfrac{5}{2})$. (b) Write the first three terms of $J_{1/2}$ from @eq:bsl-series with $\Gamma(j + \tfrac{3}{2})$ in place of $(j + n)!$. Show that they are the first three terms of $\sqrt{2/(\pi x)}\,\sin x$. (c) Put $y = v/\sqrt{x}$ in @eq:bsl-bessel and show that $v'' + \bigl(1 - (n^2 - \tfrac{1}{4})/x^2\bigr)v = 0$.
:::

::: exercise exr:bsl-sector {level=3 kind=computation}
A drum head has the shape of a slice of a disc, with radius $a$ and angle \qty{120}{°}, held on its two straight edges and on its arc (@fig:bsl-exr-sector). (a) Show that the angle part must be $\sin(3m\varphi/2)$, with $m = 1, 2, \dots$, so the order of the radial part is $\nu = 3m/2$. (b) The function $J_{3/2}(x) = \sqrt{2/(\pi x)}\,(\sin x/x - \cos x)$ is zero where $\tan x = x$. Find its first positive zero to four digits. (c) A full disc of the same radius and the same head has its lowest mode at $j_{0,1} = 2.4048$. By what factor is the lowest frequency of the slice higher?
:::

::: figure fig:bsl-exr-sector {fig=f4-10-exr-sector width=0.8}
The drum head of @exr:bsl-sector, a slice of \qty{120}{°} of a disc of radius $a$, held all round its edge. Its lowest mode is up over the whole slice (accent), with the shape $J_{3/2}$ along each radius and $\sin(3\varphi/2)$ across.
:::

::: exercise exr:bsl-annulus {level=3 kind=computation}
A ring-shaped head is held at its inner edge, $r = b = \qty{7.5}{cm}$, and at its outer edge, $r = a = \qty{15}{cm}$ (@fig:bsl-exr-annulus). (a) Why does the radial part of a round mode need both $J_0$ and $Y_0$ here? (b) Write the radial part as $R = AJ_0(kr) + BY_0(kr)$ and show that $k$ must solve $J_0(kb)Y_0(ka) = J_0(ka)Y_0(kb)$. (c) Far from the centre $Y_0(x) \approx \sqrt{2/(\pi x)}\,\sin(x - \pi/4)$. Use this and @eq:bsl-large to show that the condition becomes $\sin k(a - b) = 0$. (d) Find the lowest $k$ from (c), and compare with the exact $k = \qty{41.64}{m^{-1}}$. (e) Why does the ring behave like a string of length $a - b$?
:::

::: figure fig:bsl-exr-annulus {fig=f4-10-exr-annulus width=1}
The ring-shaped head of @exr:bsl-annulus. (a) The head seen from above, held at $r = b$ and at $r = a = 2b$. (b) The radial shape of its lowest round mode across the ring (accent), and the sine $\sin\bigl(\pi(r - b)/(a - b)\bigr)$ of a string of length $a - b$ (dashed). The mode leans a little toward the inner edge.
:::

## The modes of a drum

::: exercise exr:bsl-tuning {level=1 kind=computation}
A drum head of radius \qty{17.5}{cm} has the mass $\sigma = \qty{0.26}{kg/m^2}$ per area. (a) What tension $S$ puts its lowest mode at \qty{147}{Hz}? (b) Find the frequencies of the modes $(1, 1)$ and $(0, 2)$. (c) By how many percent must $S$ rise to raise every frequency by a semitone, a factor of $2^{1/12}$?
:::

::: exercise exr:bsl-patterns {level=1 kind=computation}
@fig:bsl-exr-patterns shows the nodal lines of four modes of a drum head, (a) to (d), in a mixed order. (a) Name the mode $(n, k)$ of each pattern. (b) Put them in order of rising frequency with @tbl:bsl-zeros. (c) Find the radius of each nodal circle as a fraction of $a$.
:::

::: figure fig:bsl-exr-patterns {fig=f4-10-exr-patterns width=1}
The nodal lines of four modes of a drum head, for @exr:bsl-patterns, with the parts that are up (accent) and down (grey) at one moment. (a) Two diameters and one circle. (b) One circle. (c) Three diameters. (d) One diameter and two circles.
:::

::: exercise exr:bsl-strike-point {level=2 kind=computation}
(a) At what radius must a drum head be struck to keep mode $(0, 2)$ silent? (b) Near the centre $J_n(x) \approx (x/2)^n/n!$. Use @eq:bsl-strike to show that a strike at a small radius $r_0$ gives mode $(n, 1)$ an energy that grows as $r_0^{2n}$. (c) At $r_0 = a/4$ which of the six modes of @fig:bsl-opening is weakest? Use (b) to say why, with no table.
:::

## The chain and the can

::: exercise exr:bsl-chain-drum {level=2 kind=derivation}
(a) Put $x = Lr^2/a^2$ in @eq:stl-chain, and show that it becomes the round wave equation of @sec:bsl-chain-cylinder with $c^2 = ga^2/(4L)$. (b) How long must a chain be for its lowest frequency to be \qty{1}{Hz}? (c) Use @tbl:bsl-zeros to find the two still points of mode 3 on a chain \qty{80}{cm} long, and compare with Chapter 8.
:::

::: exercise exr:bsl-hot-dog {level=1 kind=computation}
A sausage \qty{2.2}{cm} thick comes out of the fridge at \qty{5}{°C} and goes into boiling water at \qty{100}{°C}. Its meat has $D = \qty{1.3e-7}{m^2/s}$. Treat it as a long cylinder whose surface is at the temperature of the water. (a) How long until its centre reaches \qty{70}{°C}? (b) Check that the second mode is small by then. (c) How long would a sausage twice as thick take?
:::

::: exercise exr:bsl-finite-can {level=2 kind=computation}
The can of @ex:bsl-can is \qty{11.3}{cm} tall, and its ends are held at \qty{121}{°C} as well (@fig:bsl-exr-can). (a) Show that the product of the long cylinder of @eq:bsl-cylinder-heat and the slab of Chapter 7 solves the heat equation in the can, with the right edges and the right start. (b) The first mode of a slab of thickness $H$ starts at $4/\pi$ and fades as $e^{-\pi^2Dt/H^2}$. Keep the first mode of each factor and find the time for the centre to reach \qty{115}{°C}. (c) How many minutes do the ends save?
:::

::: figure fig:bsl-exr-can {fig=f4-10-exr-can width=1}
The can of @exr:bsl-finite-can, \qty{7.4}{cm} across and \qty{11.3}{cm} tall. (a) A cut through its axis with the temperature after \qty{40}{min} in shades, from the edges at \qty{121}{°C} to the centre (dot), which is coolest. (b) The temperature at the centre against time for a long cylinder (dashed) and for the can (accent). The can reaches \qty{115}{°C} about five minutes sooner.
:::

## Spheres

::: exercise exr:bsl-spherical-check {level=1 kind=derivation}
(a) Use the rule $j_{\ell+1} = (\ell/x)\,j_\ell - j_\ell'$ to find $j_2$ from $j_1$ of @eq:bsl-spherical. (b) Expand $\sin x$ and $\cos x$ in powers to show that $j_1(x) \approx x/3$ near the centre. (c) Show that $j_1(x)$ is close to $\sin(x - \pi/2)/x$ for a large $x$.
:::

::: exercise exr:bsl-helium-ball {level=1 kind=computation}
A plastic ball has the inner radius \qty{10.0}{cm}. (a) Find the three lowest frequencies of the air in it at \qty{343}{m/s}. (b) The ball is filled with helium instead, in which sound travels at \qty{1007}{m/s}. What happens to the three frequencies, and to their ratios? (c) Does it matter that the helium is at a higher pressure than the air outside?
:::

::: exercise exr:bsl-potato {level=2 kind=computation}
A round potato \qty{6.0}{cm} across, at \qty{20}{°C}, goes into boiling water, which holds its skin at \qty{100}{°C}. Its thermal diffusivity is $D = \qty{1.3e-7}{m^2/s}$. (a) Show that the modes of the heat equation in a ball held at a fixed surface temperature are $j_0(k\pi r/a) = \sin(k\pi r/a)/(k\pi r/a)$, fading as $e^{-k^2\pi^2Dt/a^2}$. (b) For a start at one temperature the series at the centre is $\theta(0, t)/\theta_0 = \sum 2(-1)^{k+1}e^{-k^2\pi^2Dt/a^2}$. Keep the first term, and find when the centre passes \qty{70}{°C}. (c) Check that the second term is small by then.
:::

::: exercise exr:bsl-dome {level=3 kind=computation}
A round room has the shape of half a ball, with the radius \qty{5.0}{m}, a hard floor and a hard dome (@fig:bsl-exr-dome). (a) Reflect the room in its floor. Why is every mode of the room a mode of the whole ball that is the same on both sides of the floor? (b) Which modes $Y_\ell^m$ are the same above and below the plane $\theta = \pi/2$? (c) Find the three lowest frequencies of the room at \qty{343}{m/s}, and say which modes of the ball they belong to.
:::

::: figure fig:bsl-exr-dome {fig=f4-10-exr-dome width=0.8}
The room of @exr:bsl-dome, half a ball of radius \qty{5.0}{m} on a hard floor, seen in a cut through its centre. The floor acts as a mirror: the room and its image below the floor (dashed) make a whole ball, whose modes must be the same on both sides.
:::

## The Airy disc

::: exercise exr:bsl-pinhole {level=1 kind=computation}
A red laser pointer, \qty{650}{nm}, shines through a pinhole pricked in kitchen foil. On a wall \qty{2.5}{m} away it makes a bright disc whose first dark ring is \qty{3.9}{cm} across (@fig:bsl-exr-pinhole). (a) Find the diameter of the pinhole. (b) At what radius on the wall is the first bright ring? (c) The pattern of @eq:bsl-airy holds far from the hole, beyond about $D^2/\lambda$. Is the wall far enough?
:::

::: figure fig:bsl-exr-pinhole {fig=f4-10-exr-pinhole width=1}
The pinhole of @exr:bsl-pinhole, not to scale. A red laser beam passes through a small hole in foil, and the light spreads to a disc with rings on a wall \qty{2.5}{m} away. The first dark ring is \qty{3.9}{cm} across.
:::

::: exercise exr:bsl-headlights {level=2 kind=computation}
Two headlights of a car are \qty{1.4}{m} apart. At night the pupil of the eye opens to \qty{7}{mm}. (a) By the Rayleigh limit at \qty{550}{nm}, from how far could an eye tell the two lights apart? (b) The answer is far larger than what people see on a road. Name two reasons why a real eye does worse at a wide pupil. (c) What would a pupil of \qty{3}{mm} give?
:::

::: exercise exr:bsl-encircled {level=3 kind=derivation}
(a) Use $J_0' = -J_1$ and $(xJ_1)' = xJ_0$ of @eq:bsl-derivatives to show that $\bigl(J_0^2 + J_1^2\bigr)' = -2J_1^2/x$. (b) The light that falls inside the ring $v = v_0$ is proportional to $\int_0^{v_0}(2J_1/v)^2\,v\,\mathrm{d}v$. Show that its share of the whole is $1 - J_0(v_0)^2 - J_1(v_0)^2$. (c) Find the share inside the first and the second dark rings, with $J_0(3.8317) = -0.4028$ and $J_0(7.0156) = 0.3001$.
:::

::: exercise exr:bsl-magnification {level=1 kind=computation}
A small telescope has a lens \qty{10}{cm} across. (a) Find the angle $\theta_1$ of its Airy disc at \qty{550}{nm}, in seconds of arc. (b) An eye resolves about \qty{1}{′}. What magnification makes the disc large enough to see? (c) The box promises a magnification of $600$. How large does the Airy disc then look, and what do you see?
:::

## Lab: the overtones of a real drum

::: exercise exr:bsl-lab-peaks {level=2 kind=computation}
A frame drum \qty{40}{cm} across, with a goat skin of \qty{0.50}{kg/m^2}, gives these peaks in hertz. They are invented readings, made to match the estimate of @sec:bsl-drum-lab. Strike at C: $112$ and $281$. Strike at H: $112$, $189$, $260$, $281$ (weak), $328$ and $363$. Strike at H with a fingertip at C: $189$, $260$, $328$ and $363$ (@fig:bsl-exr-lab-peaks). (a) Sort the peaks into the modes with $n = 0$ and $n \ge 1$. (b) Divide the modes with $n \ge 1$ by $189$ and name them. (c) Divide $189$ and $281$ by $112$, and compare with the ideal head. Which way are all the ratios off, and why?
:::

::: figure fig:bsl-exr-lab-peaks {fig=f4-10-exr-lab-peaks width=1}
The peaks of @exr:bsl-lab-peaks for the three strikes, each as a line at its frequency, from \qty{100}{Hz} to \qty{380}{Hz}. (a) At C: two peaks. (b) At H: six peaks, one of them weak. (c) At H with a fingertip at C: four peaks.
:::

::: exercise exr:bsl-lab-speed {level=3 kind=computation}
The frame drum of @exr:bsl-lab-peaks has its mode $(1, 1)$ at \qty{189}{Hz}. (a) Find the speed of waves on its head from this mode, as for an ideal head. (b) Its goat skin has a mass of \qty{0.50}{kg/m^2}. Estimate the tension $S$ from (a). (c) The air adds the load of @eq:bsl-air-load to the skin. Find this load for $(1, 1)$, and estimate $S$ again. Check your $S$ with $(2, 1)$: at what frequency should it ring?
:::
