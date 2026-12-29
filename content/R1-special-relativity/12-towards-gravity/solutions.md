---
title: Solutions
---

## Check yourself

::: answer chk:eqv-ready
1. The rapidity is $g\tau/c = 0.5/0.9684 = 0.516$, and by @der:lrt-rocket the speed is $\tanh 0.516 = 0.475$, or $0.475c$.
2. By @eq:dop-series the fraction is $v/c = 30/(2.998 \times 10^8) = 1.0 \times 10^{-7}$.
3. By @eq:pst-gamma-small it runs slow by $v^2/(2c^2) = 3900^2/(2 \times 8.988 \times 10^{16}) = 8.5 \times 10^{-11}$.
4. On the table it reads $g$, about \qty{9.8}{m/s^2}, upward. While it falls freely it reads zero.
:::

::: answer chk:eqv-acceleration
1. At $0.6c$, $\gamma = 1.25$ and $\gamma^3 = 1.95$. By @eq:eqv-proper-acceleration the proper acceleration is \qty{1.95e15}{m/s^2}.
2. At $0.8c$, $\gamma = 5/3$ and $\gamma^2 = 2.78$. The accelerometer reads \qty{2.78e17}{m/s^2}, toward the centre.
3. After one year of the Earth, $gt/c = 1/0.9684 = 1.033$. By @eq:eqv-speed, $v/c = 1.033/\sqrt{1 + 1.033^2} = 0.718$, so $0.718c$.
4. The last message leaves the Earth at $c/(10g) = 0.09684$ year, or 35.4 days, after the start.
:::

::: answer chk:eqv-principle
1. Both read $g$, about \qty{9.8}{m/s^2}, toward the ceiling. No: by the equivalence principle no measurement in a small room tells the two cases apart.
2. Light takes $30/(2.998 \times 10^8) = \qty{1.0e-7}{s}$ to cross. In that time it falls $\frac{1}{2}gt^2 = 0.5 \times 9.81 \times (1.0 \times 10^{-7})^2 = \qty{4.9e-14}{m}$.
3. No. Take a frame that falls with the station and does not turn, and let the pen go at rest in it. At \qty{50}{m} from the centre the tidal pull is about \qty{1.3e-4}{m/s^2}, so the pen moves \qty{0.23}{m} in the first minute. It drifts off and hits a wall long before an hour has passed. A constant pull would give $\frac{1}{2} \times 1.3 \times 10^{-4} \times 3600^2$, about \qty{840}{m}, in an hour. Over so long a time that is only a rough figure, since the pull changes as the pen moves. The station also turns once in each orbit, and relative to its walls the pull outward is $3GM_E d/r^3$, about \qty{1.9e-4}{m/s^2}.
4. Small effects grow with time. A drift of $\frac{1}{2}at^2$, from a small tidal pull $a$, becomes large if one waits long enough, as in question 3.
:::

::: answer chk:eqv-clocks
1. The light comes down by $h = \qty{30}{m}$. By @eq:eqv-rocket-shift the floor receives it higher by $gh/c^2 = 9.81 \times 30/(8.988 \times 10^{16}) = 3.27 \times 10^{-15}$. That is $4.74 \times 10^{14} \times 3.27 \times 10^{-15} = \qty{1.55}{Hz}$ more.
2. The rate differs by $9.81 \times 1.7/(8.988 \times 10^{16}) = 1.86 \times 10^{-16}$. Over 80 years, \qty{2.52e9}{s}, the head clock gains \qty{4.7e-7}{s}, about half a microsecond.
3. The rate differs by $9.81 \times 300/(8.988 \times 10^{16}) = 3.27 \times 10^{-14}$. Over 10 days, \qty{8.64e5}{s}, the clock gains \qty{2.8e-8}{s}, or \qty{28}{ns}.
4. Rays that climb arrive with a lower frequency than the line of the absorber. A source that moves toward the absorber raises their frequency by the Doppler effect, and at the right speed brings them back onto the line.
:::

::: answer chk:eqv-gps
1. By @eq:eqv-shift the rate differs by $9.81 \times 8800/(8.988 \times 10^{16}) = 9.6 \times 10^{-13}$. In a day of \qty{86400}{s} the clock gains \qty{83}{ns}.
2. The height gives \qty{47.2}{\micro s} and the speed takes away \qty{6.5}{\micro s}, so the net gain is \qty{40.7}{\micro s} a day.
3. At $r = R$ the bracket of @eq:eqv-orbit is $1/R - 3/(2R) = -1/(2R)$. So the rate is $-GM_E/(2Rc^2) = -4.435 \times 10^{-3}/(2 \times 6.371 \times 10^6) = -3.48 \times 10^{-10}$. In a day that is \qty{-30}{\micro s}.
4. The rule $gh/c^2$ assumes that $g$ is the same at all heights. Over the \qty{22.5}{m} of the tower it changes by seven parts in a million. Over the \qty{20200}{km} up to GPS it falls to 0.06 of its value at the ground, so the rule overstates the gain by four times.
:::

::: answer chk:eqv-r2
1. By @eq:eqv-light-tilt, $\alpha = 9.81 \times 30/(8.988 \times 10^{16}) = 3.27 \times 10^{-15}$ radian.
2. The bend goes as $1/b$, so it is half the bend at the edge, $0.875/2 = 0.438$ arcsecond. General relativity gives twice that, 0.875 arcsecond.
3. $\theta = 2 \times 1.327 \times 10^{20}/((8.988 \times 10^{16}) \times (6.371 \times 10^6)) = 4.635 \times 10^{-4}$ radian, which is 95.6 arcseconds. General relativity gives 191 arcseconds.
4. Each ball falls toward the centre of the Earth, along its own line. A frame that falls with one ball keeps that ball at rest, but the other ball falls along a different line and moves toward it. No single frame follows both lines.
:::

::: answer chk:eqv-fall-lab
1. $T = \sqrt{2 \times 0.60/9.81} = \qty{0.350}{s}$. At 200 readings a second, about 70 readings lie below $g/2$.
2. Zero. The phone is at rest for a moment, so the air does not push it, and only gravity acts on it.
3. $g = 2 \times 1.00/0.445^2 = \qty{10.1}{m/s^2}$, too high by 3 per cent. A crossing was found late at the start or early at the end.
4. The air pushes with the force $\tfrac{1}{2}\rho C_\mathrm{d} A v^2$, which grows as the phone speeds up. The reading is this push for each kilogram, $kv^2$.
:::

## Exercises

::: answer exr:eqv-ring-electron
(a) $\gamma = 5870$. (b) \qty{8.99e14}{m/s^2}. (c) \qty{3.10e22}{m/s^2}.
:::

::: solution exr:eqv-ring-electron
(a) $\gamma = E/(mc^2) = 3000/0.511 = 5870$.

(b) The electron moves at $c$ to better than one part in $10^7$. Its acceleration toward the centre is $v^2/r = (2.998 \times 10^8)^2/100 = \qty{8.99e14}{m/s^2}$.

(c) The acceleration is at right angles to the motion. By @eq:eqv-proper-acceleration the proper acceleration is $\gamma^2 = 3.45 \times 10^7$ times larger, \qty{3.10e22}{m/s^2}.
:::

::: answer exr:eqv-linac
(a) \qty{3.52e18}{m/s^2}, about $3.6 \times 10^{17}\,g$. (b) \qty{3.5e9}{m/s^2}. (c) About \qty{12}{m/s}.
:::

::: solution exr:eqv-linac
(a) In the frame in which the electron is at rest for a moment, the field is the same \qty{20}{MV/m}. There the force is $eE$ and Newton's law holds. So the proper acceleration is $eE/m = 1.602 \times 10^{-19} \times 2.0 \times 10^7/(9.109 \times 10^{-31}) = \qty{3.52e18}{m/s^2}$. Divided by $g$, it is $3.6 \times 10^{17}$.

(b) By @eq:eqv-proper-acceleration the acceleration in the laboratory is the proper acceleration divided by $\gamma^3 = 10^9$. That gives \qty{3.5e9}{m/s^2}.

(c) The electron crosses \qty{1}{m} in $1/c = \qty{3.34e-9}{s}$. Its speed grows by $3.5 \times 10^9 \times 3.34 \times 10^{-9}$, about \qty{12}{m/s}. Its energy grows by \qty{20}{MeV} in the same metre, nearly all of it as a larger $\gamma$.
:::

::: answer exr:eqv-simultaneity
(a) $v = c\tanh\phi = c\,ct/X$. (b) The line passes through the event $X = 0$, $t = 0$. (c) The distance is $c^2/g$.
:::

::: solution exr:eqv-simultaneity
(a) By @der:lrt-rocket the speed is $c\tanh\phi$. The world line gives $\tanh\phi = \sinh\phi/\cosh\phi = ct/X$. So $v = c\,ct/X$.

(b) Let the rocket be at the event $(X_1, ct_1)$. The space axis of its frame is the line $ct - ct_1 = \beta(X - X_1)$, with $\beta = ct_1/X_1$ from (a). At $X = 0$ this gives $ct = ct_1 - (ct_1/X_1)X_1 = 0$. So the line passes through the event $X = 0$, $t = 0$.

(c) Along this line the time of the rocket's frame is constant, so the distance in that frame is the interval of @eq:std-interval. From the event at zero to the rocket it is $\sqrt{X_1^2 - c^2t_1^2} = c^2/g$ by @eq:eqv-hyperbola. The same holds at each $\tau$.
:::

::: answer exr:eqv-andromeda
(a) $\gamma = 1.29 \times 10^6$. (b) 28.6 years. (c) About 2,500,002 years.
:::

::: solution exr:eqv-andromeda
(a) The energy of the rocket grows by $mg$ for each metre, so $\gamma = 1 + x/(c^2/g)$. At the middle, $x = 1.25 \times 10^6$ light years, and $\gamma = 1 + 1.25 \times 10^6/0.9684 = 1.29 \times 10^6$.

(b) By @der:lrt-rocket, $\gamma = \cosh(g\tau/c)$. For large $\gamma$, $g\tau/c = \ln(2\gamma) = \ln(2.58 \times 10^6) = 14.76$. So half the trip takes $0.9684 \times 14.76 = 14.3$ years of the crew, and the whole trip 28.6 years.

(c) By @eq:lrt-rocket, $t = (c/g)\sinh(g\tau/c)$, and for large $\gamma$, $\sinh$ is nearly $\cosh$. So half the trip takes $0.9684 \times 1.29 \times 10^6$ years, $1.25 \times 10^6$ years and about one year more. The whole trip takes about 2,500,002 years. The rocket moves at nearly $c$ for all but the first and last years.
:::

::: answer exr:eqv-late-message
(b) For $t_e = 0.5$ year: $t = 0.767$ year, crew 0.703 year. For $t_e = 0.9$ year: $t = 6.82$ years, crew 2.57 years. (c) The time grows without limit.
:::

::: solution exr:eqv-late-message
(a) Write $a = c/g$ and measure distance in light years and time in years, so $c = 1$. The message leaves $X = a$ at $t_e$, so it runs on $X = a + t - t_e$. It meets the rocket where $(a + t - t_e)^2 - t^2 = a^2$. Expand: $(a - t_e)^2 + 2t(a - t_e) = a^2$. So $t = [a^2 - (a - t_e)^2]/[2(a - t_e)] = t_e(2a - t_e)/[2(a - t_e)]$.

(b) For $t_e = 0.5$, $t = 0.5 \times 1.4368/(2 \times 0.4684) = 0.767$ year. The crew's time is $a \operatorname{arsinh}(t/a) = 0.9684 \times \operatorname{arsinh} 0.792 = 0.703$ year. For $t_e = 0.9$, $t = 0.9 \times 1.0368/(2 \times 0.0684) = 6.82$ years, and the crew's time is $0.9684 \times \operatorname{arsinh} 7.04 = 2.57$ years.

(c) The denominator $a - t_e$ goes to zero, so the message arrives later and later. A message sent at $c/g$ or after never arrives: it runs along the horizon of @fig:eqv-hyperbola or behind it.
:::

::: answer exr:eqv-rocket-laser
(a) Lower by \qty{5.46}{Hz}, a fraction of $1.09 \times 10^{-14}$. (b) \qty{0.34}{\micro s}.
:::

::: solution exr:eqv-rocket-laser
(a) The light climbs, so the detector sees a lower frequency. The fraction is $gh/c^2 = 9.81 \times 100/(8.988 \times 10^{16}) = 1.0915 \times 10^{-14}$. The shift is $5.0 \times 10^{14} \times 1.0915 \times 10^{-14} = \qty{5.46}{Hz}$.

(b) By @eq:eqv-clock-rate the top clock runs fast by the same fraction. In a year, \qty{3.156e7}{s}, it gains \qty{3.4e-7}{s}.
:::

::: answer exr:eqv-tower-down
(a) Higher, by $2.46 \times 10^{-15}$. (b) Away from the absorber, at \qty{0.74}{\micro m/s}.
:::

::: solution exr:eqv-tower-down
(a) The rays fall, and by @eq:eqv-shift with $-h$ in place of $h$ they arrive higher by $gh/c^2 = 9.81 \times 22.5/(8.988 \times 10^{16}) = 2.46 \times 10^{-15}$.

(b) A source that moves away lowers the frequency by $v/c$ (@eq:dop-series). It must move at $v = gh/c = 9.81 \times 22.5/(2.998 \times 10^8) = \qty{7.4e-7}{m/s}$.
:::

::: answer exr:eqv-sun
(a) Lower by $2.12 \times 10^{-6}$. (b) \qty{636}{m/s}. (c) By \qty{1.11}{pm}, to longer wavelength.
:::

::: solution exr:eqv-sun
(a) Far from the Sun, $1/r$ is zero. So @eq:eqv-potential gives $GM_\odot/(Rc^2) = 1.327 \times 10^{20}/(6.957 \times 10^8 \times 8.988 \times 10^{16}) = 2.12 \times 10^{-6}$. A clock on the Sun runs slow by this fraction, and light from it arrives lower by the same fraction.

(b) The Doppler shift is $v/c$, so $v = 2.12 \times 10^{-6} \times 2.998 \times 10^8 = \qty{636}{m/s}$.

(c) The wavelength grows by the same fraction, $525.0 \times 2.12 \times 10^{-6} = \qty{1.11e-3}{nm}$, or \qty{1.11}{pm}. The motions of the gas at the surface of the Sun shift the lines by similar amounts, which makes the measurement hard.
:::

::: answer exr:eqv-long-rocket
(a) $c^2/X_0$. (b) $X_0(\phi_2 - \phi_1)/c$. (c) The ratio of the clocks is $(c^2/g + h)/(c^2/g) = 1 + gh/c^2$. (d) It is less than $g$ by \qty{1.1e-13}{m/s^2}.
:::

::: hint exr:eqv-long-rocket
In @eq:eqv-hyperbola the number on the right is $(c^2/g)^2$; read off $g$ for the hyperbola with $X_0$. For (b), write the world line with the rapidity $\phi$ and find $d\tau$ from the interval.
:::

::: solution exr:eqv-long-rocket
(a) @eq:eqv-hyperbola is the world line of a body with the proper acceleration $g$, and its right side is $(c^2/g)^2$. The world line with $X_0$ has $X_0$ in place of $c^2/g$. So its proper acceleration is $c^2/X_0$.

(b) Write the world line as $X = X_0\cosh\phi$, $ct = X_0\sinh\phi$. Then $dX = X_0\sinh\phi\,d\phi$ and $c\,dt = X_0\cosh\phi\,d\phi$. The time of the clock is $c\,d\tau = \sqrt{c^2dt^2 - dX^2} = X_0\,d\phi$. So between the rapidities $\phi_1$ and $\phi_2$ the clock counts $X_0(\phi_2 - \phi_1)/c$.

(c) The rapidity of the rocket's frame is the same at the floor and the top, since both lie on the same line of simultaneity. The floor has $X_0 = c^2/g$ and the top $X_0 = c^2/g + h$. Between the same two lines, by (b), the clocks count in the ratio $(c^2/g + h)/(c^2/g) = 1 + gh/c^2$. This holds for any $h$.

(d) By (a) the top has the proper acceleration $c^2/(c^2/g + h) = g/(1 + gh/c^2)$. For $h = \qty{100}{m}$, $gh/c^2 = 1.09 \times 10^{-14}$. So the top accelerates less than the floor by $1.09 \times 10^{-14} \times 9.81 = \qty{1.1e-13}{m/s^2}$.
:::

::: answer exr:eqv-geostationary
(a) \qty{51.1}{\micro s}. (b) \qty{4.5}{\micro s}. (c) \qty{46.5}{\micro s}.
:::

::: solution exr:eqv-geostationary
(a) By @eq:eqv-potential the rate gained is $4.435 \times 10^{-3} \times (1/(6.371 \times 10^6) - 1/(4.2164 \times 10^7)) = 5.91 \times 10^{-10}$. In a day that is \qty{51.1}{\micro s}.

(b) The rate lost is $GM_E/(2rc^2) = 4.435 \times 10^{-3}/(2 \times 4.2164 \times 10^7) = 5.26 \times 10^{-11}$, or \qty{4.5}{\micro s} a day. The speed is \qty{3.07}{km/s}.

(c) The net rate gained is $5.909 \times 10^{-10} - 0.526 \times 10^{-10} = 5.383 \times 10^{-10}$. In a day the clock gains \qty{46.5}{\micro s}.
:::

::: answer exr:eqv-orbit-far
(a) $r = 3R/2$. (b) $3GM_E/(2rc^2)$. (c) $2.50 \times 10^{-10}$.
:::

::: solution exr:eqv-orbit-far
(a) The bracket of @eq:eqv-orbit, $1/R - 3/(2r)$, is zero at $r = 3R/2$.

(b) By @eq:eqv-potential with $r$ in place of $R$ and the far clock at infinity, a clock at rest at $r$ runs slow by $GM_E/(rc^2)$ against the far clock. The speed of the orbit, with $v^2 = GM_E/r$, takes away $v^2/(2c^2) = GM_E/(2rc^2)$ more. The sum is $3GM_E/(2rc^2)$.

(c) For GPS, $3 \times 4.435 \times 10^{-3}/(2 \times 2.656 \times 10^7) = 2.50 \times 10^{-10}$. The ground clock runs slow against the far clock by $GM_E/(Rc^2) = 6.96 \times 10^{-10}$. The difference, $6.96 \times 10^{-10} - 2.50 \times 10^{-10} = 4.46 \times 10^{-10}$, is the rate of @eq:eqv-orbit, \qty{38.5}{\micro s} a day.
:::

::: answer exr:eqv-thrown-clock
(b) \qty{3.8e-16}{s}. (c) The thrown clock.
:::

::: hint exr:eqv-thrown-clock
With $h = ut - \frac{1}{2}gt^2$ and $v = u - gt$, compute $\int_0^T h\,dt$ and $\int_0^T v^2\,dt$ for $T = 2u/g$.
:::

::: solution exr:eqv-thrown-clock
(a) At the height $h$ the thrown clock runs fast by $gh/c^2$ (@eq:eqv-clock-rate). At the speed $v$ it runs slow by $v^2/(2c^2)$ (@eq:pst-gamma-small). Both are small, so the rates add. Over the flight it gains the integral of $(gh - \frac{1}{2}v^2)/c^2$.

(b) The flight lasts $T = 2u/g$. The height term is $g\int_0^T (ut - \frac{1}{2}gt^2)\,dt = g(uT^2/2 - gT^3/6) = 2u^3/(3g)$. The speed term is $\frac{1}{2}\int_0^T (u - gt)^2\,dt = u^3/(3g)$. The gain is $u^3/(3gc^2)$. For $u = \qty{10}{m/s}$, it is $1000/(3 \times 9.81 \times 8.988 \times 10^{16}) = \qty{3.8e-16}{s}$, in a flight of \qty{2.04}{s} that rises \qty{5.10}{m}.

(c) The thrown clock falls freely, so by the equivalence principle it is the inertial one. The clock held at the height of the throw is pushed up by a hand all the time. As with the twins of Chapter 6, the inertial clock between two events counts the most time.
:::

::: answer exr:eqv-earth-light
(a) $1.392 \times 10^{-9}$ radian. (b) $2.78 \times 10^{-9}$ radian.
:::

::: solution exr:eqv-earth-light
(a) By @eq:eqv-sun-half with $M = M_E$ and $b = R$,

$$
\theta = \frac{2 \times 3.986 \times 10^{14}}{(8.988 \times 10^{16}) \times (6.371 \times 10^6)} = 1.392 \times 10^{-9} .
$$

The bend is $1.392 \times 10^{-9}$ radian, which is $2.87 \times 10^{-4}$ arcsecond.

(b) General relativity gives twice as much, $2.78 \times 10^{-9}$ radian.
:::

::: answer exr:eqv-jupiter
(a) $3.943 \times 10^{-8}$ radian. (b) 16.3 milliarcseconds. (c) \qty{7.49e10}{m}, which is 108 solar radii.
:::

::: solution exr:eqv-jupiter
(a) By @eq:eqv-sun-half with $b$ the radius of Jupiter,

$$
\theta = \frac{2 \times 1.26687 \times 10^{17}}{(8.988 \times 10^{16}) \times (7.1492 \times 10^7)} = 3.943 \times 10^{-8} .
$$

(b) General relativity gives twice as much, $7.886 \times 10^{-8}$ radian. Times \num{206265} that is 0.0163 arcsecond, or 16.3 milliarcseconds.

(c) The bend of general relativity by the Sun is $4GM_\odot/(c^2 b)$. With $GM_\odot/c^2 = \qty{1476}{m}$ it equals $7.886 \times 10^{-8}$ for $b = 4 \times 1476/(7.886 \times 10^{-8}) = \qty{7.49e10}{m}$. Divided by \qty{6.957e8}{m}, that is 108 solar radii. The bend goes as $M/b$, and the Sun has 1048 times the mass of Jupiter.
:::

::: answer exr:eqv-ball-pair
(a) \qty{3.14}{\micro m}. (b) \qty{1.54e-6}{m/s^2}, and again \qty{3.14}{\micro m}.
:::

::: solution exr:eqv-ball-pair
(a) The lines of the two balls meet at the centre of the Earth. So the gap is in proportion to the distance from the centre. After a fall of $h$ the gap is $d(R - h)/R$, smaller by $dh/R = 1.00 \times 20.0/(6.371 \times 10^6) = \qty{3.14e-6}{m}$.

(b) Each ball is at the distance $d/2$ from the middle, and its pull $g$ points to the centre of the Earth. The part of the pull toward the middle is $g(d/2)/R$. So each ball moves toward the other at $gd/R = 9.81 \times 1.00/(6.371 \times 10^6) = \qty{1.54e-6}{m/s^2}$. The fall lasts $t = \sqrt{2h/g} = \qty{2.02}{s}$. In that time the gap shrinks by $\tfrac{1}{2}(gd/R)t^2 = 0.5 \times 1.54 \times 10^{-6} \times 4.08 = \qty{3.14e-6}{m}$.

(c) With $t^2 = 2h/g$, the result of (b) is $\tfrac{1}{2}(gd/R)(2h/g) = dh/R$, the result of (a).
:::

::: answer exr:eqv-corpuscle
(a) $p_\perp = 2GMm/(bc)$, and the bend is $p_\perp/(mc) = 2GM/(c^2 b)$. (b) No. (c) Faster than $c$ by 2.1 parts in a million, so yes.
:::

::: hint exr:eqv-corpuscle
The part of the pull across the path is $GMmb/r^3$, with $r^2 = b^2 + x^2$ and $x = ct$. In the integral over $x$, put $x = b\tan u$.
:::

::: solution exr:eqv-corpuscle
(a) Put the time zero at the point nearest the Sun, so that the particle is at $x = ct$. The part of the pull across the path is $GMmb/(b^2 + x^2)^{3/2}$. The sideways momentum is the integral of this force over the time. With $dt = dx/c$,

$$
p_\perp = \frac{GMmb}{c} \int_{-\infty}^{\infty} \frac{dx}{(b^2 + x^2)^{3/2}} .
$$

Put $x = b\tan u$, so that $dx = b\,du/\cos^2 u$ and $b^2 + x^2 = b^2/\cos^2 u$. The integrand becomes $\cos u\,du/b^2$, and $u$ runs from $-\pi/2$ to $\pi/2$. The integral is $2/b^2$, so $p_\perp = 2GMm/(bc)$. The momentum along the path is $mc$. So the bend is $p_\perp/(mc) = 2GM/(c^2 b)$.

(b) The mass cancels, as for every body that falls by Newton's law. Light of any colour, or a particle of any mass, gets the same bend.

(c) By energy, $\tfrac{1}{2}v^2 - GM/b = \tfrac{1}{2}c^2$ at the point nearest the Sun. So $v^2 = c^2(1 + 2GM/(c^2 b))$, and $v$ exceeds $c$ by the fraction $GM/(c^2 b) = 1476/(6.957 \times 10^8) = 2.1 \times 10^{-6}$. The change of speed alters the bend only by a part of this order, so the approximation is good. By Newton's mechanics the particle would move faster than light near the Sun, which relativity forbids. Johann von Soldner found the half value in this way, in a paper published in the first years of the nineteenth century [@will2014].
:::

::: answer exr:eqv-fall-time
(a) \qty{0.404}{s}. (b) About 81. (c) \qty{0.59}{m/s^2}.
:::

::: solution exr:eqv-fall-time
(a) $T = \sqrt{2h/g} = \sqrt{2 \times 0.80/9.81} = \qty{0.404}{s}$.

(b) At 200 a second there are $0.404 \times 200 = 80.8$ readings, so 80 or 81, about 81.

(c) At the end of the fall $v^2 = 2gh = \qty{15.7}{m^2/s^2}$. The reading is $kv^2 = 0.0375 \times 15.7 = \qty{0.59}{m/s^2}$, 6 per cent of $g$.
:::

::: answer exr:eqv-toss
(a) \qty{0.40}{s}. (b) \qty{1.98}{m/s}, reading \qty{0.15}{m/s^2}. (c) Only the air pushes the phone in the air. Its small push points down on the way up and up on the way down.
:::

::: solution exr:eqv-toss
(a) The phone rises \qty{0.20}{m} in $\sqrt{2 \times 0.20/9.81} = \qty{0.202}{s}$, and falls back in the same time. It is in the air for \qty{0.404}{s}.

(b) It leaves the hand at $v = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 0.20} = \qty{1.98}{m/s}$. Then it reads $kv^2 = 0.0375 \times 1.98^2 = \qty{0.147}{m/s^2}$.

(c) The accelerometer reads the push of everything but gravity, for each kilogram. Once the phone leaves the hand, only the air pushes it. The phone slows down on the way up because gravity pulls it, and gravity does not show in the reading. The air pushes against the motion, so down on the way up and up on the way down. The absolute value is about the same in both directions, at the same speed.
:::
