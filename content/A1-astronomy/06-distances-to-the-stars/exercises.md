---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the distance of a star as $d = 1/\varpi$, with $d$ in parsecs and $\varpi$ in arcseconds, and $M_{V,\odot} = 4.81$ for the Sun. Leave out the dimming by dust unless the problem asks for it.

## The true brightness of a star

::: exercise exr:dst-vega (Vega) {level=1 kind=computation}
Vega has $m_V = 0.03$ [@esa1997] and the parallax $\varpi = \qty{0.13023}{″} \pm \qty{0.00036}{″}$ [@vanleeuwen2007]. (a) Find its distance in parsecs and in light-years. (b) Find its distance modulus and its absolute magnitude. (c) How many times as much light in $V$ as the Sun does Vega send out?
:::

::: exercise exr:dst-sun-limit (How far could we see the Sun?) {level=1 kind=computation}
Take the limit of the eye in a dark sky as $m_V = 6$. (a) From what distance would the Sun be at the limit of the eye? (b) What magnitude would the Sun have, seen from Proxima Centauri, $\qty{1.30}{pc}$ away? (c) What magnitude would it have, seen from Deneb, about $\qty{433}{pc}$ away? Could an eye there see it? @fig:dst-exr-sun-limit draws the problem.
:::

::: figure fig:dst-exr-sun-limit {fig=a1-06-exr-sun-limit width=0.8}
The apparent magnitude of the Sun in $V$ against the distance on a log scale, from 0.1 pc to 1000 pc, with the fainter magnitudes up (@exr:dst-sun-limit). The dashed line is the limit of the eye, $m_V = 6$. The dotted lines mark the distances of Proxima Centauri [@reyle2021] and of Deneb [@vanleeuwen2007].
:::

::: exercise exr:dst-alpha-cen (The two stars of Alpha Centauri) {level=2 kind=computation}
In @ex:tel-double-star, Alpha Centauri A has $m_V = -0.01$ and B has $m_V = 1.33$ [@hoffleit1991], and the pair together has $m_V = -0.29$. The two stars share the parallax $\varpi = \qty{0.7430}{″}$ [@reyle2021]. (a) Find the distance and the distance modulus of the pair. (b) Find the absolute magnitudes of A and B. (c) How many times as much light in $V$ as the Sun does each star send out? What is the ratio of A to B? (d) Find the absolute magnitude of the pair in two ways: from its apparent magnitude, and from those of A and B with @eq:tel-sum.
:::

::: exercise exr:dst-antares (The distance of Antares) {level=2 kind=data}
In the Hipparcos catalogue Antares has $m_V = 1.06$ [@esa1997] and the parallax $\varpi = \qty{0.00589}{″} \pm \qty{0.00100}{″}$ [@vanleeuwen2007]. (a) Find the distance from $\varpi$, and the distances from $\varpi$ plus and minus its error. (b) Is the range of distances symmetric about the middle value? Use @fig:dst-exr-antares to say why. (c) Find the absolute magnitude for each of the three distances. (d) Compare the spread of (c) with the rule $2.17\, \sigma_\varpi / \varpi$ of @sec:dst-luminosity. Why does the rule do worse here than for Sirius?
:::

::: figure fig:dst-exr-antares {fig=a1-06-exr-antares width=0.8}
The distance $d = 1/\varpi$ against the parallax for Antares (@exr:dst-antares). The shaded band is the parallax of $\qty{0.00589}{″}$ plus and minus its error of $\qty{0.00100}{″}$ [@vanleeuwen2007], and the dashed lines carry its ends and its middle to the distance axis.
:::

::: exercise exr:dst-dust (Dust and the distance modulus) {level=3 kind=derivation}
The spectrum of a star tells its absolute magnitude, and the star has $m_V - M_V = 10.0$. (a) How far away is it, if no dust dims its light? (b) Dust between us and the star dims it by $A_V = 1.0$ magnitude. Find its distance now. By what factor was the answer of (a) wrong? (c) Suppose instead that the dust dims the light by $a = 1.0$ magnitude for each kiloparsec of path, so that $A_V = a\,d$. Show that the distance obeys $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10.0$, and solve it by trial to three figures. @fig:dst-exr-dust plots both sides.
:::

::: figure fig:dst-exr-dust {fig=a1-06-exr-dust width=0.8}
The difference $m_V - M_V$ against the distance on a log scale, from 100 pc to 2000 pc (@exr:dst-dust). Solid: space with no dust, @eq:dst-distance-modulus. Dashed: dust that dims the light by 1 magnitude for each kiloparsec. The level line marks $m_V - M_V = 10$.
:::
