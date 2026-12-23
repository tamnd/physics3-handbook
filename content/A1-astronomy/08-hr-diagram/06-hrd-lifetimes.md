---
title: Lifetimes and clusters
---

A heavy star holds more fuel than a light one, but it burns the fuel far faster. The mass-luminosity relation tells how much faster, so it tells how long each star stays on the main sequence. Clusters of stars born together test this rule. Their HR diagrams show which stars have used up their fuel, and so the age of each cluster.

## The lifetime against mass

Chapter 7 defined the main-sequence lifetime as the time a star burns hydrogen at its centre (@sec:str-fusion). The fuel grows as the mass $M$ and is spent at the rate $L$, so the lifetime goes as $M/L$. The Sun lasts about ten billion years (@ex:str-lifetime). With $L \propto M^a$ from @eq:hrd-mass-luminosity, the lifetime goes as $M^{1-a}$. We take $a = 3.5$:
$$ t_\mathrm{MS} \propto \frac{M}{L} \propto M^{-2.5} , \qquad t_\mathrm{MS} \approx \qty{1.0e10}{yr} \times \left( \frac{M}{M_\odot} \right)^{-2.5} . $$ {#eq:hrd-lifetime}
A star twice as heavy as the Sun lives $2^{-2.5} = 0.18$ times as long, and a star ten times as heavy $10^{-2.5} = 0.003$ times as long.

Why take 3.5, when the fit of @lab:hrd-mass-luminosity gives 3.86? The rule $t \propto M/L$ assumes that every star burns the same share of its hydrogen as the Sun, and this holds only roughly. Models of stars follow the burning in detail. The lifetimes they compute fall as $M^{-2.5}$ from 1.7 to $40\,M_\odot$ [@fraknoi2022, Table 22.1], so @eq:hrd-lifetime uses the round value 3.5. @fig:hrd-lifetime compares the two.

::: figure fig:hrd-lifetime {fig=a1-08-lifetime width=0.8}
The main-sequence lifetime against the mass, both on log scales. The line is @eq:hrd-lifetime. The dots are the lifetimes of the OpenStax text for stars of the types O5 to M0, computed with models of stars [@fraknoi2022, Table 22.1]. The dashed line is the age of the Universe, 13.8 billion years [@planck2020]. The two open squares are the stars of @ex:hrd-lifetimes.
:::

From the F0 star of $1.7\,M_\odot$ to the O5 star of $40\,M_\odot$, the line and the models agree within 3 percent. Below the Sun they part. The line gives 18 billion years for the K0 star of $0.8\,M_\odot$, against 14 billion from the models. For the M0 star of $0.4\,M_\odot$ it gives 99 billion, against 200 billion. So @eq:hrd-lifetime is a rule of thumb, good to 15 percent from 1 to $40\,M_\odot$ and to a factor of 2 below.

::: example ex:hrd-lifetimes (A heavy and a light star)
Find the main-sequence lifetimes of stars of $2\,M_\odot$ and of $0.5\,M_\odot$ from @eq:hrd-lifetime.

For $2\,M_\odot$, $2^{-2.5} = 1/5.66 = 0.177$, so $t_\mathrm{MS} = \qty{1.8e9}{yr}$, 1.8 billion years. For $0.5\,M_\odot$, $0.5^{-2.5} = 5.66$, so $t_\mathrm{MS} = \qty{5.7e10}{yr}$, 57 billion years.

The light star lives 32 times longer, though it has only a quarter of the fuel. Its lifetime is four times the age of the Universe, 13.8 billion years [@planck2020]. So no star of half a solar mass has yet left the main sequence. The star of $2\,M_\odot$ has the fuel of two Suns but shines like 11 of them, by @eq:hrd-mass-luminosity with $a = 3.5$.
:::

## Star clusters

A **star cluster** is a group of stars born from one cloud of gas at nearly the same time, with the same make-up [@fraknoi2022, Section 22.2]. Its stars also lie at nearly the same distance from us. So one distance modulus turns all their magnitudes into absolute ones, and the stars differ mainly in mass. A cluster is an experiment that nature has set up: stars of many masses, all of the same age.

Clusters come in two kinds [@fraknoi2022, Table 22.3]. Open clusters lie in the disk of the Galaxy, and there are thousands of them. Each holds 50 to a thousand stars or more, in a region less than $\qty{9}{pc}$ across. Most are a few hundred million years old or younger. Globular clusters lie in the halo and the central bulge of the Galaxy, and about 150 are known. Each holds $10^4$ to $10^6$ stars, in a ball 15 to $\qty{140}{pc}$ across, and they are billions of years old. Chapter 10 places both kinds in the Galaxy.

## The turn-off

In a cluster of age $t$, the stars whose main-sequence lifetime is shorter than $t$ have used up the hydrogen at their centres. The heaviest stars go first. So the main sequence of a cluster ends at the top, at the mass whose lifetime equals the age. The **main-sequence turn-off** is the point at the top of the main sequence of a cluster, where its stars begin to leave the main sequence [@fraknoi2022, Section 22.3]. The older the cluster, the lower the turn-off. Solve @eq:hrd-lifetime for the mass at the turn-off:
$$ \frac{M_\mathrm{to}}{M_\odot} = \left( \frac{t}{\qty{1.0e10}{yr}} \right)^{-0.4} . $$ {#eq:hrd-turn-off-mass}

@fig:hrd-clusters shows three open clusters from Gaia DR3, the Pleiades, the Hyades and M67. The members are those of Gaia Collaboration, Babusiaux and others, and each absolute magnitude uses the distance modulus they found for the cluster [@babusiaux2018; @vallenari2023]. The three diagrams share the main sequence of the lower part, but their tops differ.

::: figure fig:hrd-clusters {fig=a1-08-clusters width=1 interactive=hrd-cluster-age}
The HR diagrams of three open clusters, absolute magnitude $M_G$ against colour $G_\mathrm{BP} - G_\mathrm{RP}$ from Gaia DR3 [@vallenari2023]. The members and the distance moduli 5.667 (the Pleiades), 3.389 (the Hyades) and 9.726 (M67) are those of Babusiaux and others [@babusiaux2018]. No correction is made for dust, which makes the Pleiades and M67 a few hundredths of a magnitude redder. The grey line is the main sequence of the mean dwarfs [@pecaut2013]. The dashed line is a sketch of the turn-off. Its luminosity comes from the age of Babusiaux and others, by @eq:hrd-turn-off-mass and @eq:hrd-mass-luminosity with $a = 3.5$. It is drawn at the $M_G$ of a mean dwarf of that luminosity. In the moving figure, a slider sets the age, and the turn-off moves along the main sequence of all three clusters.
:::

The Pleiades are the youngest, at about 110 million years [@babusiaux2018]. Their main sequence runs up to the brightest star of the list, Pleione, at $M_G = -0.5$, and no giant has yet appeared. By @eq:hrd-turn-off-mass the turn-off lies at about $6\,M_\odot$, above the top of the list. So where are the heavier stars of the cluster? The six brightest stars of the cluster, Alcyone, Atlas, Electra, Maia, Merope and Taygeta, are not among the members of the list. They would extend the top of the diagram towards that turn-off.

The Hyades, at about 790 million years [@babusiaux2018], have lost their heavier stars. Their main sequence ends near $M_G = 0.8$ at $G_\mathrm{BP} - G_\mathrm{RP} = 0.2$, among the A stars. Two giants sit at the upper right, near $M_G = 0$. M67 is older still, at about 3.5 billion years [@babusiaux2018]. Its main sequence ends near $M_G = 3$, at stars only a little hotter than the Sun. Above the turn-off a branch of stars leads to the right, towards the giants.

::: example ex:hrd-cluster-age (The age of M67 from its turn-off)
In @fig:hrd-clusters the main sequence of M67 ends near $M_G = 3.0$, at $G_\mathrm{BP} - G_\mathrm{RP} = 0.7$. Find the age of the cluster.

The stars at the turn-off have nearly the colour of the Sun, so nearly the same bolometric correction. Their luminosity then follows from the difference of $M_G$ with a G2 V star, $M_G = 4.64$ [@pecaut2013]:
$$ \frac{L}{L_\odot} = 10^{-0.4\,(3.0 - 4.64)} = 10^{0.66} = 4.5 . $$
By @eq:hrd-mass-luminosity with $a = 3.5$, the mass is $4.5^{1/3.5}\,M_\odot = 1.54\,M_\odot$. By @eq:hrd-lifetime, $t_\mathrm{MS} = \qty{1.0e10}{yr} \times 1.54/4.5 = \qty{3.4e9}{yr}$. The stars at the turn-off are ending their lives on the main sequence now, so the cluster is about 3.4 billion years old.

Babusiaux and others fit models of stars to the whole diagram and find 3.5 billion years [@babusiaux2018], close to our value. The turn-off is hard to read to better than 0.3 magnitudes. That changes $L$ by 30 percent and the age by 20 percent.
:::

From a turn-off at $M_G = 0.8$, the same steps give the Hyades an age of 0.8 billion years. This agrees with the 790 million years of Babusiaux and others. The dashed lines of @fig:hrd-clusters run the steps backwards, from the age to the turn-off. For the Hyades and M67 they fall close to the ends of the main sequences. So @eq:hrd-lifetime holds for ages from 0.8 to 3.5 billion years.

The globular clusters are older still, and the youngest of them are about 11 billion years old [@fraknoi2022, Section 22.3]. By @eq:hrd-turn-off-mass their turn-off stars have $0.96\,M_\odot$, a little less than the Sun. These clusters are among the oldest objects in the Galaxy.

::: check chk:hrd-lifetimes
1. Star P has 4 times the mass of star Q. By @eq:hrd-lifetime, how many times longer does Q stay on the main sequence?
2. Why does the main sequence of an old cluster end lower on the diagram than that of a young one?
3. A cluster is 1 billion years old. Find the mass at its turn-off.
4. Why do the stars of a cluster make a better test of the lifetimes than the stars near the Sun?
:::
