---
title: Misconceptions
---

Six wrong ideas about fast particles and light are common, in books as well as in class. Each one below comes with the evidence against it.

::: misconception mis:fst-mass-grows (The mass of a body grows with its speed)
Older books write the momentum as $\gamma m$ times $v$ and call $\gamma m$ the "relativistic mass", a mass that grows with the speed. This book uses only the mass $m$, the same at all speeds and in all frames, and writes the growth where it is, in the momentum $\gamma mv$ and the energy $\gamma mc^2$ [@okun1989]. The quantity $\gamma m$ does not act as a mass in Newton's second law. A force along the motion gives the acceleration $F/(\gamma^3 m)$, and a force at right angles to the motion gives $F/(\gamma m)$, so no single "moving mass" works in $F = ma$. The lab of @sec:fst-bertozzi-lab shows the same thing from the data: Newton's rule $K = \frac{1}{2}mv^2$ gives a different mass for each run, from $\qty{1.33}{MeV}/c^2$ to $\qty{29.96}{MeV}/c^2$, while one rest energy, $\qty{0.589(44)}{MeV}$, fits all of them with $K = (\gamma - 1)mc^2$.
:::

::: misconception mis:fst-force-past-c (A force that acts long enough pushes a body past $c$)
A constant force changes the momentum at the rate $F$, so after the time $t$ a body that starts from rest has $p = Ft$. Its speed follows from @eq:fst-velocity, $v/c = pc/E$, and $E = \sqrt{(pc)^2 + (mc^2)^2}$ is always larger than $pc$, so $v < c$ for every $t$, as the speed limit of @sec:fst-speed-limit says. @fig:fst-misc-force shows an electron in a field of $\qty{1}{MV/m}$. Newton's $v = Ft/m$ reaches $c$ after $\qty{1.70}{ns}$. After $\qty{1}{\micro s}$ the momentum is $pc = \qty{299.8}{MeV}$; Newton gives $587c$, and relativity gives $1 - v/c = 1.45 \times 10^{-6}$. The force still does work, and the energy grows without limit, but the speed does not.
:::

::: figure fig:fst-misc-force {fig=q1-02-misc-force width=0.8 alt="A plot of v over c, from 0 to 2, against the time from 0 to 10 nanoseconds, for an electron that starts from rest in a uniform field of 1 megavolt per metre. A dashed straight line from the origin, labelled Newton, crosses the dashed horizontal line v over c equal to 1 at 1.70 nanoseconds and leaves the top of the plot at 3.41 nanoseconds. A solid curve, labelled relativity, starts on the straight line, bends over and approaches the line at 1 from below, reaching 0.986 at 10 nanoseconds."}
An electron that starts from rest in a uniform field of $\qty{1}{MV/m}$, the force $\qty{1.60e-13}{N}$. Newton's speed $Ft/m$ (dashed) passes $c$ at $\qty{1.70}{ns}$. The speed of relativity, from $p = Ft$ and $v/c = pc/E$ (solid), stays below $c$: it is $0.986c$ at $\qty{10}{ns}$.
:::

::: misconception mis:fst-light-no-momentum (Light has no momentum, because it has no mass)
Momentum is not "mass times velocity" in general; $p = mv$ is its form for a slow body. The energy-momentum relation, @eq:fst-energy-momentum, gives $p = E/c$ for $m = 0$, and Maxwell's theory gives the same for a pulse of light (@eq:fst-light-momentum). The push has been measured (@sec:fst-momentum-of-light). Nichols and Hull found the pressure of light on a torsion balance in 1903 and agreed with Maxwell's value within their errors [@nichols1903]. Sunlight pushes a black surface of $\qty{1}{m^2}$ at the distance of the Earth with $\qty{4.54}{\micro N}$, and the solar sail IKAROS used this push to change its path on the way to Venus [@tsuda2011].
:::

::: misconception mis:fst-emc2-moving ($E = mc^2$ is the energy of a moving body)
$mc^2$ is the rest energy, the energy of a body at rest. A body that moves has the energy $E = \gamma mc^2$ (@eq:fst-energy), which is larger (@sec:fst-momentum-energy). For Bertozzi's electrons of $\qty{15}{MeV}$, the rest energy is $\qty{0.511}{MeV}$, while the energy is $E = \qty{15.511}{MeV}$, 30.4 times more. The full relation for a free body is $E^2 = (pc)^2 + (mc^2)^2$; it reduces to $E = mc^2$ only when $p = 0$. For light, $m = 0$ and $E = pc$.
:::

::: misconception mis:fst-only-near-c (Relativity matters only near the speed of light)
The error of $\frac{1}{2}mv^2$ is about $\frac{3}{4}\beta^2$ at low speed, and it grows smoothly, @fig:fst-misc-error. It reaches 1 percent at $v = 0.115c$, where an electron has $\qty{3.4}{keV}$ (@sec:fst-units). The electrons of an old television tube at $\qty{25}{kV}$ move at $0.302c$; Newton gives $0.313c$, 3.6 percent too fast, and the true kinetic energy is 7.4 percent more than $\frac{1}{2}mv^2$ at the true speed. An electron microscope at $\qty{300}{kV}$ needs the relativistic momentum for the wavelength of its electrons (Chapter 11). Whether relativity matters depends on the accuracy that you need, and an electron needs it at a few kilovolts.
:::

::: figure fig:fst-misc-error {fig=q1-02-misc-error width=0.8 alt="A plot on log axes of the error of one half m v squared, the true kinetic energy over the value of Newton minus 1, from 10 to the minus 10 to above 1, against v over c from 10 to the minus 4 to 1. The curve is a straight line of slope 2 at low speed and turns up steeply near v over c equal to 1. A dashed horizontal line marks 1 percent and meets the curve at v over c equal to 0.115. Four points on the curve: the Earth in its orbit at 7.4 times 10 to the minus 9, the electron of hydrogen at 4 times 10 to the minus 5, a tube at 25 kV at 0.074, and Bertozzi's electrons of 0.5 MeV at 1.6."}
How much the true kinetic energy $(\gamma - 1)mc^2$ exceeds $\frac{1}{2}mv^2$ at the same speed, against $v/c$ on log axes. At low speed the excess is $\frac{3}{4}\beta^2$, a line of slope 2. It is 1 percent at $0.115c$ (dashed line). The marks: the Earth in its orbit, $\qty{29.8}{km/s}$; the electron of hydrogen in the Bohr model of Chapter 8, $\alpha c$; the electrons of a tube at $\qty{25}{kV}$; Bertozzi's electrons of $\qty{0.5}{MeV}$.
:::

::: misconception mis:fst-slow-photon (A photon of low energy moves slower than light)
For a massless particle $v/c = pc/E = 1$ at every energy (@eq:fst-massless, @sec:fst-energy-momentum). Radio waves, visible light and gamma rays all move at $c$ in vacuum. The strongest test comes from the sky. In 2009 the Fermi gamma-ray telescope saw a short burst of gamma rays, GRB 090510, whose light had travelled for about 7 billion years. A photon of $\qty{31}{GeV}$ arrived $\qty{0.83}{s}$ after the start of the burst, together with photons of a million times less energy [@abdo2009]. If it left no earlier than the start, its speed differs from that of the photons of low energy by less than about 4 parts in $10^{18}$. What slows light is matter: in glass or water the speed depends on the colour, and this is dispersion, not a property of the photon in vacuum.
:::
