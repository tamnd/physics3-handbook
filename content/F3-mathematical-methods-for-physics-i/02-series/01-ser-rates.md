---
title: Rates of change
---

A car moves along a road, and its position $x$ changes with the time $t$. In a short time $\Delta t$ it moves by $\Delta x$, and its mean speed in that time is $\Delta x / \Delta t$. Make the time shorter and shorter. The mean speed tends to one number, the speed at the moment $t$:
$$ v(t) = \frac{\mathrm{d}x}{\mathrm{d}t} = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} . $$ {#eq:ser-velocity}
This limit is the derivative of $x$ with respect to $t$, the object of math3:N1, Chapter 7. On a graph of $x$ against $t$, the quotient $\Delta x / \Delta t$ is the slope of the chord between two points of the curve. As $\Delta t$ shrinks, the chord turns into the tangent, and the derivative is the slope of the tangent (@fig:ser-tangent). The acceleration is the rate of change of the velocity, $a = \mathrm{d}v/\mathrm{d}t$, the second derivative of the position, $\mathrm{d}^2x/\mathrm{d}t^2$.

::: figure fig:ser-tangent {fig=f3-02-tangent width=0.8}
The position $x$ of a car against the time $t$. The chord between $t$ and $t + \Delta t$ has the slope $\Delta x / \Delta t$, the mean speed. As $\Delta t$ shrinks, the chord turns into the tangent at $t$ (accent), whose slope is the speed $v(t)$.
:::

Every rate in physics is a derivative of this kind. Examples are the speed of a car, the rate at which a cup of coffee cools, the current into a capacitor and the rate at which the pressure changes with height. The text writes the derivative of a function $f$ of $x$ as $\mathrm{d}f/\mathrm{d}x$ or $f'(x)$. The second derivative is $\mathrm{d}^2f/\mathrm{d}x^2$ or $f''(x)$. A dot is a derivative with respect to time: $\dot{x} = \mathrm{d}x/\mathrm{d}t$. A derivative has the units of the quotient: a position in metres and a time in seconds give a speed in metres per second.

## The slope of a measured curve

In a measurement you do not have a formula for $x(t)$. You have a list of readings: the position at the times $t_0$, $t_0 + h$, $t_0 + 2h$, and so on, as a video gives them at a fixed number of frames each second. The step $h$ cannot shrink to zero. So you replace the derivative by a difference quotient with a finite step. The forward difference uses the reading at $t$ and the next one:
$$ f'(t) \approx \frac{f(t + h) - f(t)}{h} . $$ {#eq:ser-forward}
The central difference uses the readings on both sides of $t$:
$$ f'(t) \approx \frac{f(t + h) - f(t - h)}{2h} . $$ {#eq:ser-central}
Both tend to $f'(t)$ as $h \to 0$, but at a finite step they are not equally good. @fig:ser-differences a shows why. The forward chord starts at $t$ and leans toward the curve on one side, so on a bent curve its slope is the slope at a point near $t + h/2$, not at $t$. The central chord is balanced about $t$. On a parabola it is parallel to the tangent at $t$, and the central difference is exact.

::: figure fig:ser-differences {fig=f3-02-differences width=1}
(a) Three readings of a curve at $t - h$, $t$ and $t + h$. The forward chord (dashed) and the central chord (accent) against the tangent at $t$ (solid). (b) The error of the two differences for $f(t) = \sin t$ at $t = 1$, against the step $h$, on log-log axes. The error of the forward difference falls as $h$, and the error of the central difference as $h^2$. Below $h \approx 10^{-5}$ the rounding of the computer takes over, and the errors grow again.
:::

The errors follow from the Taylor series of @sec:ser-taylor. For now, take the result. For a small step,
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ \frac{f(t + h) - f(t)}{h} - f'(t) \approx \frac{h}{2}\,f''(t) , \qquad \frac{f(t + h) - f(t - h)}{2h} - f'(t) \approx \frac{h^2}{6}\,f'''(t) . $$ {#eq:ser-difference-errors}
The forward difference has an error in proportion to $h$: halve the step, and the error halves. The central difference has an error in proportion to $h^2$: halve the step, and the error falls by 4. The error of the central difference depends on the third derivative, which is zero for a parabola, so it is exact there. The fall of a body from rest, $y = y_0 - \tfrac12 g t^2$, is a parabola, and the central difference gives its speed with no error from the step.

## Noise and the best step

A real reading has an error of its own. A ruler on a video gives a height to about half a centimetre, and a timer gives a time to its last digit. Call the error of a reading $\delta$. The central difference divides the difference of two readings by $2h$, so a reading error $\delta$ gives an error of about $\delta/h$ in the slope. The smaller the step, the larger this error: two close readings differ by little, and the noise is a large part of that little.

Two errors pull in opposite directions. A large step bends the chord away from the tangent, with an error of about $h^2\lvert f''' \rvert/6$. A small step lets the noise in, with an error of about $\delta/h$. The total is smallest when the two are of the same size, near $h \approx (3\delta/\lvert f''' \rvert)^{1/3}$. A computer has the same problem with its own rounding, with $\delta$ near $10^{-16}$ of the value: @fig:ser-differences b shows the error first fall and then grow again as the step shrinks. @exr:ser-rounding-step finds the best step.

::: example ex:ser-phone-speed (The speed of a falling phone)
You drop a phone from rest onto a cushion and film it with a second phone at 60 frames per second next to a metre rule. Every third frame, \qty{0.05}{s} apart, you read the height of the bottom of the phone above the cushion to the nearest millimetre. Three of the readings are $y_1 = \qty{1.015}{m}$ at $t_1 = \qty{0.40}{s}$, $y_2 = \qty{0.807}{m}$ at $t_2 = \qty{0.45}{s}$ and $y_3 = \qty{0.574}{m}$ at $t_3 = \qty{0.50}{s}$. Find the speed of the phone at $t_2$.

*Estimate.* A body that falls from rest has the speed $g t_2$, about $10 \times 0.45 = 4.5$ metres per second, downward.

*Central difference.* By @eq:ser-central, with $h = \qty{0.05}{s}$,
$$ v = \frac{y_3 - y_1}{2h} = \frac{\qty{0.574}{m} - \qty{1.015}{m}}{\qty{0.10}{s}} = \qty{-4.41}{m/s} . $$
The minus sign says that the height falls: the phone moves down at \qty{4.41}{m/s}.

*Forward difference.* @eq:ser-forward with the readings at \qty{0.45}{s} and \qty{0.50}{s} gives $(y_3 - y_2)/h = \qty{-4.66}{m/s}$. The backward difference, with the readings at \qty{0.40}{s} and \qty{0.45}{s}, gives $(y_2 - y_1)/h = \qty{-4.16}{m/s}$. The phone speeds up, so the forward chord is too steep and the backward chord too shallow. Their mean is the central difference (@fig:ser-phone-drop).

*Check.* For a free fall from rest, $g t_2 = (\const{g})(\qty{0.45}{s}) = \qty{4.41}{m/s}$, the same as the central difference. The forward difference is wrong by $(h/2)g = (\qty{0.025}{s})(\const{g}) = \qty{0.25}{m/s}$, as @eq:ser-difference-errors says. The reading error of half a millimetre gives the central difference an error of about $\qty{0.0005}{m}/\qty{0.05}{s} = \qty{0.01}{m/s}$.
:::

::: figure fig:ser-phone-drop {fig=f3-02-phone-drop width=0.85}
The heights of the falling phone of @ex:ser-phone-speed at three frames, \qty{0.05}{s} apart, on the exact curve $y = \qty{1.80}{m} - \tfrac12 g t^2$. The central chord (accent) is parallel to the tangent at \qty{0.45}{s}; the forward chord (dashed) is steeper.
:::

The second derivative comes from three readings in the same way:
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f''(t) \approx \frac{f(t + h) - 2f(t) + f(t - h)}{h^2} . $$ {#eq:ser-second-difference}
With the readings of @ex:ser-phone-speed, $(0.574 - 2 \times 0.807 + 1.015)/0.05^2 = \qty{-10.0}{m/s^2}$. The true value is $-g = -\const{g}$. The error of 2 percent comes from the rounding of the heights to a millimetre: a reading error $\delta$ gives an error of up to $4\delta/h^2$, here $4 \times 0.0005 / 0.0025 = \qty{0.8}{m/s^2}$. A second derivative from data amplifies the noise much more than a first derivative does. To measure $g$ from a video, fit a parabola to many readings instead (@exr:ser-ball-video).

## The chain rule for a rate

Often you know how a quantity changes with one variable, and that variable changes with time. The chain rule joins the two rates:
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \frac{\mathrm{d}f}{\mathrm{d}x} \, \frac{\mathrm{d}x}{\mathrm{d}t} . $$ {#eq:ser-chain}
Read it as a product of two rates. If the temperature of the air falls by \qty{6.5}{K} for each kilometre of height, and a balloon rises at \qty{5}{m/s}, the balloon feels the temperature fall at $(\qty{6.5}{K/km})(\qty{0.005}{km/s}) = \qty{0.033}{K/s}$, about \qty{2}{K} each minute.

::: example ex:ser-lift-pressure (The barometer of a phone in a lift)
<!-- phb:allow U003 p is the pressure here, not a dipole moment -->
A phone in a lift reads the air pressure with its barometer. In still air, the pressure falls with the height $z$ at the rate $\mathrm{d}p/\mathrm{d}z = -\rho g$, where $\rho = \qty{1.20}{kg/m^3}$ is the density of the air. The lift rises at the steady speed $v = \qty{3.0}{m/s}$. At what rate does the reading fall? How much does it fall in a ride of \qty{90}{m}?

*Estimate.* The pressure falls by about $(\qty{1.2}{kg/m^3})(\qty{10}{m/s^2}) = \qty{12}{Pa/m}$ of height, and the lift rises \qty{3}{m} each second, so about \qty{36}{Pa} each second.

*Chain rule.* By @eq:ser-chain,
<!-- phb:allow U003 p is the pressure here, not a dipole moment -->
$$ \frac{\mathrm{d}p}{\mathrm{d}t} = \frac{\mathrm{d}p}{\mathrm{d}z}\,\frac{\mathrm{d}z}{\mathrm{d}t} = -\rho g v = -(\qty{1.20}{kg/m^3})(\const{g})(\qty{3.0}{m/s}) = \qty{-35.3}{Pa/s} . $$
The ride of \qty{90}{m} takes \qty{30}{s} (@fig:ser-lift-pressure), and the pressure falls by $(\qty{1.20}{kg/m^3})(\const{g})(\qty{90}{m}) = \qty{1059}{Pa}$, about \qty{10.6}{hPa}.

*Check.* The units: $\mathrm{kg\,m^{-3}} \cdot \mathrm{m\,s^{-2}} \cdot \mathrm{m\,s^{-1}} = \mathrm{kg\,m^{-1}\,s^{-3}} = \mathrm{Pa\,s^{-1}}$. The pressure at sea level is about \qty{1013}{hPa}, so the ride changes it by 1 percent. The app phyphox [@staacks2018] shows the pressure to \qty{0.01}{hPa}, so a ride of one floor is easy to see. Read the other way, the rate of the pressure gives the speed of the lift.
:::

::: figure fig:ser-lift-pressure {fig=f3-02-lift-pressure width=0.85}
The model of @ex:ser-lift-pressure: the pressure that a phone reads in a lift that rises \qty{90}{m} at \qty{3.0}{m/s}, against the time. The slope of the straight part is $-\rho g v = \qty{-35.3}{Pa/s}$ (accent). At the start and the end the lift speeds up and slows down, and the curve bends.
:::

::: check chk:ser-rates
1. A cyclist is at $x = \qty{0}{m}$, \qty{12.0}{m} and \qty{26.0}{m} at $t = \qty{0}{s}$, \qty{2}{s} and \qty{4}{s}. Find her speed at \qty{2}{s} by the central difference, and her acceleration by @eq:ser-second-difference.
2. With $h = 0.1$, find the forward and the central difference of $e^x$ at $x = 0$. Compare their errors with @eq:ser-difference-errors.
3. A balloon of radius $r$ grows at \qty{2}{mm/s}. At what rate does its volume grow when $r = \qty{10}{cm}$?
:::
