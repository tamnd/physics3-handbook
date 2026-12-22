---
title: Thomson's atom and what it predicts
---

To see inside something too small for a microscope, you can throw things at it and watch how they come out. In 1909 the best thing to throw was an alpha particle from a radioactive source. So before the experiments, this section asks what Thomson's atom does to an alpha particle. One atom turns it by less than a hundredth of a degree. A thousand atoms in a row turn it by a few tenths of a degree, and almost never by more than a few degrees.

## The plum pudding

By 1904 physicists knew that every atom holds electrons, and that the atom as a whole is neutral. Something in the atom must carry a positive charge equal to the charge of its electrons. J. J. Thomson proposed that this charge fills a sphere the size of the atom, and that the electrons sit inside it, @fig:rth-thomson-atom [@thomson1904]. This is the **Thomson model** of the atom, sometimes called the plum pudding. It has no small, hard part: the positive charge is spread through the whole volume. Chapter 1 used it to estimate the frequency of the light that an atom sends out (@sec:cri-atoms).

::: figure fig:rth-thomson-atom {fig=q1-06-thomson-atom width=0.8 alt="A large shaded circle labelled positive charge plus Ze, with small dots labelled electrons spread inside it. A straight horizontal arrow labelled alpha particle comes in from the left, crosses the circle above its centre, and leaves on the right almost in the same line. A dotted line continues the first direction on the right, and the leaving arrow lies a little above it, turned away from the centre. The small angle between them is labelled theta."}
An alpha particle crosses Thomson's atom of gold, a scheme. The positive charge $+Ze$ fills a sphere the size of the atom, and the electrons sit inside it. The angle $\theta$ is drawn many times larger than it is.
:::

The probe is the alpha particle that Rutherford found in the rays of uranium in 1899 (@sec:cri-new-rays) [@rutherford1899]. An alpha particle is a helium atom without its two electrons. It has the charge $+2e$, and its mass is 7294 times the mass of the electron. The sources of 1909 sent out alpha particles with kinetic energies of about $\qty{5}{MeV}$ to $\qty{7.7}{MeV}$. At $\qty{7.7}{MeV}$ an alpha particle moves at 6.4 percent of the speed of light. Its energy differs from $\frac{1}{2}mv^2$ by 0.3 percent, so Newton's mechanics is good enough for this chapter.

## The size of the atom

The model needs a radius for the sphere. Take a gold foil and give each atom an equal share of the volume. Gold has the density $\rho = \qty{19.32}{g/cm^3}$ and the molar mass $M = \qty{196.97}{g/mol}$. The number of atoms per unit volume is

$$
n = \frac{\rho N_\mathrm{A}}{M} = \qty{5.907e28}{m^{-3}}.
$$ {#eq:rth-number-density}

Each atom has the volume $1/n = \qty{1.693e-29}{m^3}$. A sphere of this volume has the radius

$$
R = \left(\frac{3}{4\pi n}\right)^{1/3} = \qty{0.1593}{nm}.
$$ {#eq:rth-atom-radius}

This chapter uses $R$ for the radius of Thomson's sphere in gold. Atoms in a solid touch their neighbours, so the true radius is close to this value, within a few tens of percent.

## The field inside the sphere

The push on the alpha particle comes from the field of the sphere, so start there. A uniform ball of charge $Q$ and radius $R$ has a field that points out from its centre. By Gauss's law (@sec:gau-symmetry), its size at the distance $r$ from the centre is

$$
E(r) = \frac{Q}{4\pi\varepsilon_0}\,\frac{r}{R^3} \quad (r \leq R), \qquad E(r) = \frac{Q}{4\pi\varepsilon_0}\,\frac{1}{r^2} \quad (r \geq R).
$$ {#eq:rth-ball-field}

Inside the ball the field grows in proportion to $r$, as in @eq:gau-ball-inside, and outside it falls as $1/r^2$, @fig:rth-sphere-field. Why is it largest at the surface? Inside, the charge within the radius $r$ grows as $r^3$ and the area of the sphere only as $r^2$. Outside, no charge is added, but the area keeps growing. For gold, with $Q = 79e$, the surface field is $E(R) = \qty{4.48e12}{V/m}$.

::: figure fig:rth-sphere-field {fig=q1-06-sphere-field width=0.8 alt="A plot of the field E over its value at the surface, from 0 to 1.1, against the distance r over R, from 0 to 3. A straight line rises from the origin to the value 1 at r over R equal to 1, then a curve falls from 1 to about 0.11 at r over R equal to 3. A dotted vertical line at r over R equal to 1 is labelled surface. The rising part is labelled inside, proportional to r, and the falling part is labelled outside, proportional to 1 over r squared."}
The field of a uniform ball of charge against the distance from its centre, @eq:rth-ball-field. The field grows linearly inside the ball and falls as $1/r^2$ outside. It is largest at the surface.
:::

In a neutral atom the electrons cancel the field of the sphere outside it, and part of it inside. This section leaves the electrons out of the push of the sphere. That gives the largest push that the model allows, so it is fair to the model.

## The push of one atom

An alpha particle with the charge $+2e$, the mass $m$ and the speed $v$ crosses the sphere on a straight line. The line passes the centre at the distance $b$, its [[impact-parameter]] (@sec:collisions-in-2d). At a point of the line at the distance $r$ from the centre, the field has the size of @eq:rth-ball-field. Its part across the line is $E(r)\,b/r$. So the force across the line is

$$
F_\perp = 2e\,\frac{Ze}{4\pi\varepsilon_0}\,\frac{r}{R^3}\,\frac{b}{r} = \frac{2Ze^2}{4\pi\varepsilon_0}\,\frac{b}{R^3}.
$$ {#eq:rth-thomson-force}

The $r$ cancels, so the force across the line is the same at every point inside the sphere. The force along the line slows the particle on the way in and speeds it up again on the way out, so its effect cancels. The chord inside the sphere has the length $2\sqrt{R^2 - b^2}$, and the particle crosses it in the time $2\sqrt{R^2 - b^2}/v$. The push across the line is the force times this time. The angle is the push over the momentum $mv$, with $K = \frac{1}{2}mv^2$:

$$
\theta(b) = \frac{2Ze^2}{4\pi\varepsilon_0 K R}\,\frac{b}{R}\sqrt{1 - \frac{b^2}{R^2}}, \qquad b \leq R.
$$ {#eq:rth-thomson-deflection}

The result assumes a straight path at a constant speed, which holds while the angle is small, and the angle turns out tiny. The factor $(b/R)\sqrt{1 - b^2/R^2}$ is zero at the centre and at the edge, and it has its largest value $\frac{1}{2}$ at $b = R/\sqrt{2}$, @fig:rth-one-atom. So no atom of the model turns an alpha particle by more than

$$
\theta_\mathrm{max} = \frac{Ze^2}{4\pi\varepsilon_0 K R}.
$$ {#eq:rth-thomson-max}

::: figure fig:rth-one-atom {fig=q1-06-one-atom width=0.8 alt="A plot of the angle theta over theta max, from 0 to 1.1, against the impact parameter b over R, from 0 to 1. A curve rises from zero at the origin to a top of 1 at b over R equal to 0.71, marked by a dotted vertical line, and falls steeply back to zero at b over R equal to 1."}
The angle by which Thomson's sphere turns an alpha particle, against the impact parameter, @eq:rth-thomson-deflection. A line through the centre is not bent, and nor is a line that grazes the edge. The largest angle $\theta_\mathrm{max}$ belongs to $b = R/\sqrt{2}$.
:::

The numbers need the combination $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, which this chapter uses often. A femtometre is $\qty{1e-15}{m}$, so the radius of the gold atom is $R = \qty{1.593e5}{fm}$.

::: example ex:rth-thomson-largest (The largest deflection by one atom of gold)
An alpha particle of $\qty{5.0}{MeV}$ crosses a Thomson atom of gold. Find the largest angle through which the sphere can turn it. Compare it with the largest angle through which one electron can turn it.

By @eq:rth-thomson-max, $\theta_\mathrm{max} = 79 \times \qty{1.440}{MeV.fm}/(\qty{5.0}{MeV} \times \qty{1.593e5}{fm}) = \qty{1.43e-4}{rad}$, which is $0.0082°$. An electron at rest is 7294 times lighter than the alpha particle. A heavy body that hits a light one at rest turns at most through the angle whose sine is the ratio of the masses (@exr:rth-heavy-light). Here that angle is $1/7294 = \qty{1.37e-4}{rad}$, or $0.0079°$. Both angles are about a hundredth of a degree. At $\qty{7.7}{MeV}$ the sphere gives only $0.0053°$, because $\theta_\mathrm{max}$ falls as $1/K$.
:::

## Many small pushes

A foil is many atoms thick. Rutherford's gold foil of 1911 was about $t = \qty{0.4}{\micro m}$ thick [@rutherford1911]. An alpha particle meets an atom when its line passes within $R$ of the centre of the atom. Each atom offers the disc $\pi R^2$ to the particle, so the particle meets

$$
N = n\pi R^2 t = \frac{3t}{4R}
$$ {#eq:rth-atoms-crossed}

atoms on its way through; the second form uses @eq:rth-atom-radius. For the foil of Rutherford this is $N = 1883$.

Each atom turns the particle by a small angle. The push lies in the plane that holds the line and the centre of the atom, so its direction around the beam is random. The angle of the particle is then a small vector across the beam, the sum of $N$ small vectors in random directions, @fig:rth-random-walk. This is a random walk. The vectors cancel in part, so the sum grows more slowly than $N$. For independent steps the mean squares add: the mean square of the sum is $N$ times the mean square of one step.

::: figure fig:rth-random-walk {fig=q1-06-random-walk width=1 alt="A plot of the angle of the alpha particle in degrees, from minus 0.4 to 0.4, against the number of atoms crossed, from 0 to 1883. Eight jagged paths start at zero on the left and wander up and down; at the right end they are spread between about minus 0.2 and 0.2 degrees. Two dashed curves, symmetric about zero, start at zero and widen as the square root of the number of atoms, reaching plus and minus 0.13 degrees at the right end."}
A simulation of the angle of eight alpha particles of $\qty{7.7}{MeV}$ in a gold foil of Thomson atoms. The plot shows one component of the angle across the beam. Each step is the push of one atom, @eq:rth-thomson-deflection, with a random impact parameter and a random direction. The dashed curves show the root mean square of one component, $\theta_0/\sqrt{2}$, which grows as $\sqrt{N}$.
:::

What is the mean square of one step? The impact parameter is random over the disc of the atom, so $u = b^2/R^2$ is spread evenly from 0 to 1. By @eq:rth-thomson-deflection, the square of the angle is $4\theta_\mathrm{max}^2\,u(1 - u)$. The mean of $u(1 - u)$ over this range is $\frac{1}{2} - \frac{1}{3} = \frac{1}{6}$. So the mean square of one step is $\frac{2}{3}\theta_\mathrm{max}^2$, and after $N$ atoms the mean square angle is

$$
\theta_0^2 = \frac{2}{3}N\theta_\mathrm{max}^2.
$$ {#eq:rth-thomson-width}

For alpha particles of $\qty{7.7}{MeV}$ in Rutherford's foil, $\theta_0 = \sqrt{1255.6} \times 0.00531° = 0.188°$.

The sum of many small independent steps has a normal distribution in each component across the beam. The size $\theta$ of the angle then follows the Rayleigh law. The share of particles turned through more than $\theta$ is

$$
P(>\theta) = \exp\left(-\frac{\theta^2}{\theta_0^2}\right).
$$ {#eq:rth-rayleigh}

The law holds when $N$ is large, the steps are independent, and each step is small. The most likely angle is $\theta_0/\sqrt{2}$, which is $0.133°$ here. The electrons add their own pushes of the same small size, so they widen the cone a little but do not change its kind.

Geiger measured this cone in 1910 [@geiger1910]. He counted the alpha particles that came through thin foils at each small angle. For a gold foil of Rutherford's thickness the most likely angle was about $0.87°$ [@rutherford1911]. This is larger than the model gives, but still less than a degree.

## The chance of 90°

The Rayleigh law falls fast, because the angle enters squared in the exponent. Give the model the cone that Geiger measured: a most likely angle of $0.87°$ means $\theta_0 = \sqrt{2} \times 0.87° = 1.23°$. Then by @eq:rth-rayleigh the share turned through more than $3°$ is $2.6 \times 10^{-3}$. The share beyond $5°$ is $6.7 \times 10^{-8}$, and beyond $10°$ it is $10^{-28.7}$, @fig:rth-angle-tail. Beyond $90°$, the exponent is $-(90/1.23)^2 = -5351$, and the share is

$$
P(>90°) = \mathrm{e}^{-5351} = 10^{-2324}.
$$ {#eq:rth-thomson-90}

This is not a small chance but no chance at all. A source of alpha particles sends out about $10^{11}$ particles per second for each gram of radium. Even a source that had run since the start of the universe would not give one particle beyond $90°$. Yet in the data of Geiger and Marsden, such a foil turned about one particle in 20 000 through some $90°$ [@rutherford1911]. So the large angles must come from one large push, not from many small ones. The next section follows this idea.

::: figure fig:rth-angle-tail {fig=q1-06-angle-tail width=1 alt="A plot of the base-ten logarithm of the share of alpha particles turned through more than theta, from 0 down to minus 30, against theta in degrees from 0 to 10. A curve starts at 0 on the left and falls ever faster, like a downward parabola: through about minus 2.6 at 3 degrees and minus 7.2 at 5 degrees, both marked by dots, to minus 28.7 at 10 degrees. A text at the lower left says that at 90 degrees the value is minus 2324."}
The share of alpha particles turned through more than $\theta$ by many small pushes, @eq:rth-rayleigh, on a logarithmic scale. The width is the one that Geiger measured for gold, a most likely angle of $0.87°$. At $90°$ the share is $10^{-2324}$, far below the plot.
:::

::: check chk:rth-thomson-atom
1. Aluminium has the density $\qty{2.70}{g/cm^3}$ and the molar mass $\qty{26.98}{g/mol}$. Find the radius of a Thomson atom of aluminium, and the largest angle through which it turns an alpha particle of $\qty{7.7}{MeV}$.
2. Why does the angle of a particle after $N$ atoms grow as $\sqrt{N}$ and not as $N$?
3. You double the thickness of the foil. By what factor does $\theta_0$ change? What happens to the share of particles beyond $5°$, if it was $6.7 \times 10^{-8}$?
:::
