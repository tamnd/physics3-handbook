---
title: The age and the fate
---

A universe of finite age must be older than everything in it. If astronomers found a star older than the universe, the whole picture would fail. This section finds the age in two ways, compares it with the oldest stars, and then follows the expansion forward. On the way it meets the biggest surprise of modern cosmology, an expansion that speeds up.

## The Hubble time

Suppose every galaxy had always moved away from us at the speed it has today. A galaxy at the distance $d$ moves at $v = H_0 d$ by @eq:bbg-hubble-parameter, so it would have left our place a time $d/v$ ago. That time is the same for every galaxy:
$$ t_\mathrm{H} = \frac{1}{H_0} . $$ {#eq:bbg-hubble-time}
It is called the Hubble time, and it is a first estimate of the age.

::: example ex:bbg-hubble-time (The Hubble time)
Find $1/H_0$ in years for $H_0 = \qty{67.4}{km/s/Mpc}$.

One megaparsec is $\qty{3.086e19}{km}$, so
$$ t_\mathrm{H} = \frac{\qty{3.086e19}{km}}{\qty{67.4}{km/s}} = \qty{4.58e17}{s} = \qty{14.5e9}{yr} . $$
A galaxy that kept its present speed would have taken 14.5 billion years to reach its present place, whatever its distance.
:::

The galaxies did not keep their speed, though. @fig:bbg-hubble-time draws the scale factor near today, with the straight line that keeps today's rate of growth. The line reaches $a = 0$ at 14.5 billion years ago, while the curve of the full model reaches it at 13.8 billion years ago. If only gravity had acted, slowing the expansion all along, the curve would bend down more steeply and meet zero sooner. A universe of matter only would be two thirds of the Hubble time old, 9.7 billion years. The full model of the Planck team, with matter and dark energy, gives $\qty{13.79e9}{yr}$, with an uncertainty of about 20 million years [@planck2020].

::: figure fig:bbg-hubble-time {fig=a1-12-hubble-time width=0.8}
The scale factor of the Planck model near today, and the straight line that keeps today's rate of growth. The line meets $a = 0$ at the Hubble time, 14.5 billion years ago. The curve meets it at the age of the universe, 13.8 billion years ago.
:::

## The oldest stars

The age of a star comes from a separate branch of physics, the theory of how stars burn. The best clocks are the globular clusters of @sec:mwy-globular-clusters, which hold some of the oldest stars of the galaxy. All the stars of a cluster formed at one time. The point where they leave the main sequence gives its age, as in @sec:hrd-lifetimes. The cooling of white dwarfs gives a second clock, and the decay of uranium in a few old stars a third.

In the 1990s these clocks seemed to break the model. The clusters came out at 12 to 16 billion years. A universe of matter only, with $H_0$ near $\qty{70}{km/s/Mpc}$, would be only about 9 billion years old. Today the ages agree. @fig:bbg-oldest-stars compares the oldest clusters and stars with the age of the universe. They are all younger than 13.8 billion years within their uncertainties, as they must be, and they formed within the first billion years or so.

::: figure fig:bbg-oldest-stars {fig=a1-12-oldest-stars width=0.8}
The ages of the oldest clusters and stars, with their uncertainties, against the age of the universe in the Planck model (band) [@valcin2020; @ying2023; @bond2013; @tang2021; @hansen2004; @planck2020]. For the white dwarfs of M4 only a lower limit is drawn. The Hubble time and the age of a universe of matter only are drawn as lines. The oldest objects formed within the first billion years or so.
:::

## The supernovae of 1998

How did the expansion change with time? Light from far away left long ago, so the far galaxies tell the past rate of growth. A slower expansion in the past would leave a far galaxy closer to us today than a steady one would, and so brighter. A faster expansion in the past would leave it farther away, and so fainter. To tell the two apart, astronomers needed lamps of known power that can be seen across billions of light-years.

Type Ia supernovae are such lamps. They are white dwarfs that explode when they pass a fixed mass (@sec:die-supernovae), so they all reach nearly the same peak, about $M = -19.3$. For a few weeks one of them outshines its whole galaxy. In the 1990s two teams searched for them at redshifts near 0.5. The Supernova Cosmology Project was led by Saul Perlmutter, and the High-Z Supernova Search Team by Brian Schmidt and Adam Riess.

In 1998 both teams reached the same result [@riess1998; @perlmutter1999]. At a redshift of 0.5 the supernovae were about 0.4 magnitudes fainter than a universe of matter only allows. They were fainter even than in an empty universe, which neither slows nor speeds up. They are farther away than any slowing expansion can place them, so the expansion has sped up while their light was on the way. @fig:bbg-sn-hubble shows their magnitudes against the redshift, beside the curves of three models. An expansion whose rate of growth increases is called an **accelerating expansion**. Perlmutter, Schmidt and Riess shared the Nobel Prize in Physics in 2011.

::: figure fig:bbg-sn-hubble {fig=a1-12-sn-hubble width=1}
The Hubble diagram of the supernovae of 1998 [@perlmutter1999]. Top: the distance modulus against the redshift. Bottom: the difference from an empty universe, which neither slows nor speeds up. The far supernovae lie above the curve of matter only, and fit a universe with 70 percent dark energy.
:::

The full model tells the story of the speed. @fig:bbg-speed shows the rate of growth $\dot a$ against time. For the first 7.7 billion years gravity slowed the expansion. Since then, from a redshift of about 0.63, it has sped up. We live in the era of acceleration. The near balance of slowing and speeding up is why the age comes out so close to the Hubble time.

::: figure fig:bbg-speed {fig=a1-12-speed width=0.8}
The rate of growth of the scale factor, $\dot a$, in units of $H_0$, against time in the Planck model. It falls while matter rules and has its lowest value 7.7 billion years after the start, at $z = 0.63$. Since then it has grown.
:::

## Dark energy

What pushes the expansion on? Matter and radiation both thin out as space grows, and their gravity slows the growth. To speed it up, the universe needs something whose density stays the same as space grows. Einstein had added such a term to his equations in 1917, the cosmological constant, and later dropped it. The supernovae brought it back. In general relativity, an energy that stays the same in every cubic metre pushes the expansion on rather than holding it back. That energy is called **dark energy**. It does not shine or absorb light, and its only known effect is on the expansion.

Its density is the flat line of @fig:bbg-density-a. Long ago matter was far denser, but matter thins out as $1/a^3$ and dark energy does not. The two became equal at $a = 0.77$, about 3.5 billion years ago, and dark energy has ruled since. @fig:bbg-makeup shows the make-up of the universe today, from the CMB and other data [@planck2020]. Dark energy is 68.5 percent, dark matter 26.5 percent, and the ordinary matter of the light elements of @sec:bbg-light-elements only 4.9 percent. All the stars, planets and gas that astronomers see belong to that last small part.

::: figure fig:bbg-makeup {fig=a1-12-makeup width=0.8}
The make-up of the universe today, from the Planck results [@planck2020]: dark energy 68.5 percent, dark matter 26.5 percent and ordinary matter 4.9 percent. Radiation and neutrinos are too small to show.
:::

## The fate

If dark energy stays the same, the expansion will never stop. @fig:bbg-fate follows the scale factor forward. Once dark energy rules, $a$ grows by a fixed factor in each fixed time, and doubles about every 12 billion years. A closed universe of matter only would turn back and fall together, but our universe is not of that kind. The CMB shows that space is flat to within a few parts in a thousand [@planck2020], and dark energy would win in any case.

::: figure fig:bbg-fate {fig=a1-12-fate width=0.8}
The scale factor from the start to 100 billion years, in the Planck model, for matter only and for a closed universe with $\Omega_\mathrm{m} = 2$. With dark energy the growth becomes exponential and $a$ doubles about every 12 billion years.
:::

In such a future the far galaxies drift out of sight. Their light is stretched more and more and arrives more and more slowly, and those beyond a certain distance can never send us light again. Our Local Group stays bound by its own gravity, and its galaxies will merge into one. In a hundred billion years an astronomer there would see that galaxy and a dark sky around it, with no other galaxies to measure.

## Open questions of 2026

The model of the Planck team fits the CMB, the light elements, the supernovae and the clustering of galaxies with six numbers. Several questions remain open, all the same. The first is the Hubble constant itself. The CMB with the model gives $\qty{67.4}{km/s/Mpc}$, with an uncertainty of 0.5 [@planck2020]. Cepheids and supernovae, the distance ladder of Chapter 11, give $\qty{73.0}{km/s/Mpc}$, with an uncertainty of 1.0 [@riess2022]. @fig:bbg-tension shows the two values and some others. The gap is larger than the uncertainties allow, and nobody yet knows whether a measurement or the model is at fault.

::: figure fig:bbg-tension {fig=a1-12-tension width=0.8}
Measurements of the Hubble constant with their uncertainties. The CMB with the Planck model gives a lower value than the distance ladder of Cepheids and supernovae, and the other two methods lie between them [@planck2020; @desi2025; @freedman2025; @riess2022].
:::

The second question is what dark energy is. The simplest answer is Einstein's constant. In 2025, though, a large survey of galaxies found hints that the density of dark energy changes with time [@desi2025]. The hints are not yet strong enough to settle the matter. The third question is what dark matter is, since no experiment has caught a particle of it. And the theory says how the universe grew from a hot dense state, but not where that state came from. Those questions belong to the physics of the coming decades.

::: check chk:bbg-age-and-fate
1. Find the Hubble time for $H_0 = \qty{73.0}{km/s/Mpc}$. Is it longer or shorter than for $H_0 = \qty{67.4}{km/s/Mpc}$?
2. Why would a universe of matter only be younger than its Hubble time?
3. A type Ia supernova at a redshift of 0.5 looks 0.25 magnitudes fainter than a model predicts. By what factor is it farther than the model's distance?
4. Why does dark energy rule the expansion today, if matter was far denser in the past?
:::
