---
title: The small parameter
---

A series is useful when its variable is small. In physics the variable is a quantity with a unit, as a height, a speed or a distance, and a quantity with a unit is not small or large by itself. A height of \qty{400}{km} is large next to a person and small next to the Earth. So the method has three steps. First, write the formula in terms of a ratio of two quantities of the same kind, a pure number. Second, find the ratio that is small in the problem. Third, expand in that ratio with the series of @sec:ser-taylor, and keep the first terms.

A **small parameter** is a pure number, made from the quantities of a problem, that is much less than 1 and in which a formula can be expanded. The height of a satellite divided by the radius of the Earth, $h/R$, is one. The speed of a car divided by the speed of light, $v/c$, is another. The amplitude of a pendulum in radians, $\theta_0$, is a third. A small parameter has no unit, so its size does not depend on the units you choose: $h/R = 0.063$ for the International Space Station in metres, in kilometres and in miles.

Expand a quantity in the small parameter $\varepsilon$, and the terms come in powers: $Q = Q_0 + Q_1 \varepsilon + Q_2 \varepsilon^2 + \dots$. The **leading order** of the quantity is the first term of this series that is not zero, and the formula that keeps only that term is the formula to leading order. The next term is the first correction. Its size, compared with the leading term, tells you how good the leading order is. Physicists also speak of first order and second order: the terms up to $\varepsilon$ and up to $\varepsilon^2$.

## Gravity with height

The free-fall acceleration at the height $h$ above the surface of the Earth is
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
$$ g(h) = \frac{GM}{(R + h)^2} = \frac{g_0}{(1 + h/R)^2} , $$ {#eq:ser-gravity-height}
where $g_0 = GM/R^2$ is its value at the surface and $R$ is the radius of the Earth. The second form is dimensionless: $g(h)/g_0$ depends only on the small parameter $h/R$. The binomial series @eq:ser-binomial with $n = -2$ gives
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
$$ \frac{g(h)}{g_0} = 1 - 2\,\frac{h}{R} + 3\left(\frac{h}{R}\right)^2 - 4\left(\frac{h}{R}\right)^3 + \dots $$ {#eq:ser-gravity-series}
To first order, $g$ falls in a straight line with the height, by 2 parts in a million for each \qty{6.4}{m}. The second-order term says that the true curve bends up above the line (@fig:ser-gravity-height).

::: figure fig:ser-gravity-height {fig=f3-02-gravity-height width=1 interactive=gravity-height}
(a) The free-fall acceleration $g(h)$ against the height $h$ from 0 to \qty{2000}{km}: the exact curve of @eq:ser-gravity-height (solid) and the first-order line $g_0(1 - 2h/R)$ (dashed). The International Space Station is marked at \qty{400}{km}. (b) The error of the first-order line in percent, which grows as $3(h/R)^2$. On the site a slider moves a satellite up, and a readout gives $g$, the line and the error.
:::

::: example ex:ser-iss-gravity (Gravity at the height of the ISS)
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
The International Space Station flies at about $h = \qty{400}{km}$ above the ground. Take the radius of the Earth as $R = \const{R_E_mean}$ and $g_0 = \const{g}$. Find $g$ at the height of the station to first order, and its error.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Estimate.* $h/R \approx 400/6400 = 1/16$, so $g$ is lower by about $2/16$, or 12 percent.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Small parameter.* $h/R = 400/6371 = 0.0628$.

*First order.* By @eq:ser-gravity-series, $g/g_0 \approx 1 - 2(0.0628) = 0.8744$, and the first-order value is $g_1 = (0.8744)(\const{g}) = \qty{8.58}{m/s^2}$.

*Exact value.* By @eq:ser-gravity-height, $g/g_0 = 1/1.0628^2 = 0.8853$, and $g = \qty{8.68}{m/s^2}$. The first-order value is 1.2 percent low.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Second order.* The term $3(h/R)^2 = 3(0.0628)^2 = 0.0118$ gives $g/g_0 = 0.8862$, 0.1 percent above the exact value. The size of the second-order term, 0.0118, was a good estimate of the error of the first order, 0.0109.

*Check.* The astronauts of the station float because they fall together with the station, not because $g$ is small: at their height $g$ is still 89 percent of its value on the ground.
:::

The example shows the rule that makes the method work. The first term left out is an estimate of the error of the terms you keep. Here the first-order error is about $3(h/R)^2$. For a plane at \qty{10}{km}, $h/R = 0.0016$, and the first-order formula is right to 7 parts in a million. For the Moon, $h/R = 60$, and the series is useless: the small parameter is not small.

## The field of a dipole far away

Two charges $+q$ and $-q$ at the distance $d$ apart make an electric dipole. On the line through the charges, at the distance $r$ from their midpoint, the field is the difference of two Coulomb fields:
$$ E = \frac{q}{4\pi\varepsilon_0}\left[\frac{1}{(r - d/2)^2} - \frac{1}{(r + d/2)^2}\right] . $$ {#eq:ser-dipole-exact}
Far away the two fields nearly cancel, and the formula hides how fast the difference falls. Take out the factor $1/r^2$ and write $\varepsilon = d/(2r)$, the small parameter:
$$ E = \frac{q}{4\pi\varepsilon_0 r^2}\left[(1 - \varepsilon)^{-2} - (1 + \varepsilon)^{-2}\right] . $$
The binomial series gives $(1 \mp \varepsilon)^{-2} = 1 \pm 2\varepsilon + 3\varepsilon^2 \pm 4\varepsilon^3 + \dots$. In the difference the even powers cancel, and the odd powers double: $4\varepsilon + 8\varepsilon^3 + \dots$. With $p = qd$, the dipole moment,
$$ E = \frac{2p}{4\pi\varepsilon_0 r^3}\left(1 + \frac{d^2}{2r^2} + \dots\right) . $$ {#eq:ser-dipole-series}
The leading order is the far field of the dipole, which falls as $1/r^3$, one power faster than the field of one charge. It depends on $q$ and $d$ only through their product $p$. The correction $d^2/(2r^2)$ falls fast: at the distance of ten times $d$ it is half a percent (@fig:ser-dipole).

::: figure fig:ser-dipole {fig=f3-02-dipole width=0.85}
The field on the axis of a dipole, in units of $p/(4\pi\varepsilon_0 d^3)$, against $r/d$ from 0.6 to 30, on log-log axes. The exact field of @eq:ser-dipole-exact (solid) and the far field $2p/(4\pi\varepsilon_0 r^3)$ (dashed), a straight line of slope $-3$. The two meet for $r \gg d$; the point $r = 5d$ is marked.
:::

::: example ex:ser-dipole-five (A dipole at five times its length)
Find the field on the axis of a dipole at $r = 5d$ from the far-field term, and find its error.

<!-- phb:allow N001 r = 5d is given in the question, so the ratio needs no value of d -->
*Small parameter.* $\varepsilon = d/(2r) = 0.1$.

*Far field.* The leading order of @eq:ser-dipole-series is $E_\text{far} = 2p/(4\pi\varepsilon_0 r^3)$.

*Exact field.* Put $r - d/2 = 4.5d$ and $r + d/2 = 5.5d$ into @eq:ser-dipole-exact. Its ratio to the far field is
$$ \frac{E}{E_\text{far}} = \frac{1}{(1 - \varepsilon^2)^2} = \frac{1}{0.99^2} = 1.0203 . $$
The far field is 2.0 percent too small.

*Check.* The first correction of @eq:ser-dipole-series is $d^2/(2r^2) = 1/50 = 0.02$, which gives the error to 3 parts in 10,000. A dipole looks like a dipole, to 2 percent, from five times its length.
:::

## Kinetic energy at high speed

Einstein's kinetic energy of a body of mass $m$ at the speed $v$ is
$$ K = mc^2\left(\frac{1}{\sqrt{1 - v^2/c^2}} - 1\right) . $$ {#eq:ser-kinetic-exact}
It looks nothing like $\tfrac12 mv^2$. The small parameter is $v^2/c^2$. The binomial series with $n = -\tfrac12$ and $x = -v^2/c^2$ gives $(1 - v^2/c^2)^{-1/2} = 1 + \tfrac12 v^2/c^2 + \tfrac38 v^4/c^4 + \dots$, so
$$ K = \frac12 mv^2\left(1 + \frac34\,\frac{v^2}{c^2} + \dots\right) . $$ {#eq:ser-kinetic-series}
The leading order is Newton's kinetic energy. Einstein's formula contains Newton's, and the first correction says how much Newton misses (@fig:ser-kinetic).

::: figure fig:ser-kinetic {fig=f3-02-kinetic width=0.85}
The kinetic energy in units of $mc^2$ against $v/c$ from 0 to 0.9. Einstein's energy of @eq:ser-kinetic-exact (solid), Newton's $\tfrac12 mv^2$ (dashed) and the series to the first correction (dotted). Below $v/c = 0.3$ the three curves are hard to tell apart; at $v/c = 0.5$ Newton is 19 percent low.
:::

::: example ex:ser-car-energy (The kinetic energy of a car)
A car of mass $m = \qty{1500}{kg}$ moves at $v = \qty{30}{m/s}$. Find the relativistic correction to its kinetic energy.

*Small parameter.* $v^2/c^2 = (\qty{30}{m/s})^2/(\const{c})^2 = 1.0 \times 10^{-14}$.

*Leading order.* $\tfrac12 mv^2 = \tfrac12 (\qty{1500}{kg})(\qty{30}{m/s})^2 = \qty{675000}{J}$.

*Correction.* By @eq:ser-kinetic-series the correction is $\tfrac34 v^2/c^2 = 7.5 \times 10^{-15}$ of the energy, which is $(\qty{675000}{J})(7.5 \times 10^{-15}) = \qty{5.1e-9}{J}$.

*Check.* No measurement of the speed of a car reaches 15 digits, so for a car Newton is exact in practice. The correction reaches 1 percent of the energy only when $\tfrac34 v^2/c^2 = 0.01$, at $v = 0.115\,c$, about \qty{35000}{km/s}. Particle physics works at such speeds, and there the full formula is needed.
:::

## The binomial rule

The most used series of physics is the binomial series cut after its second term:
$$ (1 + x)^n \approx 1 + nx \qquad \text{for } \lvert x \rvert \ll 1 , $$ {#eq:ser-binomial-rule}
for any power $n$, whole, fractional or negative. Its error is about $\tfrac12 n(n - 1)x^2$. Three uses come up again and again.

A small change of a power. If $y = Cx^n$ and $x$ changes by a small fraction $\delta$, then $y$ changes by the fraction $n\delta$. The period of a pendulum is $T_0 = 2\pi\sqrt{L/g}$, so a string 1 percent longer gives a period 0.5 percent longer, and a $g$ 1 percent larger gives a period 0.5 percent shorter. This is the rule for the error of a power, used in every lab.

Products and quotients. To first order, $(1 + a)(1 + b) \approx 1 + a + b$ and $(1 + a)/(1 + b) \approx 1 + a - b$, because the product $ab$ is of second order. Small fractional changes add.

Roots and inverses. $\sqrt{1 + x} \approx 1 + x/2$, $1/\sqrt{1 + x} \approx 1 - x/2$ and $1/(1 + x) \approx 1 - x$. With these, $\sqrt{1.02} \approx 1.01$ and $1/0.98 \approx 1.02$ in your head.

The rule works only for a small parameter, a pure number. Before you use it, write the formula as $(1 + x)^n$ with $x$ a ratio. "The height is small" means nothing until you say: small compared with what? The answer is the other quantity of the ratio, as the radius of the Earth for $h$ and the speed of light for $v$.

::: check chk:ser-small-parameter
1. A pendulum clock is calibrated at the ground and taken up a tower \qty{320}{m} high. To first order in $h/R$, by what fraction does $g$ change, and by how many seconds a day does the clock lose?
2. Find the first correction to $E = \sqrt{(pc)^2 + (mc^2)^2}$ for $pc \ll mc^2$. What is the leading order?
3. By the binomial rule, by what percentage does the volume of a sphere change when its radius grows by 0.3 percent?
:::
