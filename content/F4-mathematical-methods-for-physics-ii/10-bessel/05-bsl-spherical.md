---
title: Spheres
---

Hold a basketball in one hand and tap it with a metal rod. Instead of the dull thump of a bounce, it pings, and the ring lasts a second or more. The ring is the air inside the ball. It sounds like the air in a bottle, and its notes are set by the zeros of a new family of functions, close cousins of $J_n$.

## The radial equation in a sphere

Sound in still air obeys the wave equation for the pressure, $p_{tt} = c^2\nabla^2p$. A mode with the frequency $\omega$ solves the Helmholtz equation $\nabla^2p + k^2p = 0$, with $k = \omega/c$. In a sphere, use the Laplacian of @eq:lgd-laplacian. Try a product $p = R(r)\,Y_\ell^m(\theta, \varphi)$ of a radial part and a spherical harmonic of @eq:lgd-ylm. The angle part works as it did for the potential in Chapter 9, and it gives $\ell(\ell + 1)$. What is left is the radial equation
$$ R'' + \frac{2}{r}R' + \left(k^2 - \frac{\ell(\ell + 1)}{r^2}\right)R = 0 . $$ {#eq:bsl-spherical-radial}
It differs from @eq:bsl-radial in one place: the $2/r$ in front of $R'$. That factor comes from the area of a sphere, which grows as $r^2$, where a circle grows as $r$.

Start with $\ell = 0$, the modes that look the same in every direction. Put $R = u/r$. Then $R'' + (2/r)R' = u''/r$, and the equation becomes $u'' + k^2u = 0$. So $u = \sin kr$ or $\cos kr$. Only the sine keeps $R$ finite at the centre, and
$$ R = \frac{\sin kr}{kr} . $$
The same trick works for any $\ell$ with a different factor. Put $R = v/\sqrt{kr}$ and $x = kr$. A short calculation turns @eq:bsl-spherical-radial into Bessel's equation of the order $\ell + \tfrac{1}{2}$, since $\ell(\ell + 1) + \tfrac{1}{4} = (\ell + \tfrac{1}{2})^2$. The solution that is finite at the centre is the spherical Bessel function
$$ j_\ell(x) = \sqrt{\frac{\pi}{2x}}\,J_{\ell + 1/2}(x) , \qquad j_0(x) = \frac{\sin x}{x} , \qquad j_1(x) = \frac{\sin x}{x^2} - \frac{\cos x}{x} . $$ {#eq:bsl-spherical}
The value of $j_0$ agrees with $J_{1/2}$ of @sec:bsl-functions. Each next one follows from the last by $j_{\ell+1} = (\ell/x)\,j_\ell - j_\ell'$. So all of them are sines and cosines over powers of $x$, with no new series to sum (@fig:bsl-spherical).

::: figure fig:bsl-spherical {fig=f4-10-spherical width=1}
The spherical Bessel functions $j_0$ (accent), $j_1$ and $j_2$ (thinner), from $x = 0$ to $15$, with the curves $\pm 1/x$ (dashed), the height that all of them approach far out. $j_0$ starts at $1$ and has its zeros at $\pi$, $2\pi$, $3\pi$ and $4\pi$ (dots). The others start at $0$, and each stays small near the centre for longer.
:::

Far from the centre the term with the lowest power of $x$ in its denominator is the largest, and
$$ j_\ell(x) \approx \frac{1}{x}\,\sin\left(x - \frac{\ell\pi}{2}\right) , \qquad x \gg 1 . $$
The height falls as $1/x$, faster than the $1/\sqrt{x}$ of @eq:bsl-large. The reason is the same as on the pond. A wave that spreads from the centre carries its energy over a sphere of area $4\pi r^2$, so the square of its height falls as $1/r^2$.

## The air in a ball

The wall of a ball is rigid enough that the air cannot move through it. The air next to the wall can only slide along it. Newton's law for a small parcel of air reads $\rho\,\partial v/\partial t = -\partial p/\partial r$, where $v$ is its outward speed. So $v = 0$ at the wall means $\partial p/\partial r = 0$ there. For a ball of inner radius $a$ the modes are
$$ p = j_\ell\!\left(\frac{z_{\ell,k}\,r}{a}\right)Y_\ell^m(\theta, \varphi) , \qquad j_\ell'(z_{\ell,k}) = 0 , \qquad f_{\ell,k} = \frac{z_{\ell,k}\,c}{2\pi a} . $$ {#eq:bsl-ball}
The frequency does not depend on $m$. The $2\ell + 1$ modes with the same $\ell$ and $k$ differ only in how they are turned. Their pressure patterns are the spherical harmonics of Chapter 9, carried out to the wall.

For $\ell = 0$ the condition is $j_0' = (x\cos x - \sin x)/x^2 = 0$, or $\tan x = x$. Its first root after $0$ is $4.4934$. The root at $0$ itself is a steady pressure, the same everywhere, and not a mode. The first zeros of $j_\ell'$, in order of size, are
$$ z_{1,1} = 2.0816 , \qquad z_{2,1} = 3.3421 , \qquad z_{0,1} = 4.4934 , \qquad z_{3,1} = 4.5141 , \qquad z_{4,1} = 5.6467 . $$
The lowest mode is not the one that looks the same in every direction. It has $\ell = 1$: the air sloshes from one side of the ball to the other. The pressure rises on one side as it falls on the other, and a plane through the centre stays at the mean pressure (@fig:bsl-ball-modes). The mode with $\ell = 0$ breathes in and out from the centre. Its frequency is $4.4934/2.0816 = 2.16$ times as high, more than an octave.

::: figure fig:bsl-ball-modes {fig=f4-10-ball-modes width=1}
The pressure in a cut through a ball of air for three modes of @eq:bsl-ball: above the mean pressure (accent) and below it (grey) at one moment, with the surfaces of mean pressure as thin lines. (a) $\ell = 1$, $z = 2.0816$: the air sloshes from top to bottom, and the plane through the centre stays at the mean. (b) $\ell = 2$, $z = 3.3421$: two cones split the ball into three parts. (c) $\ell = 0$, $z = 4.4934$: the ball breathes, with a sphere of mean pressure at $0.699\,a$.
:::

The sphere of mean pressure of the breathing mode sits where $j_0$ is zero, at $z_{0,1}r/a = \pi$. That is $r = (\pi/4.4934)\,a = 0.699\,a$.

::: example ex:bsl-basketball (The ring of a basketball)
A basketball is made with a circumference of 29.5 to 30 inches, so its outer radius is \qty{12.0}{cm}. Its wall is about \qty{0.4}{cm} thick. Take the speed of sound inside as \qty{343}{m/s}. Find the three lowest frequencies of the air in the ball, and compare them with the measured \qty{963}{Hz}, \qty{1565}{Hz} and \qty{2111}{Hz} [@russell2010].

*Estimate.* The air sloshes across a diameter of about \qty{23}{cm}. If the diameter held half a wavelength, as in a pipe closed at both ends, the wavelength would be \qty{46}{cm} and the frequency $343/0.46 \approx \qty{750}{Hz}$. A ball is not a pipe, so this sets only the scale: several hundred hertz up to about a kilohertz.

*Solution.* The inner radius is $a = 12.0 - 0.4 = \qty{11.6}{cm}$. By @eq:bsl-ball, $c/(2\pi a) = 343/(2\pi\times 0.116) = \qty{470.6}{Hz}$. Times the zeros, the three lowest frequencies are
$$ f_{1,1} = \qty{980}{Hz} , \qquad f_{2,1} = \qty{1573}{Hz} , \qquad f_{0,1} = \qty{2115}{Hz} . $$
They lie \qty{1.8}{\%}, \qty{0.5}{\%} and \qty{0.2}{\%} above the measured values.

*Check.* The air in a ball is pumped to about one and a half times the pressure outside. That does not change $c$. For an ideal gas $c = \sqrt{\gamma RT/M}$ depends on the temperature, not on the pressure. A gym at \qty{10}{°C} instead of \qty{20}{°C} would lower every frequency by \qty{1.7}{\%}.
:::

The measured ring has more than fifty peaks below \qty{12}{kHz}. The 24 lowest, listed in the paper, all match @eq:bsl-ball within \qty{2}{\%} (@fig:bsl-basketball). Many of the higher peaks come as close groups of two to four. A perfect sphere would give the $2\ell + 1$ modes of one $\ell$ the same frequency. A real ball is a little out of round, and the modes split apart by up to a few tens of hertz [@russell2010]. The broad peaks between \qty{400}{Hz} and \qty{600}{Hz} are the rubber shell itself. In its lowest mode the ball grows tall and narrow, then short and wide.

::: figure fig:bsl-basketball {fig=f4-10-basketball width=1}
The ring of a basketball of inner radius \qty{11.6}{cm}. The ten lowest frequencies of @eq:bsl-ball (open circles) against the measured peaks (accent dots), each marked with its $(\ell, k)$. Where the measured peak is a close group, the dot is drawn at the middle of the group. The two rows match within \qty{2}{\%} everywhere; the breathing modes $(0, 1)$ and $(0, 2)$ are single peaks [@russell2010].
:::

## Waves in a ball of other kinds

The same equation holds for any wave in a ball, with a different condition at the wall. A wave that must vanish at the wall, such as a particle held in a hollow sphere in quantum mechanics, needs $j_\ell(ka) = 0$ instead. Then the lowest mode has $\ell = 0$ and $ka = \pi$, and the next has $\ell = 1$ and $ka = 4.4934$. The energy goes as $k^2$, so its energy is $(4.4934/\pi)^2 = 2.05$ times as high. Q2 meets these functions again in the atom and in the nucleus.

::: check chk:bsl-spherical
1. Show that $R = \sin kr/(kr)$ solves @eq:bsl-spherical-radial with $\ell = 0$. Why is $\cos kr/(kr)$ not allowed in a ball?
2. Find $j_1$ from $j_0$ with the rule $j_{\ell+1} = (\ell/x)\,j_\ell - j_\ell'$.
3. A ball of air has the radius \qty{5.0}{cm}. Find its lowest frequency at \qty{343}{m/s}. Which way does the air move in that mode?
:::
