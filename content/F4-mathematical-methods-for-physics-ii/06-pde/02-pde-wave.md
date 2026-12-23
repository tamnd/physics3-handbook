---
title: Waves
---

Why does a pluck on a string run away and keep its shape, when a hot spot stays where it is and fades? The string has mass, so Newton's law gives it an acceleration, a second derivative in time. That one change turns spreading into travel at a fixed speed. M2, Chapter 6 derives the equation of a string in full. Here we take the short route, and compare the result with diffusion.

## The string

Where does the second derivative in time come from? Let a string with the mass per length $\mu$ be stretched with the tension $F_\mathrm{T}$, and let $u(x, t)$ be its small sideways displacement. We write $F_\mathrm{T}$ for the tension, as M2 does, because $T$ is a temperature in this chapter. Take the piece between $x$ and $x + \Delta x$ (@fig:pde-string). For small slopes the tension has the same size along the string. Its sideways part at a point is $F_\mathrm{T}$ times the slope $\partial u/\partial x$ there. The piece feels the difference of the pulls at its two ends, so Newton's law reads
$$ \mu\,\Delta x\,\frac{\partial^2 u}{\partial t^2} = F_\mathrm{T}\,\frac{\partial u}{\partial x}(x + \Delta x, t) - F_\mathrm{T}\,\frac{\partial u}{\partial x}(x, t) . $$
Divide by $\Delta x$ and let the piece shrink. Then
$$ \frac{\partial^2 u}{\partial t^2} = c^2\,\frac{\partial^2 u}{\partial x^2} , \qquad c = \sqrt{\frac{F_\mathrm{T}}{\mu}} , $$ {#eq:pde-wave}
the wave equation, with the speed $c$. In space it reads $\partial^2 u/\partial t^2 = c^2\,\nabla^2 u$.

::: figure fig:pde-string {fig=f4-06-string width=0.8}
A piece of a stretched string between $x$ and $x + \Delta x$ (accent). The tension $F_\mathrm{T}$ pulls along the string at each end. The ends have different slopes, so the sideways parts of the two pulls do not cancel, and the piece accelerates towards the axis.
:::

The right side is the curvature again, as in @eq:pde-diffusion. Now it sets an acceleration instead of a rate. A bent piece of string does not fade towards straight; it gains speed towards straight, overshoots, and passes the shape on to its neighbours.

::: example ex:pde-guitar (The speed of waves on a guitar string)
The top string of a guitar is plain steel, \qty{0.254}{mm} across, with the density \qty{7850}{kg/m^3}. Its vibrating length is $L = \qty{0.648}{m}$, and it is tuned to E at \qty{329.63}{Hz}. In its lowest mode half a wavelength fits on the string (M2, Chapter 8). Find the speed of its waves and its tension.

*Estimate.* The wavelength is about \qty{1.3}{m}, and the string swings about 330 times a second. So $c \approx \qty{1.3}{m}\times\qty{330}{Hz} \approx \qty{430}{m/s}$, near the speed of sound in air.

*Solution.* The wavelength is $2L = \qty{1.296}{m}$, so $c = \qty{1.296}{m}\times\qty{329.63}{Hz} = \qty{427.20}{m/s}$. The mass per length is
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7850}{kg/m^3}\times\frac{\pi\,(\qty{0.254e-3}{m})^2}{4} = \qty{3.9777e-4}{kg/m} . $$
By @eq:pde-wave the tension is $F_\mathrm{T} = \mu c^2 = \qty{3.9777e-4}{kg/m}\times(\qty{427.20}{m/s})^2 = \qty{72.592}{N}$. A pulse runs along the string in $\qty{0.648}{m}/\qty{427.20}{m/s} = \qty{1.5169}{ms}$.

*Check.* The unit of $\unit{kg/m}\times\unit{m^2/s^2}$ is the newton. The tension is the weight of \qty{7.4}{kg}, a firm pull by hand, and the speed matches the estimate.
:::

## d'Alembert's solution

Which shapes solve @eq:pde-wave? Any shape that moves at the speed $c$ does. Let $u = f(x - ct)$. By the chain rule, $\partial^2 u/\partial t^2 = c^2 f''$ and $\partial^2 u/\partial x^2 = f''$, so the equation holds for every $f$ with two derivatives. A shape $g(x + ct)$ moving to the left works too, and so does the sum. In fact every solution has this form,
$$ u(x, t) = f(x - ct) + g(x + ct) , $$ {#eq:pde-dalembert-general}
as d'Alembert found in 1747 [@dalembert1747]. Let the string start with the shape $u_0(x)$ and the velocity $u_1(x)$. Fitting $f$ and $g$ to these, as M2, Chapter 6 does, gives
$$ u(x, t) = \tfrac{1}{2}\bigl[u_0(x - ct) + u_0(x + ct)\bigr] + \frac{1}{2c}\int_{x - ct}^{x + ct} u_1(s)\,\mathrm{d}s . $$ {#eq:pde-dalembert}

A bump held still and let go has $u_1 = 0$. It splits into two halves, each with half the height and the same shape, which run apart at the speed $c$ (@fig:pde-dalembert). On the guitar string a bump \qty{1.5}{cm} wide at the middle splits into halves whose peaks are \qty{25.6}{cm} apart after \qty{0.3}{ms}. They reach the ends of the string after \qty{0.76}{ms}, and the fixed ends send them back upside down (M2, Chapter 7).

::: figure fig:pde-dalembert {fig=f4-06-dalembert width=1 interactive=pde-dalembert}
A bump \qty{2.0}{mm} high and \qty{1.5}{cm} wide, held still at the middle of the guitar string of @ex:pde-guitar and let go. (a) The string at $t = 0$ (dashed) and at $t = \qty{0.3}{ms}$ (accent). The two halves, each \qty{1.0}{mm} high, have run \qty{12.8}{cm} each way at $c = \qty{427.2}{m/s}$. (b) The paths of the two peaks in the plane of $x$ and $t$, the lines $x = \pm ct$. In the moving figure, the slider sets the time from \qty{0}{ms} to \qty{0.6}{ms}, and the halves part at the speed $c$ with the same shape.
:::

## Two kinds of motion

How do the two motions differ? Set the two equations side by side, as in @fig:pde-xt. A bump on the copper rod stays centred where it was. Its width grows as $\sqrt{t}$, fast at first and then slower and slower, and its height falls. The halves of the bump on the string keep their height and their width, and they move at the speed $c$ for ever. A wave carries a shape and a signal, which arrives at a definite time. Diffusion carries no shape. A little heat arrives at every distance at once, and the bulk of it arrives late.

::: figure fig:pde-xt {fig=f4-06-xt width=1}
The two kinds of motion in the plane of $x$ and $t$. (a) Heat on the copper rod of @fig:pde-profiles. The band within one width $\sigma$ of the centre (dark) and within two widths (light) widens as $\sqrt{t}$. (b) The bump on the guitar string of @fig:pde-dalembert: two bands of fixed width run along the lines $x = \pm ct$.
:::

## Sound in a pipe

Does the air in a pipe obey the same equation as a string? It does, for small changes of pressure. Let $p$ be the small change of pressure and $v$ the speed of the air along the pipe. Newton's law on a slab of air of density $\rho_0$ gives $\rho_0\,\partial v/\partial t = -\partial p/\partial x$. Air that flows apart lowers the pressure. For a fast compression without heat flow, $\partial p/\partial t = -\gamma p_0\,\partial v/\partial x$, with the ratio of the specific heats $\gamma$ and the mean pressure $p_0$. Differentiate the first in $x$ and the second in $t$, and $v$ drops out:
$$ \frac{\partial^2 p}{\partial t^2} = c^2\,\frac{\partial^2 p}{\partial x^2} , \qquad c = \sqrt{\frac{\gamma p_0}{\rho_0}} . $$ {#eq:pde-sound}
Dry air at \qty{20}{°C} has $\gamma = 1.400$, $p_0 = \qty{101325}{Pa}$ and $\rho_0 = \qty{1.204}{kg/m^3}$, so $c = \qty{343.25}{m/s}$.

Send a short pulse of sound along a pipe \qty{0.50}{m} long and open at both ends. The pulse of pressure runs along it by @eq:pde-dalembert-general, and at the open far end it meets the still air of the room. There it is sent back with its sign reversed, a pulse of low pressure (@fig:pde-pipe). After two trips it has its first sign again. So the pipe repeats itself every $2L/c = \qty{2.9133}{ms}$, and it sounds the note $c/2L = \qty{343.25}{Hz}$, near the F above middle C.

::: figure fig:pde-pipe {fig=f4-06-pipe width=1}
A pulse of sound in a pipe \qty{0.50}{m} long, open at both ends. (a) The pipe with the pulse of high pressure (accent) moving to the right. (b) The path of the pulse in the plane of $x$ and $t$. It turns at each end, and changes sign there (solid for high pressure, dashed for low). It has its first sign again after $2L/c = \qty{2.91}{ms}$.
:::

::: check chk:pde-wave
1. A rope has the mass per length \qty{0.25}{kg/m}. What tension gives waves at \qty{10}{m/s}?
2. A bump \qty{4.0}{cm} high is held still on a long string and let go. How high is each half once the halves have parted?
3. Which of $\sin(x - 2t)$, $e^{-(x + 2t)^2}$ and $e^{-t}\sin x$ solve the wave equation with $c = 2$?
:::
