---
title: Logarithmic scales
---

On a linear axis, equal lengths stand for equal differences: the step from 0 to 10 is as long as the step from 90 to 100. On a **logarithmic scale**, equal lengths stand for equal ratios: the step from 1 to 10 is as long as the step from 100 to 1000. The position of a number $x$ on a log axis is $\log_{10} x$, so each factor of ten moves the same distance.

## Five numbers on two axes

@fig:oom-linear-log puts the same five numbers, 2, 30, 400, 3000 and 50 000, on a linear axis and on a log axis. On the linear axis, four of them crowd near zero, and only the largest stands apart. On the log axis, each one has its own place, and you can read how many factors of ten separate any two. A log axis has no zero: $\log_{10} x$ goes to minus infinity as $x$ goes to zero, so the axis can start at any power of ten but never at zero. It also has no negative numbers. A log scale is for positive quantities that range over many factors of ten.

::: figure fig:oom-linear-log {fig=f1-02-linear-log width=0.8}
The numbers 2, 30, 400, 3000 and 50 000 on two axes. (a) On a linear axis from 0 to 50 000, the first four lie within 6 % of the length of the axis from zero. (b) On a log axis from 1 to $10^{5}$, the five are spread over the axis, and each factor of ten has the same length.
:::

A log axis does not change the data. It changes what the eye sees. On a log axis, a ratio of 2 has the same length anywhere: from 1 to 2, or from 1000 to 2000. So a log axis shows relative differences, and it hides absolute ones. Use it when the ratio is what counts.

## Scales that are logarithms

Some scales of everyday use are logarithms. The sound level in decibels is
$$ L = 10 \log_{10} \frac{I}{I_0} , $$ {#eq:oom-decibel}
where $I$ is the intensity of the sound, its power on each square metre, and $I_0 = 10^{-12}$ W/m² is near the threshold of hearing. Each 10 dB is a factor of ten in intensity, and each 3 dB a factor of about 2. Normal conversation is 60 to 70 dB, and a fireworks show 140 to 160 dB [@nidcd2025]: the intensity of the fireworks is $10^{7}$ to $10^{10}$ times that of the conversation (@fig:oom-sound-stars).

The [[apparent-magnitude>]] of a star, or its magnitude, is a log scale that runs backwards. A star brighter by 5 magnitudes sends $100$ times more light to the Earth. So the flux $F$ of light and the magnitude $m$ are related by
$$ m_1 - m_2 = -2.5 \log_{10} \frac{F_1}{F_2} . $$ {#eq:oom-magnitude}
Sirius has the magnitude $-1.46$ and Polaris $2.02$ [@hoffleit1991], the full Moon $-12.74$ [@williams2024] and the Sun $-26.74$ [@williams2024sun]. The Sun is 25.3 magnitudes brighter than Sirius, a factor of $10^{25.3/2.5} = 1.3 \times 10^{10}$ in flux. The acidity of a solution, its pH, is a third log scale: the pH is $-\log_{10}$ of the concentration of hydrogen ions in mol/L.

::: figure fig:oom-sound-stars {fig=f1-02-sound-stars width=1}
Two scales that are logarithms. (a) The sound levels of everyday sources in decibels, with the intensity on a second axis [@nidcd2025]. The bars are the ranges of the source. Long exposure to more than 85 dB can harm hearing. (b) The magnitudes of the Sun, the full Moon, Sirius, Vega and Polaris, with the faintest stars that the eye sees on a dark night, near magnitude 6 [@williams2024sun; @williams2024; @hoffleit1991]. Brighter is up.
:::

## The log-log plot

A log-log plot has log axes on both sides. Its strength is that a power law is a straight line on it. If $y = A x^{p}$, then
$$ \log_{10} y = \log_{10} A + p \log_{10} x , $$ {#eq:oom-power-line}
which is a straight line in $\log_{10} x$ and $\log_{10} y$ with the slope $p$. The exponent of a power law is the slope of its line on a log-log plot, and the factor $A$ sets the height of the line. Two power laws with the same exponent are parallel lines.

The bodies of the solar system show this. A body of mean density $\rho$ and radius $R$ has the mass
$$ M = \tfrac43 \pi \rho R^{3} . $$ {#eq:oom-mass-radius}
For one density, $M$ goes as $R^{3}$, a line of slope 3 on a log-log plot. @fig:oom-planets puts the Sun, the planets, Pluto and six large moons on such a plot from `nasa-planets` [@williams2026; @williams2023jovian; @williams2025saturnian]. The masses span eight orders of magnitude and the radii almost three. The points lie near two lines of slope 3. The rocky bodies, from 3000 to 5500 kg/m³, lie near the line of $\rho = 5000$ kg/m³. The Sun, the giant planets and the icy moons, from 700 to 2000 kg/m³, lie near the line of $\rho = 1000$ kg/m³, the density of water. On a linear plot, all the bodies except the Sun would sit in one corner.

::: figure fig:oom-planets {fig=f1-02-planets width=0.8 interactive=oom-log-linear}
The mass against the radius of the Sun, the eight planets, Pluto, the Moon, the four large moons of Jupiter and Titan, on log axes, from `nasa-planets`. The two dashed lines are bodies of one density, $\rho = 1000$ kg/m³ and $\rho = 5000$ kg/m³; each has the slope 3.
:::

The line on a log-log plot is a test as well as a picture. If the points of a data set lie near a line, a power law fits them, and the slope gives its exponent. Chapter 9 fits such lines to data, with the uncertainty of the slope.

::: check chk:oom-log-scales
1. Two equal machines each make 80 dB. What is the level of the two together?
2. On a log axis 10 cm long from 1 to $10^{5}$, how far from the left end is 300?
3. On a log-log plot, the area of a circle against its radius is a line. What is its slope?
:::
