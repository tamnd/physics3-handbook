---
title: The Gaussian integral
---

Measure the same length many times with a ruler, and the readings scatter round a mean. Most of them fall near the mean and a few fall far from it. Plot how often each value comes up, and the pattern has the shape of a bell, the curve $e^{-x^2}$ moved and stretched. The same bell describes the velocities of the molecules of a gas, the spread of a beam of particles and the noise in a sensor. To turn it into chances, you need the area under it. But $e^{-x^2}$ has no antiderivative among the elementary functions, so no table can help you. And yet, over the whole axis, the area is known exactly.

::: figure fig:itg-gaussian {fig=f3-03-gaussian width=0.8}
The Gaussian $e^{-x^2}$. Its area over the whole axis is $\sqrt{\pi} = 1.7725$. The shaded area from 0 to 2 is the integral that @sec:itg-numerical computes by three rules.
:::

## The square trick

Call the area $I$:
$$ I = \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x . $$
The integral converges, because $e^{-x^2}$ falls faster than any power of $x$ (@sec:itg-improper). To find it, take the square of $I$ and write the second factor with the letter $y$:
$$ I^2 = \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x \int_{-\infty}^{\infty} e^{-y^2}\,\mathrm{d}y = \int\!\!\int e^{-(x^2 + y^2)}\,\mathrm{d}x\,\mathrm{d}y . $$
The last form is the volume under the surface $e^{-(x^2 + y^2)}$ over the whole plane. Chapter 4 shows why a product of two integrals is a double integral of this kind. The surface depends only on the distance $r = \sqrt{x^2 + y^2}$ from the origin, so cut the plane into thin rings round the origin, as in @sec:itg-elements. The ring between $r$ and $r + \mathrm{d}r$ has the area $2\pi r\,\mathrm{d}r$, and the surface has the height $e^{-r^2}$ all round it (@fig:itg-square-trick). So
$$ I^2 = \int_0^\infty e^{-r^2}\,2\pi r\,\mathrm{d}r = \pi \Bigl[ -e^{-r^2} \Bigr]_0^\infty = \pi , $$
with the substitution of @eq:itg-x-gauss. The ring brought the factor $r$ that the integral on a line lacked. Since $I > 0$,
$$ \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi} . $$ {#eq:itg-gauss}
Mathlib holds this result as `integral_gaussian`, so a proof checker can confirm it to the last step.

::: figure fig:itg-square-trick {fig=f3-03-square-trick width=1}
The square trick. (a) The surface $e^{-(x^2 + y^2)}$ seen from above, as rings of equal height, and one thin ring of radius $r$ and width $\mathrm{d}r$. (b) The volume of each ring, $2\pi r e^{-r^2}\,\mathrm{d}r$, against $r$. The area under this curve is $\pi$.
:::

## Stretch and moments

Most bells are wider or narrower than $e^{-x^2}$. For $e^{-ax^2}$ with $a > 0$, put $u = \sqrt{a}\,x$. Then $\mathrm{d}x = \mathrm{d}u/\sqrt{a}$, the limits stay at $\mp\infty$, and
$$ \int_{-\infty}^{\infty} e^{-ax^2}\,\mathrm{d}x = \sqrt{\frac{\pi}{a}} . $$ {#eq:itg-gauss-a}
If $x$ is a length, then $a$ is in $\mathrm{m^{-2}}$, $ax^2$ is a pure number, as the argument of an exponential must be, and the area $\sqrt{\pi/a}$ is in metres. The second moment follows by parts. Take $u = x$ and $\mathrm{d}v = x e^{-ax^2}\,\mathrm{d}x$, with $v = -e^{-ax^2}/(2a)$ from the table. The term $uv$ vanishes at both ends, and
$$ \int_{-\infty}^{\infty} x^2 e^{-ax^2}\,\mathrm{d}x = \frac{1}{2a}\int_{-\infty}^{\infty} e^{-ax^2}\,\mathrm{d}x = \frac{1}{2a}\sqrt{\frac{\pi}{a}} . $$ {#eq:itg-gauss-moment}
This second moment is in $\mathrm{m^3}$: $x^2$ in $\mathrm{m^2}$ times $\mathrm{d}x$ in metres. The first moment, $\int x e^{-ax^2}\,\mathrm{d}x$ over the whole axis, is zero. The integrand is odd, so the area left of the origin cancels the area right of it.

## The normal distribution

Many small, independent effects shift the reading of a ruler, or the position of a particle that drifts. The values of such a quantity follow the normal distribution:
$$ p(x) = \frac{1}{\sigma\sqrt{2\pi}}\,\exp\Bigl( -\frac{(x - \mu)^2}{2\sigma^2} \Bigr) . $$ {#eq:itg-normal}
The probability that one reading falls between $x$ and $x + \mathrm{d}x$ is $p(x)\,\mathrm{d}x$: here the element is a probability. The total probability is 1. With $a = 1/(2\sigma^2)$ in @eq:itg-gauss-a, the area under the exponential is $\sqrt{2\pi\sigma^2} = \sigma\sqrt{2\pi}$, and the factor in front of @eq:itg-normal divides it out. The mean of $x$ is $\mu$, by the symmetry of the bell. The mean of $(x - \mu)^2$, the variance, is $\sigma^2$ by @eq:itg-gauss-moment, so $\sigma$ is the standard deviation. The unit of $p$ is the inverse of the unit of $x$, so that $p\,\mathrm{d}x$ is a pure number.

The chance that a reading falls within $k$ standard deviations of the mean is the area under $p$ from $\mu - k\sigma$ to $\mu + k\sigma$. With $t = (x - \mu)/(\sigma\sqrt{2})$, it is
$$ P\bigl( \lvert x - \mu \rvert < k\sigma \bigr) = \frac{2}{\sqrt{\pi}} \int_0^{k/\sqrt{2}} e^{-t^2}\,\mathrm{d}t = \operatorname{erf}\Bigl( \frac{k}{\sqrt{2}} \Bigr) . $$ {#eq:itg-erf}
The error function $\operatorname{erf}(z) = (2/\sqrt{\pi})\int_0^z e^{-t^2}\,\mathrm{d}t$ has no formula in the elementary functions. Programs compute it to any precision, by the rules of @sec:itg-numerical or by its series. Its values are worth knowing by heart in a lab: 68.27 percent of the readings fall within one standard deviation of the mean, 95.45 percent within two, and 99.73 percent within three (@fig:itg-normal-areas).

::: figure fig:itg-normal-areas {fig=f3-03-normal-areas width=1 interactive=gaussian-areas}
The normal distribution with the mean $\mu$ and the standard deviation $\sigma$. The shaded bands hold the area within one, two and three standard deviations of the mean.
:::

::: example ex:itg-two-sigma (A reading far from the mean)
A class measures the period of one pendulum 40 times. The readings follow a normal distribution. What is the chance that one reading falls more than two standard deviations from the mean? How many of the 40 readings do you expect there?

*Estimate.* About 95 percent fall within two standard deviations, so about 5 percent fall outside, or two of the 40 readings.

*Integral.* By @eq:itg-erf with $k = 2$, the chance inside is $\operatorname{erf}(2/\sqrt{2}) = \operatorname{erf}(1.4142) = 0.95450$. The chance outside is $1 - 0.95450 = 0.04550$, or 4.550 percent, half of it on each side. Of 40 readings, $40 \times 0.04550 = 1.82$ fall outside on average.

*Check.* The answer agrees with the estimate. So two readings beyond $2\sigma$ in a set of 40 are no sign of a mistake. Eight of them would be. When you expect 1.82, eight almost never happen by chance, and the true spread must be larger than your $\sigma$. A reading more than $3\sigma$ away comes once in 370 readings, so one such reading in 40 deserves a second look.
:::

## The speeds of molecules

The molecules of a gas move in all directions. Take one molecule of mass $m$ at the temperature $T$. Each component of its velocity follows a normal distribution with the mean zero and the variance $\sigma^2 = k_\text{B}T/m$, where $k_\text{B}$ is the Boltzmann constant. Thermal physics derives this from the energy of the molecules. Here we turn it into a distribution of speeds.

The three components are independent, so the chance of a velocity in a small box $\mathrm{d}v_x\,\mathrm{d}v_y\,\mathrm{d}v_z$ is the product of three normal distributions. It depends only on the speed $v$, through $e^{-mv^2/(2k_\text{B}T)}$. In the space of velocities, all the velocities with a speed between $v$ and $v + \mathrm{d}v$ fill a thin shell. Its volume is $4\pi v^2\,\mathrm{d}v$, as for the ball in @sec:itg-elements. So the speed distribution of the gas is
$$ f(v) = 4\pi v^2 \Bigl( \frac{m}{2\pi k_\text{B}T} \Bigr)^{3/2} e^{-mv^2/(2k_\text{B}T)} , $$ {#eq:itg-maxwell}
the Maxwell distribution. The factor $v^2$ comes from the shell: there are few ways to have a small speed, because the shell is small. The exponential cuts off the large speeds. Between the two, $f$ has a peak.

The unit of $f$ is s/m, so $f\,\mathrm{d}v$ is a pure number, a chance. The integral of $f$ over all speeds must be 1. With $a = m/(2k_\text{B}T)$, the half of @eq:itg-gauss-moment from 0 to $\infty$ gives $\int_0^\infty v^2 e^{-av^2}\,\mathrm{d}v = \sqrt{\pi}/(4a^{3/2})$, and $4\pi(a/\pi)^{3/2}$ times this is 1.

::: example ex:itg-nitrogen (The speeds of nitrogen at room temperature)
Find the most likely speed, the mean speed and the root mean square speed of the molecules of nitrogen, $\mathrm{N_2}$ with the molar mass \qty{28.0134}{g/mol}, at \qty{300}{K}.

*Mass.* One molecule has the mass $m = 28.0134 \times \const{m_u} = \qty{4.65173e-26}{kg}$.

*Most likely speed.* The peak of @eq:itg-maxwell is where the derivative of $v^2 e^{-av^2}$ is zero: $2v e^{-av^2}(1 - av^2) = 0$, so $v_\text{p} = 1/\sqrt{a} = \sqrt{2k_\text{B}T/m}$. With the Boltzmann constant,
$$ v_\text{p} = \sqrt{\frac{2 \times \const{k_B} \times \qty{300}{K}}{\qty{4.65173e-26}{kg}}} = \sqrt{\qty{1.78083e5}{m^2/s^2}} = \qty{422.0}{m/s} . $$
*Mean and root mean square.* The mean speed is $\int_0^\infty v f(v)\,\mathrm{d}v$, in m/s, because $f\,\mathrm{d}v$ has no unit. Its integrand has $v^3 e^{-av^2}$, and the substitution $u = v^2$ followed by parts gives $\int_0^\infty v^3 e^{-av^2}\,\mathrm{d}v = 1/(2a^2)$. So $\bar{v} = \sqrt{8k_\text{B}T/(\pi m)} = (2/\sqrt{\pi})\,v_\text{p} = \qty{476.2}{m/s}$. The mean of $v^2$ is the sum of the three variances, $3k_\text{B}T/m$, so $v_\text{rms} = \sqrt{3/2}\,v_\text{p} = \qty{516.8}{m/s}$.

*Check.* The three speeds come in the order $v_\text{p} < \bar{v} < v_\text{rms}$, because the few fast molecules pull the means up. The late decays did the same to the mean life in @ex:itg-mean-life. The speed of sound in nitrogen at \qty{300}{K} is \qty{353}{m/s}, a little less than $v_\text{p}$. Sound travels by collisions of the molecules, so it cannot outrun them.
:::

::: figure fig:itg-maxwell {fig=f3-03-maxwell width=0.8}
The speed distribution of nitrogen at \qty{300}{K}. The marks show the most likely speed $v_\text{p}$, the mean speed $\bar{v}$ and the root mean square speed $v_\text{rms}$. The area under the curve is 1.
:::

::: check chk:itg-gaussian
1. Find $\int_{-\infty}^{\infty} e^{-x^2/2}\,\mathrm{d}x$ and $\int_0^\infty e^{-4x^2}\,\mathrm{d}x$.
2. A scale reads the mass of one coin with the standard deviation \qty{0.020}{g}. What is the chance that one reading is more than \qty{0.020}{g} too high?
3. By what factor does the most likely speed of the molecules of a gas grow when the temperature grows from \qty{300}{K} to \qty{1200}{K}? Which molecules are faster at one temperature, $\mathrm{N_2}$ or $\mathrm{H_2}$?
:::
