---
title: Exercises
---

## Totals and elements

::: exercise exr:itg-predict-check {level=1 kind=computation}
The three force laws of @fig:itg-predict are, with $F_1 = \qty{20}{N}$ and $x_1 = \qty{0.10}{m}$: (A) $F = F_1\bigl[1 - (1 - x/x_1)^2\bigr]$, (B) $F = F_1 x/x_1$ and (C) $F = F_1 (x/x_1)^2$. (a) Check that each one starts at zero and ends at $F_1$. (b) Find the work of each from $x = 0$ to $x = x_1$, and compare with your predictions. (c) Show that the works of (A) and (C) add to $F_1 x_1$, and explain this with the picture.
:::

::: exercise exr:itg-strips-curve {level=1 kind=computation}
For the force (C) of @exr:itg-predict-check, find the left sum and the right sum of @eq:itg-sum with 4 strips. Is the exact work between them? Compare the mean of the two sums with the exact work, and say why the mean is too large.
:::

::: exercise exr:itg-bat {level=2 kind=computation}
A wooden bat of length $L = \qty{0.84}{m}$ is thin at the handle and thick at the far end (@fig:itg-exr-bat). Model its density as $\lambda(x) = 0.30 + 0.60(x/L)^2$, in kg/m, with $x$ from the end of the handle. (a) Find its mass. (b) Find its centre of mass, in metres and as a fraction of $L$. (c) Find its moment of inertia about the end of the handle, the axis about which a player swings it.
:::

::: figure fig:itg-exr-bat {fig=f3-03-exr-bat width=0.8}
A bat as a rod with a density that grows along it, and its density $\lambda(x)$ from the handle to the far end.
:::

::: exercise exr:itg-hemisphere {level=2 kind=derivation}
A solid hemisphere of uniform density and radius $R$ rests on its flat face. Cut it into thin discs parallel to the face. (a) Write the radius of the disc at the height $z$, and its mass $\mathrm{d}m$. (b) Show that the centre of mass is at $z = \tfrac38 R$. (c) Compare with the cone of @eq:itg-cone-cm, turned so that its base is down. Which body has its centre of mass lower, as a fraction of its height, and why?
:::

::: exercise exr:itg-discharge {level=1 kind=computation}
A capacitor discharges through a resistor, and the current falls as $I = I_0 e^{-t/\tau}$, with $I_0 = \qty{2.0}{mA}$ and $\tau = \qty{0.50}{s}$. (a) Find the charge that flows in the first \qty{1.0}{s}. (b) Find the charge that flows in all, as an improper integral. (c) What fraction of the charge is still on the capacitor after \qty{1.0}{s}?
:::

## Methods and improper integrals

::: exercise exr:itg-mean-power {level=1 kind=computation}
(a) Find the mean of $\sin^2(\omega t)$ over one period $2\pi/\omega$, with the table of @sec:itg-techniques and @eq:itg-mean. (b) A current $I = I_0\sin(\omega t)$ with $I_0 = \qty{2.0}{A}$ flows in a resistor of \qty{10}{\ohm}. Find the mean power. (c) Which steady current gives the same mean power?
:::

::: exercise exr:itg-second-moment {level=2 kind=computation}
For the decay of @ex:itg-mean-life, find the mean of $t^2$ over all the decays, $\int_0^\infty (t^2/\tau)\,e^{-t/\tau}\,\mathrm{d}t$, by parts twice. Find the standard deviation of the life of one nucleus. Is a nucleus that lives for $3\tau$ rare?
:::

::: exercise exr:itg-moon-escape {level=1 kind=computation}
The Moon has $GM = \qty{4.9028e12}{m^3/s^2}$ and the radius \qty{1737.4}{km}. (a) Find the speed to escape from its surface. (b) A probe leaves the surface of the Moon at \qty{3.0}{km/s}, straight up. Find its speed far from the Moon, with the pull of the Earth left out.
:::

::: exercise exr:itg-sheet {level=2 kind=derivation}
A flat sheet carries the charge $\sigma$ per unit area, and it is so large that its edges are far away (@fig:itg-exr-sheet). Cut it into long thin strips of the width $\mathrm{d}x$, each a charged wire with $\lambda = \sigma\,\mathrm{d}x$. (a) Use @eq:itg-line-field to write the field of the strip at $x$ at a point at the distance $d$ from the sheet, and the part of it at a right angle to the sheet. (b) Add the strips with the line for $1/(a^2 + x^2)$ in the table of integrals, and show that $E = \sigma/(2\varepsilon_0)$, with no $d$ in it. (c) Find $E$ for $\sigma = \qty{1.0}{µC/m^2}$.
:::

::: figure fig:itg-exr-sheet {fig=f3-03-exr-sheet width=0.8}
A large charged sheet seen edge on, cut into thin strips, and the field of one strip at a point at the distance $d$.
:::

::: exercise exr:itg-wire-potential {level=1 kind=computation}
The wire of @ex:itg-line-field carries \qty{5.0}{nC/m}. Find the difference of the potential between the points at \qty{1.0}{cm} and at \qty{10}{cm} from it, with @eq:itg-line-potential. Which point has the higher potential?
:::

## The Gaussian and the computer

::: exercise exr:itg-resistors {level=2 kind=computation}
A machine makes resistors with the mean \qty{100.0}{\ohm} and the standard deviation \qty{1.5}{\ohm}, with a normal distribution. The box says "100 ohm, 2 percent". What fraction of the resistors fall outside the range on the box? To which standard deviation must the machine improve so that 99.73 percent fall inside?
:::

::: exercise exr:itg-helium {level=1 kind=computation}
Find the most likely speed of the atoms of helium, of the molar mass \qty{4.002602}{g/mol}, at \qty{300}{K}. Compare with the nitrogen of @ex:itg-nitrogen, and give the ratio from the two molar masses, with no other data.
:::

::: exercise exr:itg-air-half {level=2 kind=data}
The pressure at a height is the weight of the air above one square metre there. So half of the air is below the height where the pressure is $p_0/2$. Use the pressures of the data set `ussa1976`, \qty{54048.3}{Pa} at \qty{5}{km} and \qty{47217.6}{Pa} at \qty{6}{km}, to find this height by a straight line between the two rows. Compare with @fig:itg-air-column b.
:::

::: exercise exr:itg-pendulum {level=3 kind=computation}
A pendulum of length $L$ that swings with the amplitude $\theta_0$ has the period
$$ T = 4\sqrt{\frac{L}{g}}\,K , \qquad K = \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}} , \qquad k = \sin\frac{\theta_0}{2} . $$
(a) Show that $T$ tends to $2\pi\sqrt{L/g}$ for a small amplitude. (b) For $\theta_0 = 90^\circ$, find $K$ by Simpson's rule with 2 strips and with 4 strips. Estimate the error of the second result from the difference of the two. (c) By how many percent is the period at $90^\circ$ longer than the period of a small swing (@fig:itg-exr-pendulum)?
:::

::: figure fig:itg-exr-pendulum {fig=f3-03-exr-pendulum width=0.8}
The integrand of $K$ for a swing of $90^\circ$ against $\varphi$, with the five values that Simpson's rule with 4 strips uses. The dashed line is the integrand for a small swing.
:::
