---
title: Why is the night dark?
---

The darkness of the night looks like the dullest fact in astronomy, yet it sets a limit on the whole universe. Suppose space went on forever, filled with stars that had always shone. Then the whole sky would blaze. It does not, and the reason is the first piece of evidence in this chapter.

## The paradox

The puzzle is old: Kepler used it in 1610 to argue that the stars do not go on forever. Halley and de Chéseaux took it up in the 1700s [@harrison1987]. It carries the name of Wilhelm Olbers, a doctor and astronomer in Bremen, who wrote on it in 1823 [@olbers1823].

The argument rests on four assumptions. Space goes on without end, and stars fill it evenly on average, as trees fill a forest. The stars have shone forever, and on average they stand still. Now look in any direction. Your line of sight runs on until it meets the surface of a star. In a forest, in the same way, every line of sight ends on a trunk (@fig:bbg-forest). So every point of the sky looks like the surface of a star. The night sky should be as bright as the face of the Sun. This clash between a simple argument and the dark sky is **Olbers's paradox**.

::: figure fig:bbg-forest {fig=a1-12-forest width=0.8}
A forest seen from above, with trunks placed at random. Every line of sight from the centre ends on a trunk, most within a few metres. The mean distance to the first trunk, about $\qty{3}{m}$ here, is set by how many trunks there are and how thick they are.
:::

How bright would that be? The Sun covers $\qty{6.8e-5}{sr}$ of the sky, and the whole sky is $4\pi = \qty{12.6}{sr}$. A sky covered with suns would send us about 185 000 times the light of the Sun, from all sides at once. The Earth would heat up until it glowed as hot as the surface of the Sun.

## The sum of the shells

Olbers made the argument with numbers, by cutting space into thin shells around us. Take a shell of radius $r$ and thickness $\Delta r$, as in @fig:bbg-olbers-shells. If $n$ stars fill each unit of volume, the shell holds $n \cdot 4\pi r^2 \Delta r$ stars. Each star of luminosity $L$ sends us the flux $L/(4\pi r^2)$, by @eq:tel-inverse-square. So the whole shell sends
$$ F_\mathrm{shell} = n \cdot 4\pi r^2 \Delta r \cdot \frac{L}{4\pi r^2} = n L\, \Delta r . $$ {#eq:bbg-shell-flux}
The radius has dropped out. A far shell holds more stars, as $r^2$, and each of them looks fainter, as $1/r^2$. The two cancel, so every shell gives the same flux.

::: figure fig:bbg-olbers-shells {fig=a1-12-olbers-shells width=0.8}
Two shells of stars of the same thickness around us. The shell at $2r$ holds 4 times as many stars, each a quarter as bright. So every shell sends us the same light, and with shells without end the sky would have no limit to its light. Not to scale.
:::

Add up the shells out to the radius $R$, and the flux is $n L R$, which grows without limit as $R$ grows. That cannot be right, because the near stars hide the far ones. A star of radius $R_\star$ blocks the area $\sigma = \pi R_\star^2$ of the line of sight. A line of sight then runs on average a distance
$$ \lambda = \frac{1}{n \sigma} $$ {#eq:bbg-mean-free-path}
before it meets a star. This is the mean free path, the same quantity as for a molecule in a gas. Out to a distance $R$ much less than $\lambda$, the stars cover only the fraction $f = R/\lambda$ of the sky. The sum of the shells stops growing once $R$ passes $\lambda$, when the whole sky is covered. @fig:bbg-olbers-sum shows how the flux grows and then levels off.

::: figure fig:bbg-olbers-sum {fig=a1-12-olbers-sum width=0.8 interactive=bbg-olbers}
(a) The light of the sky as shells of stars are added out to the distance $R$, in units of the brightness $B_\odot$ of the face of the Sun. There is one star like the Sun in each cube $\qty{4000}{ly}$ on a side. In an endless, unchanging universe it grows without limit (dashed). In a universe 13.8 billion years old the sum stops at $\qty{13.8e9}{ly}$ (solid). (b) The fraction of the sky covered by stars against the age $t$, $f = 1 - e^{-t/t_\text{cover}}$ with $t_\text{cover} = \qty{3.8e24}{yr}$. Today $f = 3.7 \times 10^{-15}$. In the moving version you set the age of the universe of stars. You watch a patch of sky fill with discs and read $f$ and the light of the sky.
:::

::: example ex:bbg-covered (The covered sky)
Spread the stars of all the galaxies evenly through space. As a rough mean, take one star like the Sun in each cube $\qty{4000}{ly}$ on a side. Suppose the stars have shone for 10 billion years. What fraction of the sky do they cover?

The density is $n = 1/(\qty{4000}{ly})^3 = \qty{1.56e-11}{ly^{-3}}$. The Sun has the radius $\qty{6.96e8}{m} = \qty{7.36e-8}{ly}$, so $\sigma = \pi R_\star^2 = \qty{1.70e-14}{ly^2}$. By @eq:bbg-mean-free-path,
$$ \lambda = \frac{1}{n \sigma} = \frac{1}{\qty{1.56e-11}{ly^{-3}} \times \qty{1.70e-14}{ly^2}} = \qty{3.8e24}{ly} . $$
In 10 billion years, light can reach us from at most $\qty{1.0e10}{ly}$ away. So the stars cover the fraction
$$ f = \frac{R}{\lambda} = \frac{\qty{1.0e10}{ly}}{\qty{3.8e24}{ly}} = 2.6 \times 10^{-15} $$
of the sky. To cover it, light would need to come from 400 million million times farther than it has had time to travel.
:::

## The way out

Olbers thought that thin gas between the stars soaks up the far light. That cannot work, because gas that absorbs starlight warms up until it gives off as much as it takes in. Over endless time the gas would glow as bright as the stars [@harrison1987].

The way out was first seen by a poet, Edgar Allan Poe, in 1848. The dark gaps, he wrote, come from a background so distant "that no ray from it has yet been able to reach us" [@poe1848]. Poe did not believe it himself, but he had found the answer. Light moves at a finite speed, and the stars have not shone forever.

In 1901 Lord Kelvin did the sum with real numbers [@kelvin1901b]. He took a finite number of stars, each of which shines for a finite time. He found that they cover only a tiny part of the sky, as in @ex:bbg-covered. The stars that would fill the gaps are so far away that their light has not reached us yet. Seen this way, the dark sky says that the universe has a finite age. Even long-lived stars could not fill the gaps. A star like the Sun shines for about 10 billion years, while light would need $\qty{3.8e24}{yr}$ to cross the distance $\lambda$.

The expansion of the universe, which @sec:bbg-expansion describes, dims the far light a little more. Its redshift takes energy from each photon. But the age matters more than the expansion: without the redshift, the sky would still be dark [@harrison1987].

## The dark sky as an experiment

You can take part in this argument. On a clear moonless night, far from towns, let your eyes adapt for twenty minutes. Even then the sky between the stars is not fully black. Some faint light comes from the air itself, from dust in the Solar System and from stars too faint to see one by one. But it is far darker than 185 000 suns. That darkness is a measurement, and it says that the universe has not been shining forever.

There is another faint glow that your eyes cannot see. An old analogue television tuned between stations shows a snow of flickering dots. Most of that snow is noise from the set itself and from the warm ground and air. Less than one percent of it is radio noise from the whole sky. It is the light of the early universe, which @sec:bbg-cmb finds.

::: check chk:bbg-dark-night
1. List the four assumptions of Olbers's paradox. Which one does the modern answer drop?
2. Shell A has a radius of $\qty{100}{ly}$ and shell B of $\qty{1000}{ly}$, with the same thickness. How many times more stars does B hold, and how does its flux compare with that of A?
3. In @ex:bbg-covered, suppose the stars were 8 times more crowded. What fraction of the sky would they cover?
4. Why can dust between the stars not keep the sky dark forever?
:::
