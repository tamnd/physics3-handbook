---
title: The Hubble law
---

On 17 September 1912, Vesto Slipher of the Lowell Observatory exposed a plate of the Andromeda nebula for 6 hours and 50 minutes [@slipher1913]. The faint spectrum showed the dark lines of a crowd of stars, shifted towards the blue. By the end of the year he had four plates, and they gave velocities from 284 to $\qty{308}{km/s}$. Andromeda comes towards us at about $\qty{300}{km/s}$, the greatest velocity of any object then measured. This section follows the velocities of the nebulae from Slipher's plates to Hubble's law of 1929. Then it redraws the law with the distances of today.

## Slipher's nebulae

Slipher kept on. By 1917 he had the velocities of 25 spiral nebulae, and @fig:hub-slipher shows them [@slipher1917, p. 405]. Four of them come towards us: M31, its small companion NGC 221, M33 (NGC 598) and M81 (NGC 3031). The other 21 move away, the fastest at $\qty{1100}{km/s}$. Slipher put the error of each velocity at up to $\qty{100}{km/s}$ [@slipher1917, p. 406].

::: figure fig:hub-slipher {fig=a1-11-slipher width=0.8}
The radial velocities of 25 spiral nebulae measured by Slipher by 1917 [@slipher1917, p. 405], in the data set `hubble1929`. Each box is one nebula with its NGC number, stacked in bins of $\qty{200}{km/s}$. The four white boxes come towards us; the 21 grey boxes move away. The dashed line is the mean velocity, $\qty{502}{km/s}$.
:::

The mean of the 25 speeds, without their signs, is $\qty{573}{km/s}$. Slipher wrote 570, about thirty times the mean speed of the stars [@slipher1917, p. 407]. With their signs the mean is $\qty{502}{km/s}$, so on average the nebulae move away. Slipher read this as a motion of our Galaxy through the nebulae, at about $\qty{700}{km/s}$ [@slipher1917, p. 409]. He also saw in the large speeds a hint that the spirals are stellar systems at great distances. What he lacked were the distances.

## Hubble's table

Twelve years later, Hubble had distances. His Cepheids of @sec:hub-cepheids put M31 far outside our Galaxy. In January 1929 he sent a short paper to the Proceedings of the National Academy of Sciences [@hubble1929]. Its Table 1 gives the distances $r$ and the velocities $v$ of 24 nebulae, drawn in @fig:hub-hubble1929 [@hubble1929, p. 169].

The distances rest on three kinds of standard candle [@hubble1929, pp. 168-169]. For the 6 nearest objects, Hubble used Cepheids, novae and other stars whose type he knew. For 14 more he took the brightest stars of each nebula, and assumed that they all have the same absolute magnitude, $M = -6.3$. For 4 nebulae of the Virgo cluster he used the mean luminosity of its nebulae, and set it at $\qty{2.0}{Mpc}$. Four velocities were new, by Milton Humason. Ten more are those of Slipher's list of 1917, to the kilometre per second.

::: figure fig:hub-hubble1929 {fig=a1-11-hubble1929 width=0.8}
The 24 nebulae of Hubble's Table 1 [@hubble1929, p. 169], in the data set `hubble1929`: the velocity against the distance. The solid line is the least-squares line through the origin, with the slope $\qty{424}{km/(s Mpc)}$. The dashed line is Hubble's round value, $\qty{500}{km/(s Mpc)}$. The four points at $\qty{2.0}{Mpc}$ are the Virgo cluster.
:::

"The data in the table indicate a linear correlation between distances and velocities," Hubble wrote [@hubble1929, p. 170]. The points of @fig:hub-hubble1929 scatter widely, but the farther nebulae move away faster. Hubble had the velocities of 46 nebulae, but distances for only 24.

## The slope of a line through the origin

Write the law as $v = H d$, a line through the origin with the slope $H$. Take $n$ galaxies with distances $d_i$ and velocities $v_i$. Which slope fits them best? The best slope makes the sum of the squared residuals, $S = \sum (v_i - H d_i)^2$, as small as it can be. At the minimum $\mathrm{d}S/\mathrm{d}H = -2 \sum d_i (v_i - H d_i) = 0$, so
$$ H = \frac{\sum d_i v_i}{\sum d_i^2} , \qquad \sigma_H = \frac{s}{\sqrt{\sum d_i^2}} , $$ {#eq:hub-slope}
where $s$ is the spread of the residuals $v_i - H d_i$, with $n - 1$ in its mean. The error $\sigma_H$ comes from the scatter of the points about the line.

::: example ex:hub-slope-1929 (The slope of Hubble's data)
From the 24 rows of Hubble's Table 1, $\sum r_i^2 = \qty{29.518}{Mpc^2}$ and $\sum r_i v_i = \qty{12514}{km.Mpc/s}$. Find the slope and its error.

By @eq:hub-slope,
$$ H = \frac{\qty{12514}{km.Mpc/s}}{\qty{29.518}{Mpc^2}} = \qty{423.9}{km/(s Mpc)} . $$
The residuals have a root mean square of $\qty{224}{km/s}$, so $s = \qty{224}{km/s} \times \sqrt{24/23} = \qty{229}{km/s}$. Then
$$ \sigma_H = \frac{\qty{229}{km/s}}{\sqrt{\qty{29.518}{Mpc^2}}} = \qty{42.2}{km/(s Mpc)} . $$
So $H = \qty{424}{km/(s Mpc)} \pm \qty{42}{km/(s Mpc)}$, a 10 percent error. The residuals run from $\qty{-412}{km/s}$ for NGC 3031 to $\qty{496}{km/s}$ for NGC 1068.
:::

Hubble did not fit this plain line. The Sun moves through the nebulae, so each velocity holds a part of that motion along the line of sight. Hubble fitted the slope $K$ and the three components $X$, $Y$, $Z$ of the motion of the Sun together:
$$ v = K r + X \cos\alpha \cos\delta + Y \sin\alpha \cos\delta + Z \sin\delta , $$ {#eq:hub-solar-fit}
with the right ascension $\alpha$ and the declination $\delta$ of each nebula. He found $K = \qty{465}{km/(s Mpc)} \pm \qty{50}{km/(s Mpc)}$ [@hubble1929, p. 170]. The program `hubblefit` below repeats his fit and gets $K = \qty{465}{km/(s Mpc)} \pm \qty{56}{km/(s Mpc)}$. Its motion of the Sun has $X = \qty{-69}{km/s}$, $Y = \qty{235}{km/s}$ and $Z = \qty{-200}{km/s}$, against Hubble's $-65$, 226 and $-195$. A fit of the 9 groups of nebulae gave him 513, and he took 500 as a round number [@hubble1929, pp. 170-171].

Two years before Hubble, Georges Lemaître had found the same proportion from an expanding universe in Einstein's theory. His 42 nebulae had a mean distance of $\qty{0.95}{Mpc}$ and a mean velocity of $\qty{600}{km/s}$, which gave $\qty{625}{km/(s Mpc)}$ [@lemaitre1927; @lemaitre2013, p. 1643]. His paper appeared in French, in a Belgian journal, and went mostly unnoticed for three years [@luminet2013].

## What was wrong with the distances

The velocities of 1929 were good, but the distances were not. Cosmicflows-4 gives modern distances for all 24 of Hubble's objects [@tully2023], and @fig:hub-hubble-vs-modern compares them. Every one of Hubble's distances is too short. For the six members of the Local Group, the factor runs from 1.4 to 3.2. For the others it runs from 3.5 to 16.7, and the median of all 24 is 7.3. The Virgo cluster lies at 16.7 to $\qty{17.7}{Mpc}$, not $\qty{2.0}{Mpc}$.

::: figure fig:hub-hubble-vs-modern {fig=a1-11-hubble-vs-modern width=1}
Hubble's distances against those of today, in the data set `cf4-hubble`. (a) The distance $d$ of each of the 24 objects in Cosmicflows-4 [@tully2023] against Hubble's distance $r$ [@hubble1929, p. 169], on logarithmic axes. The dashed line is $d = r$ and the solid line $d = 7.3\,r$, the median ratio. (b) Hubble's velocities against the modern distances. The solid line is the fit through the origin, $\qty{51.1}{km/(s Mpc)}$; the dashed line is the slope of today's law, $\qty{73.4}{km/(s Mpc)}$.
:::

Why were all of them too short? Two errors worked in the same direction. In @sec:hub-cepheids, the zero point of the Cepheids was more than a magnitude too faint. And many of the "brightest stars" of Hubble's farther nebulae are knots of glowing gas, which outshine the brightest stars by about 1.8 magnitudes. In 1958 Allan Sandage put the two errors together at about 4.1 magnitudes [@sandage1958, p. 513]. That is a factor of $10^{4.1/5} = 6.6$ in distance, close to the median factor of 7.3.

Panel (b) puts Hubble's own velocities against the modern distances. The fit through the origin gives $\qty{51.1}{km/(s Mpc)} \pm \qty{4.0}{km/(s Mpc)}$, and with the motion of the Sun $K = \qty{53}{km/(s Mpc)} \pm \qty{5}{km/(s Mpc)}$. Hubble's slope was too large by a factor near 8, because his distances were too short by that factor. The points scatter by $\qty{183}{km/s}$ about the line. Within $\qty{18}{Mpc}$ the expansion gives at most about $\qty{1300}{km/s}$, so the peculiar velocities of the galaxies are a large part of each velocity. Hubble saw the law in data that barely showed it.

## The modern law

Today the law rests on thousands of galaxies, out to far greater distances. @fig:hub-modern-law shows the 988 galaxies of Cosmicflows-4 whose distances come from a type Ia supernova, out to $\qty{400}{Mpc}$ [@tully2023]. @sec:hub-distance-ladder explains these exploding stars. Each velocity is $c z$, measured against the cosmic microwave background. That is the frame in which the radiation left from the early universe looks the same all round (Chapter 12). The redshift $z$ is that of @eq:spc-redshift, so $v = c z$ by @eq:spc-radial-velocity.

::: figure fig:hub-modern-law {fig=a1-11-modern-law width=0.8 interactive=hub-hubble-law}
The Hubble law today: the velocity $v = c z$ against the distance for 988 galaxies with a type Ia supernova. The data are from Cosmicflows-4 [@tully2023], in the data set `cf4-hubble`. The velocities are measured against the cosmic microwave background. The grey bars are the errors of the distances, with a median of 7 percent. The line is the weighted fit through the origin, $v = \qty{73.4}{km/(s Mpc)}\, d$.
:::

::: law law:hub-hubble-law (The Hubble law) {evidence=lab:hub-sdss lean="none: a measured law"}
Galaxies beyond the Local Group move away from us with a velocity in proportion to their distance. Each galaxy also moves through space with a *peculiar velocity* of its own. That motion is a few hundred kilometres per second, so the law holds on average. The constant of proportion is the **Hubble constant** $H_0$.
:::

In symbols the **Hubble law** reads
$$ v = H_0\, d , $$ {#eq:hub-hubble-law}
where $v$ is the velocity of recession and $d$ the distance. The weighted fit of @fig:hub-modern-law gives $H_0 = \qty{73.39}{km/(s Mpc)} \pm \qty{0.17}{km/(s Mpc)}$. It gives each galaxy an extra spread of $\qty{300}{km/s}$ for its peculiar velocity, and the plain fit gives 72.88. The 771 galaxies within $\qty{200}{Mpc}$ give 73.83. The subscript 0 says that this is the value today: Chapter 12 shows that the rate of expansion changes with time.

Is $H_0$ then known to 0.2 percent? No: the error of 0.17 comes only from the scatter of the points. Every distance of Cosmicflows-4 rests on one zero point, from Cepheids and the tip of the red giant branch. That zero point is uncertain by about 4 percent, and it moves every distance, and so $H_0$, together. Cosmicflows-4 itself gives $H_0 = \qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$, with a possible systematic error of about 3 [@tully2023]. @sec:hub-distance-ladder follows the zero point down the ladder.

The law also bends at large distances. At $\qty{400}{Mpc}$ the redshift is near 0.1, and $c z$ is no longer the plain velocity of @eq:hub-hubble-law. The first correction for an expanding universe raises the fit to 75.77. Chapter 12 returns to it.

::: example ex:hub-100mpc (A galaxy at 100 Mpc)
Take $H_0 = \qty{70}{km/(s Mpc)}$. How fast does a galaxy at $\qty{100}{Mpc}$ move away? Where does its H-alpha line, at $\qty{656.28}{nm}$ at rest, appear?

By @eq:hub-hubble-law,
$$ v = \qty{70}{km/(s Mpc)} \times \qty{100}{Mpc} = \qty{7000}{km/s} . $$
Then $z = v/c = 7000/299\,792 = 0.0233$, and by @eq:spc-redshift the line appears at
$$ \lambda = (1 + z)\,\lambda_0 = 1.0233 \times \qty{656.28}{nm} = \qty{671.6}{nm} . $$
The line moves further into the red. A peculiar velocity of $\qty{300}{km/s}$ is 4 percent of $\qty{7000}{km/s}$, so the distance from the velocity is good to about 4 percent.
:::

::: example ex:hub-halpha (A distance from H-alpha)
The H-alpha line of a galaxy appears at $\qty{689.1}{nm}$. Find its redshift, its velocity and its distance, with $H_0 = \qty{70}{km/(s Mpc)}$.

By @eq:spc-redshift,
$$ z = \frac{\qty{689.1}{nm}}{\qty{656.28}{nm}} - 1 = 0.0500 . $$
The velocity is $v = c z = \qty{14990}{km/s}$, and by @eq:hub-hubble-law
$$ d = \frac{v}{H_0} = \frac{\qty{14990}{km/s}}{\qty{70}{km/(s Mpc)}} = \qty{214}{Mpc} . $$
The galaxy lies about 700 million light-years away. One spectrum gave a distance with no standard candle at all, once $H_0$ is known.
:::

## The Hubble time

The Hubble constant is a speed over a distance, so it has the unit of one over a time. Its inverse is the **Hubble time**,
$$ t_H = \frac{1}{H_0} . $$ {#eq:hub-hubble-time}
It has a plain meaning. Suppose every galaxy kept its speed. A galaxy at the distance $d$ with the speed $v = H_0 d$ then left our place a time $d/v = 1/H_0$ ago. That time is the same for every galaxy: all of them were together $t_H$ ago.

::: example ex:hub-hubble-time (The Hubble time for 70 and for 500)
Find $t_H$ for $H_0 = \qty{70}{km/(s Mpc)}$ and for Hubble's $\qty{500}{km/(s Mpc)}$. Compare each with the age of the Earth, $\qty{4.54e9}{yr}$ [@dalrymple2001]. One megaparsec is $\qty{3.0857e19}{km}$.

For 70,
$$ t_H = \frac{\qty{3.0857e19}{km}}{\qty{70}{km/s}} = \qty{4.408e17}{s} = \qty{1.397e10}{yr} , $$
about 14.0 billion years, three times the age of the Earth. For 500, the time is 7.14 times shorter, $\qty{1.956e9}{yr}$. That is 0.43 of the age of the Earth. Hubble's constant made the universe younger than the rocks of the Earth. Sandage's value of 1958 gave a Hubble time near 13 billion years, and the puzzle went away [@sandage1958, p. 513].
:::

## Every galaxy sees the same law

If every galaxy moves away from us, are we at the centre? Think of a loaf of raisin bread rising in the oven, @fig:hub-raisin. In one hour every length in the dough grows by half. At the start, seen from raisin A, a raisin 1 cm away moves away at $\qty{0.5}{cm/h}$, and one 4 cm away at $\qty{2}{cm/h}$. The speed is in proportion to the distance, with $H = \qty{0.5}{h^-1}$. Seen from raisin C, in the middle, the raisins move away by the same law.

::: figure fig:hub-raisin {fig=a1-11-raisin width=0.8 interactive=hub-raisin}
Raisin bread as a model of the Hubble law. (a) Five raisins, 1 cm apart. (b) One hour later every length has grown by half. Seen from A, the arrows show the speeds of the others in cm per hour: they grow in step with the distance. (c) The same loaf seen from C: the same law holds. No raisin is at the centre of the expansion.
:::

The algebra says the same. Suppose we see each galaxy $i$ at the place $\vec r_i$ with the velocity $\vec v_i = H_0 \vec r_i$. An observer on galaxy B sees galaxy $i$ at $\vec r_i - \vec r_B$, with the velocity
$$ \vec v_i - \vec v_B = H_0\, (\vec r_i - \vec r_B) . $$
This is the Hubble law again, with the same $H_0$. Every galaxy sees all others move away, and none of them is the centre. The raisins themselves do not grow; only the dough between them does. In the same way, galaxies and the stars in them are held together by gravity, and do not expand.

::: simulation sim:hub-hubblefit (Fitting the Hubble law) {sim=hubblefit}
The program `sims/A1/hubblefit` fits $v = H d$ through the origin, by @eq:hub-slope and by a weighted fit. The weights hold the error of the velocity, a spread of $\qty{300}{km/s}$ for the peculiar velocities and the error of the distance. It fits four sets: Hubble's 24 objects, the same with modern distances, 988 supernova galaxies and the 11 galaxies of @sec:hub-sdss-lab. The data sets are `hubble1929`, `cf4-hubble` and `sdss-galaxies`. It repeats Hubble's fit @eq:hub-solar-fit with the motion of the Sun. Its tests check the Hubble time and the slope of points made by hand. Synthetic galaxies made with $H = 70$ give 70 back within the error, and over 300 such sets the errors have the right size. Every slope of this section comes from its output. With `-in` it fits a table of your own.
:::

::: check chk:hub-hubble-law
1. A galaxy lies at $\qty{50}{Mpc}$. What velocity does @eq:hub-hubble-law give with $H_0 = \qty{70}{km/(s Mpc)}$?
2. Why did Hubble fit the motion of the Sun together with the slope $K$?
3. Hubble's distances were too short by a factor near 7. What did that do to his $H_0$, and to his Hubble time?
4. In the loaf of @fig:hub-raisin, a raisin 3 cm from you moves away at $\qty{1.5}{cm/h}$. How fast does a raisin 5 cm away move?
5. Why is the error of $\qty{0.17}{km/(s Mpc)}$ in the fit of @fig:hub-modern-law not the real uncertainty of $H_0$?
:::
