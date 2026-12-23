---
title: Expanding space
---

Chapter 11 found that far galaxies recede from us, with speeds in proportion to their distances. That law makes it look as if we sat at the centre of a great explosion, but we do not. One picture explains the law, and it puts no galaxy at the centre: space itself grows, and it carries the galaxies apart.

## The scale factor

Pick any two galaxies far apart, and call the distance between them today $d_0$. If the universe grows in the same way everywhere, then at time $t$ that distance is
$$ d(t) = a(t)\, d_0 . $$ {#eq:bbg-scale}
The number $a(t)$ is the **scale factor**. It has no unit, it is the same for every pair of galaxies, and today $a = 1$. When $a$ was $1/2$, every distance between far galaxies was half as large as now. So one function of time describes the growth of the whole universe. @fig:bbg-scale-factor shows $a(t)$ for a few models.

::: figure fig:bbg-scale-factor {fig=a1-12-scale-factor width=0.8}
The scale factor $a$ against time in four models, each scaled so that $a = 1$ today (dots). With matter and dark energy the universe is 13.8 billion years old and its growth speeds up [@planck2020]. With matter only it would be 9.7 billion years old, and empty 14.5 billion. A closed universe with $\Omega_\mathrm{m} = 2$ would be 8.3 billion years old and would turn back at 46 billion.
:::

The galaxies do not stretch with $a$. A galaxy is held together by its own gravity, as the Solar System is, and an atom by electric forces. The scale factor counts only the distances between objects that no force binds, such as galaxies in different groups.

## The Hubble law from the scale factor

How fast does the distance grow? Take the rate of change of @eq:bbg-scale, with $\dot a$ for the rate of change of $a$. The distance $d_0$ is fixed, so the speed of recession is $v = \dot a\, d_0$. Write $d_0 = d/a$:
$$ v = \frac{\dot a}{a}\, d = H\, d , \qquad H = \frac{\dot a}{a} . $$ {#eq:bbg-hubble-parameter}
This is the Hubble law, and it comes out of the scale factor with no further assumption. The Hubble constant is the value of $H$ today, $H_0 = \qty{67.4}{km/s/Mpc}$ [@planck2020]. It is constant across space at one moment, but it changes with time.

The law looks the same from every galaxy. @fig:bbg-grid shows a grid of galaxies at two times, with the scale factor doubled between them, so every distance doubles. Seen from galaxy A, B moves off by one step and C by two, so C recedes twice as fast. Seen from C, the same holds. Every galaxy sees all the others recede, faster the farther they are. No galaxy is at the centre, and nothing marks an edge.

::: figure fig:bbg-grid {fig=a1-12-grid width=1}
A grid of galaxies that doubles in size between time 1 and time 2. Seen from A or from B the picture is the same. Every galaxy moves away, and one twice as far moves twice as far, $v \propto d$. No galaxy is the centre.
:::

A common picture is a balloon with dots drawn on it (@fig:bbg-balloon). As the balloon swells, every dot moves away from every other, and no dot is the centre. The picture has two faults. The surface of a balloon has two dimensions, and space has three. And a balloon has an inside and an outside, while space has nothing outside it to grow into. Only the surface of the balloon stands for space.

::: figure fig:bbg-balloon {fig=a1-12-balloon width=0.8}
As the balloon grows, the dots keep their size and every distance between them grows by the same factor. What the picture gets wrong: the surface is the whole of space, and there is no inside or outside.
:::

## The cosmological redshift

Light from a far galaxy travels for a long time before it reaches us. All that time space grows, and the wave grows with it, because its crests are carried apart like two galaxies. So the wavelength grows in proportion to the scale factor (@fig:bbg-stretch). Light that left the galaxy with wavelength $\lambda_\mathrm{em}$, when the scale factor was $a$, reaches us today with $\lambda_\mathrm{obs} = \lambda_\mathrm{em}/a$. By @eq:spc-redshift, the redshift is $z = (\lambda_\mathrm{obs} - \lambda_\mathrm{em})/\lambda_\mathrm{em}$, so
$$ 1 + z = \frac{\lambda_\mathrm{obs}}{\lambda_\mathrm{em}} = \frac{1}{a} . $$ {#eq:bbg-redshift}
This is the **cosmological redshift**. It is not a Doppler shift at the moment the light left. It counts how much the universe has grown while the light was on its way.

::: figure fig:bbg-stretch {fig=a1-12-stretch width=0.8 interactive=bbg-stretch}
Light emitted when the scale factor was 1/2 and received when it is 1. The wave keeps its 4 crests while the space it crosses doubles, so its wavelength doubles, and $1 + z = 1/a = 2$. In the moving version you grow $a$ from 1/1101 to 1. Photons from the surface of last scattering stretch into the infrared and then the microwaves. The radiation cools from $\qty{3000}{K}$ to $\qty{2.73}{K}$.
:::

::: example ex:bbg-half-size (Light from a smaller universe)
A galaxy sent out its light when the universe was half its present size. What redshift do we see? Its hydrogen line of rest wavelength $\qty{121.6}{nm}$, in the ultraviolet, reaches us at what wavelength?

The scale factor was $a = 1/2$. By @eq:bbg-redshift, $1 + z = 1/a = 2$, so $z = 1$. Every wavelength has doubled:
$$ \lambda_\mathrm{obs} = \frac{\lambda_\mathrm{em}}{a} = \frac{\qty{121.6}{nm}}{0.5} = \qty{243.2}{nm} . $$
The line is still in the ultraviolet. For $z = 1$ the formula $v = cz$ would give a speed equal to that of light. It does not apply, because the redshift measures the growth of $a$, not a speed.
:::

The redshift goes as $1/a$ with no limit. The James Webb Space Telescope sees galaxies with $z$ above 10. Their light left when the universe was less than a tenth of its present size.

## Distances in an expanding universe

How far away is a galaxy at $z = 1$? In a growing universe the question has more than one answer, because the distance changes while the light travels. @ex:bbg-z1 compares three of them. To compute them, one needs $a(t)$, which depends on what the universe holds. The numbers here come from the model that fits the data of the Planck satellite [@planck2020]. It is the model with matter and dark energy in @fig:bbg-scale-factor, and it returns later in the chapter.

::: example ex:bbg-z1 (Three distances to one galaxy)
A galaxy has $z = 1$. In the Planck model its light left 7.95 billion years ago, when the universe was 5.84 billion years old. How far has the light travelled, how far away was the galaxy then, and how far is it now?

The light has travelled for 7.95 billion years, so it has covered $\qty{7.95e9}{ly}$. The model gives the distance of the galaxy today as $\qty{11.1e9}{ly}$. At $z = 1$ the scale factor was $1/2$, so by @eq:bbg-scale the galaxy was then $\qty{11.1e9}{ly}/2 = \qty{5.55e9}{ly}$ away. The light set out across $\qty{5.55e9}{ly}$, and the space ahead of it grew while it travelled. So the trip took longer than 5.55 billion years. Meanwhile the galaxy moved on to $\qty{11.1e9}{ly}$.
:::

Astronomers mostly quote the redshift $z$, which they measure, and leave the distance to the model. @fig:bbg-distances shows the three distances against $z$. For small $z$ they agree, and the Hubble law gives $d = cz/H_0$, but for large $z$ they part.

::: figure fig:bbg-distances {fig=a1-12-distances width=0.8}
Three distances to a source at the redshift $z$ in the Planck model. They are the distance now, the light-travel distance ($c$ times the lookback time) and the distance when the light left. At $z = 1$ they are 11.1, 7.95 and 5.55 billion light-years. The distance now tends to 46 billion light-years, the edge of the observable universe. The light-travel distance tends to 13.8 billion.
:::

By @eq:bbg-hubble-parameter, a galaxy at the distance $c/H_0 = \qty{14.5e9}{ly}$ recedes today at the speed of light. Farther galaxies recede faster than light, and this breaks no law of physics. Relativity forbids anything from passing a nearby object faster than light, but it says nothing against the growth of the space between far objects. In the Planck model, a galaxy with $z$ above about 1.5 recedes today faster than light, and we still see it [@davis2004].

## The observable universe

Light has had 13.8 billion years to reach us. Does that mean we see out to $\qty{13.8e9}{ly}$? No, because space grew while the light travelled. The farthest objects whose light could have reached us by now are $\qty{46e9}{ly}$ away today. They form a sphere around us, the **observable universe** (@fig:bbg-observable), whose edge is a horizon, not a wall. A being in a galaxy far away has its own observable universe, centred on itself.

::: figure fig:bbg-observable {fig=a1-12-observable width=0.5}
The observable universe, a sphere around us whose edge is now 46 billion light-years away. Light from near the edge left 13.8 billion years ago, when that matter was much closer to us.
:::

We cannot see what lies beyond the horizon, but nothing suggests that the universe ends there. The galaxies near the edge look like those near us, and the light of the early universe is the same in every direction. As far as we can tell, the universe beyond looks the same.

::: check chk:bbg-expansion
1. Between two times the scale factor grows from 0.5 to 1. How do the distances between far galaxies change? And the size of the Milky Way?
2. Find $H$ for a universe in which $a$ grows by 1 percent in 140 million years.
3. A quasar has $z = 3$. What was the scale factor when its light left?
4. Why is the radius of the observable universe larger than 13.8 billion light-years?
:::
