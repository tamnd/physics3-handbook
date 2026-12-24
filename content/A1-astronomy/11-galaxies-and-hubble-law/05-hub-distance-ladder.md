---
title: The distance ladder
---

No single method measures every distance. Radar reaches across the Solar System, parallaxes across part of the Galaxy, and Cepheids to a few tens of megaparsecs. To reach the galaxies whose motion is mostly expansion, astronomers stack the methods. Each one takes its scale from the one below it, like the rungs of a ladder. This section climbs the ladder and follows the error that each rung adds. It ends with two values of $H_0$ that disagree.

## Why the ladder must reach far

The velocity of a galaxy is its share of the expansion plus its peculiar velocity. The peculiar velocities are a few hundred kilometres per second, and the fits of @sec:hub-hubble-law give each galaxy a spread of $\qty{300}{km/s}$. At $\qty{10}{Mpc}$ the expansion gives about $\qty{730}{km/s}$, so the peculiar velocity can reach 41 percent of it. At $\qty{100}{Mpc}$ it is 4 percent, and at $\qty{300}{Mpc}$ 1.4 percent. A good value of $H_0$ needs distances of hundreds of megaparsecs. Parallaxes fail long before that, and so do Cepheids.

## The rungs

The **distance ladder** is the chain of methods of measuring distance in which each method takes its zero point from the one below it. @fig:hub-ladder shows the range of each rung on one scale, from the Solar System to $\qty{800}{Mpc}$.

::: figure fig:hub-ladder {fig=a1-11-ladder width=1 interactive=hub-ladder}
The rungs of the distance ladder, on a logarithmic scale of distance in parsecs. Each thick bar covers the middle 90 percent of the distances of a method, and each thin line runs from the nearest to the farthest. Radar of Venus covers 0.28 to 1.72 au. The Gaia parallaxes are those of the 230 Cepheids of @fig:hub-pl-gaia. The other rows are the methods of the galaxies of Cosmicflows-4 [@tully2023], in the data set `cf4-hubble`. They are Cepheids (69 galaxies), type Ia supernovae (1004) and the tip of the red giant branch (446). Then come water masers (6), surface brightness fluctuations (469), the Tully-Fisher relation (12222) and the fundamental plane (42223). The arrows show which rung calibrates which. In the moving version you choose a rung and see the rungs that it calibrates.
:::

The bottom rung is radar. It gives the astronomical unit in metres to 3 m (@sec:kep-au), far too small an error to matter for any galaxy.

The second rung is parallax, @eq:dst-parallax. Its base line is the orbit of the Earth, so a parallax gives a distance in astronomical units, and radar turns it into metres. Gaia measures the parallax of a star of $G = 9$ to 14 to about 0.02 mas (@sec:dst-gaia). A Cepheid at $\qty{5}{kpc}$ has a parallax of 0.2 mas, so Gaia gets its distance to 10 percent. The 230 Cepheids of @fig:hub-pl-gaia have parallaxes at least ten times their errors, and they lie from 0.71 to $\qty{8.8}{kpc}$.

Two other anchors use geometry too. Twenty eclipsing binaries (@sec:hrd-binary-masses) give the distance of the Large Magellanic Cloud as $\qty{49.59}{kpc}$, to about 1 percent [@pietrzynski2019]. In the galaxy NGC 4258, one of Hubble's 24 objects, clouds of water vapour orbit the central black hole and shine as masers. Their motions give the distance by geometry, and Cosmicflows-4 puts the galaxy at $\qty{7.54}{Mpc}$ [@tully2023]. The ladder of the SH0ES team uses all three anchors [@riess2022].

The third rung is the Cepheids. Leavitt's law, @eq:hub-period-luminosity, takes its zero point from the anchors. The stars spread by 0.32 magnitudes about the law, so one Cepheid gives a distance to 15 percent. A galaxy with 25 Cepheids gives its distance to about 3 percent. A Cepheid of 10 days at $\qty{40}{Mpc}$ would appear at magnitude 29. Of the 69 Cepheid galaxies of Cosmicflows-4, 95 percent lie within $\qty{43}{Mpc}$, and the farthest at $\qty{80}{Mpc}$.

The fourth rung is the type Ia supernovae of @sec:die-supernovae. At its peak a type Ia reaches $M_B \approx -19$, 15 magnitudes or a million times brighter than a Cepheid of 10 days. At $\qty{400}{Mpc}$ a type Ia still appears at magnitude 19, within reach of a modest telescope. Few of them go off in galaxies near enough for Cepheids, and those few calibrate all the rest. SH0ES has 42 such supernovae [@riess2022].

## Type Ia supernovae as standard candles

Type Ia supernovae are not all alike. @fig:hub-snia-curves (a) shows 11 normal ones from the Carnegie Supernova Project [@krisciunas2017], in the data set `csp-snia`. Each distance here comes from the redshift and the Hubble law with $H_0 = \qty{70}{km/(s Mpc)}$. The time is the time at the supernova, $t/(1 + z)$; Chapter 12 explains the factor. The peaks run from $M_B = -19.17$ to $-18.65$, a spread of 0.142 magnitudes. The bright ones fade more slowly.

Can the speed of the fading then tell how bright the peak was? In 1993 Mark Phillips showed that it can [@phillips1993]. He measured the fall $\Delta m_{15}$ of the B magnitude in the 15 days after the peak. A supernova that fades fast is fainter at its peak. A straight line through the 11 peaks gives
$$ M_B = -18.950 + 0.592\,(\Delta m_{15} - 1.1) , $$ {#eq:hub-phillips}
with $\Delta m_{15}$ in magnitudes. Subtract the line from each peak, and the spread falls from 0.142 to 0.087 magnitudes. One corrected supernova then gives its distance to about 4 percent. The zero point $-18.950$ is only as good as the 70 that went into it. On the ladder it comes from the Cepheid galaxies instead.

::: figure fig:hub-snia-curves {fig=a1-11-snia-curves width=1}
The light curves in B of 11 normal type Ia supernovae [@krisciunas2017], 244 nights in all, in the data set `csp-snia`. The distances come from the redshifts and the Hubble law with $H_0 = \qty{70}{km/(s Mpc)}$, and the time is $t/(1 + z)$ from the peak in B. (a) As measured: the peaks spread by 0.142 magnitudes, and the slow curves, with $\Delta m_{15}$ below 1.1, lie higher. (b) Each curve moved by $-0.592\,(\Delta m_{15} - 1.1)$ by @eq:hub-phillips, and its time divided by its stretch, the width of the light curve. The peaks now spread by 0.087 magnitudes.
:::

## The error of each rung

Each rung passes its zero point up to the next one, and its error goes along with it. Errors in magnitudes add in quadrature when they are independent. An error in magnitudes then turns into a fraction of the distance:
$$ \frac{\sigma_d}{d} = \frac{\ln 10}{5}\,\sigma , \qquad \sigma^2 = \sigma_1^2 + \sigma_2^2 + \sigma_3^2 . $$ {#eq:hub-error-sum}
Here $\sigma_1$, $\sigma_2$ and $\sigma_3$ are the errors of three rungs in magnitudes, and $\ln 10/5 = 0.46$. Three rungs of 0.03 magnitudes each give $\sigma = 0.052$ magnitudes, a distance good to 2.4 percent. SH0ES puts the whole error of its $H_0$ at 1.4 percent, or 0.031 magnitudes [@riess2022].

Why not average the error away with more objects? Random errors shrink when many objects are averaged, but a zero point does not. The 0.32 magnitudes of one Cepheid drop to 0.064 for 25 stars. But if the parallaxes of the Cepheids are off, every rung above moves with them. In @sec:hub-cepheids, another law of dust and an offset of 0.022 mas in the parallaxes moved the zero point of our fit by 0.37 magnitudes. That is 19 percent in distance. Much of the work on the ladder is the hunt for errors of this kind.

Other methods give other ladders. The brightest red giants, at the helium flash of @sec:die-giants, all reach nearly the same luminosity. This tip of the red giant branch can replace the Cepheids. Surface brightness fluctuations measure how grainy an elliptical galaxy looks, since a farther galaxy looks smoother. The Tully-Fisher relation ties the luminosity of a spiral to its speed of rotation, @sec:mwy-rotation. The fundamental plane does the same for ellipticals, with the spread of the speeds of their stars. These methods reach tens of thousands of galaxies, and Cosmicflows-4 joins them all on one zero point [@tully2023].

## Two values of the Hubble constant

@fig:hub-h0-history shows how the measured $H_0$ has changed since 1927. Lemaître's 625 and Hubble's 500 fell to 75 in 1958, when Sandage corrected the distances [@sandage1958, p. 513]. For twenty years two schools argued for 50 and for 100 [@sandage1976; @devaucouleurs1979]. A large project of the Hubble Space Telescope settled the argument in 2001, with $72 \pm 8$ [@freedman2001].

::: figure fig:hub-h0-history {fig=a1-11-h0-history width=1}
The Hubble constant as measured from 1927 to 2023, each value from its paper, in the data set `h0-2022`. Dots come from the distance ladder; squares from the cosmic microwave background and a model of the universe. (a) All 14 values on a logarithmic scale. (b) The values since 1995 with their errors. The bands are the Planck value of 2018, $67.4 \pm 0.5$ [@planck2020], and the SH0ES value of 2022, $73.04 \pm 1.04$ [@riess2022], in kilometres per second per megaparsec.
:::

Since then a second method has come in. The cosmic microwave background is light from the early universe, and the pattern of its spots depends on the expansion (Chapter 12). With a model of the universe, the Planck satellite gives $H_0 = \qty{67.4}{km/(s Mpc)} \pm \qty{0.5}{km/(s Mpc)}$ [@planck2020]. The ladder of SH0ES, with three anchors, Cepheids and 42 supernovae, gives $\qty{73.04}{km/(s Mpc)} \pm \qty{1.04}{km/(s Mpc)}$ [@riess2022]. The two differ by 5.64, which is 4.9 times the error of the difference. This disagreement is the Hubble tension.

Other ladders fall on both sides. Cosmicflows-4 gives $\qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$, with a possible systematic error of about 3 [@tully2023]. Our fit of @fig:hub-modern-law, 73.39, uses its distances. With the tip of the red giant branch in place of the Cepheids, the result is 69.8 [@freedman2019]. Its errors are 0.8 from chance and 1.7 from the method, and it lies between the two.

The gap matters for the age of the universe. The Hubble time is 14.5 billion years for 67.4 and 13.4 billion years for 73.04. Which value is right? Either the ladder has an error larger than its makers think, or the model behind the Planck value lacks something; the question is open.

The zero point of the Cepheids is the first suspect. If the true absolute magnitude of every Cepheid is larger by $\Delta M$, then by @eq:dst-distance-modulus every distance shrinks by the factor $10^{-0.2\Delta M}$. Since $H_0 = v/d$,
$$ H_0' = 10^{0.2\,\Delta M}\, H_0 , $$ {#eq:hub-zero-point}
where $H_0'$ is the new value. A negative $\Delta M$, brighter Cepheids, makes every distance larger and $H_0$ smaller.

::: example ex:hub-zero-point (The shift that would close the tension)
How large a shift $\Delta M$ of the zero point of the Cepheids brings the SH0ES value, 73.04, down to the Planck value, 67.4?

By @eq:hub-zero-point,
$$ \Delta M = 5 \log_{10} \frac{67.4}{73.04} = -0.175 . $$
The Cepheids would have to be 0.175 magnitudes brighter than SH0ES takes them, and every distance 8.4 percent larger. That is 17 times the error of 0.01 in the zero point of @eq:hub-period-luminosity, and nearly 6 times the whole error of SH0ES. Our own fit of @sec:hub-cepheids moved by twice this much with a change of dust law. SH0ES checks such choices in many ways and still finds a gap of about 5 standard deviations [@riess2022].
:::

::: check chk:hub-distance-ladder
1. Why does a good value of $H_0$ need galaxies farther than about $\qty{100}{Mpc}$?
2. Which rung calibrates the type Ia supernovae, and what calibrates that rung?
3. Two independent rungs have errors of 0.04 and 0.03 magnitudes. How good is the distance, in percent?
4. What does @eq:hub-phillips correct, and how much does it shrink the spread of @fig:hub-snia-curves?
5. Which two values of $H_0$ make up the Hubble tension, and how is each measured?
:::
