---
title: Where is the centre?
---

On an evening in June, point binoculars at Hercules, between the bright stars Vega and Arcturus. A small fuzzy ball sits on one side of the Keystone, the four stars at the heart of the constellation. This is M13, a **globular cluster**. A telescope shows it as hundreds of thousands of old stars packed into a tight ball, $\qty{7.1}{kpc}$ away. The catalogue of William Harris lists 157 such clusters around the Milky Way [@harris1996]. Where they lie on the sky gave the first true map of the galaxy.

## The clusters lie on one side

Open clusters, like the Pleiades, lie along the band of the Milky Way in every direction. Globular clusters do not. @fig:mwy-globulars-sky shows them on the sky, in the same galactic coordinates as @fig:mwy-sky. They crowd toward one side, around Sagittarius, Scorpius and Ophiuchus, above and below the plane. More than half of them, 86 of the 157, lie within $\qty{30}{°}$ of the direction of the centre in Sagittarius. That patch covers only 7 percent of the sky. Almost none lie on the opposite side, toward Auriga.

::: figure fig:mwy-globulars-sky {fig=a1-10-globulars-sky width=1}
The 157 globular clusters of the Harris catalogue on a map of the whole sky in galactic coordinates, with the centre of the galaxy in the middle and the longitude growing to the left [@harris1996]. The 86 clusters inside the circle of radius $\qty{30}{°}$ around the centre are drawn in colour. The circle covers 7 percent of the sky.
:::

Harlow Shapley noticed this in 1918. If the clusters form a ball around the centre of the galaxy, then that centre lies far away in Sagittarius. The Sun is far from it. To place the centre, he needed the distance of each cluster.

## Distances from variable stars

Shapley used the stars in the clusters that change their brightness. In a globular cluster, many of them change with a period of about half a day, and all of them have about the same mean brightness. They are the RR Lyrae stars, named after the first one found. Their mean absolute magnitude is about $M_V = +0.6$ [@harris1996]. So their mean magnitude $V$ in a cluster gives its distance by @eq:mwy-modulus-extinction.

::: example ex:mwy-m3 (The distance of M3)
The RR Lyrae stars of the globular cluster M3 have a mean magnitude $V = 15.64$, and the colour excess toward M3 is $E(B-V) = 0.01$ [@harris1996]. Find its distance.

By @eq:mwy-rv, $A_V = 3.1 \times 0.01 = 0.03$. By @eq:mwy-modulus-extinction, with $M_V = +0.6$,
$$ 5 \log_{10} \frac{d}{\qty{10}{pc}} = V - M_V - A_V = 15.64 - 0.60 - 0.03 = 15.01 , \qquad d = \qty{10}{pc} \times 10^{15.01/5} = \qty{10.0}{kpc} . $$
M3 is about 10 kpc away, far outside the disk of Kapteyn. The Harris catalogue gives $\qty{10.2}{kpc}$, with $M_V = +0.57$ for this cluster. The dust matters little here, because M3 lies far from the plane.
:::

Shapley had to calibrate the brightness of his variable stars himself, and he had few near ones to do it with. He took the distances of 69 clusters and found the centre of their system in the direction of Sagittarius. His first estimate put it $\qty{13}{kpc}$ from the Sun [@shapley1918]. Soon he gave $\qty{20}{kpc}$, in a galaxy about $\qty{100}{kpc}$ across, six times the size of Kapteyn's [@shapley1918b; @shapley1919]. @fig:mwy-shapley shows the clusters of today's catalogue in the same way, seen from the side, with the Sun off to one side.

::: figure fig:mwy-shapley {fig=a1-10-shapley width=1}
The globular clusters seen from the side, with the Sun at the origin: the height above the plane against the distance toward the centre, from the Harris catalogue [@harris1996]. 128 of the 157 clusters fall inside the frame. They gather around a point far from the Sun. Their median lies $\qty{7.0}{kpc}$ toward the centre, close to the centre itself at $\qty{8.2}{kpc}$.
:::

Shapley was right about the direction and wrong about the size. He did not correct for dust, which made the clusters near the plane seem too far away. And the variable stars that set his scale were fainter than he thought, so he put them too far away. With both fixed, the centre comes in closer. The best value today comes from the orbits of the stars around the black hole at the centre, which @sec:mwy-centre follows. It gives a distance of $\qty{8.18}{kpc}$, known to better than 1 percent [@gravity2019]. We use 8.2 kpc in this chapter.

## The shape of the galaxy

So the Sun lies in the disk, about 8 kpc from the centre, in the outer half. @fig:mwy-structure shows the galaxy as we know it today, from the side and from above, with its parts to scale [@blandhawthorn2016].

::: figure fig:mwy-structure {fig=a1-10-structure width=1}
The parts of the galaxy, to scale [@blandhawthorn2016]. (a) Edge-on: the disk, $\qty{30}{kpc}$ across, with the bulge at its centre and the Sun $\qty{8.2}{kpc}$ out, inside the halo of old stars, which reaches farther than drawn. (b) A slice of the disk $\qty{6}{kpc}$ long around the Sun: the thin disk, of scale height $\qty{0.3}{kpc}$, inside the thick disk, of scale height $\qty{0.9}{kpc}$.
:::

- The **galactic disk** holds most of the stars, and nearly all of the gas and dust. Its stars thin out with the distance from the centre, falling by a factor of $e$ every $\qty{2.6}{kpc}$. Most of them lie within about $\qty{300}{pc}$ of the middle plane. The Sun is in the disk, about $\qty{25}{pc}$ above that plane.
- The bulge at the centre is a swarm of old stars a few kiloparsecs across. Seen from above, it is the thick middle of a bar, about $\qty{10}{kpc}$ long, whose near end points about $\qty{30}{°}$ away from the direction from the Sun to the centre.
- The **galactic halo** is a thin, round cloud of old stars that reaches out to $\qty{100}{kpc}$ and more. The globular clusters belong to it, which is why they form a ball and not a disk.

The stars of all three add up to about $5 \times 10^{10}$ solar masses [@blandhawthorn2016]. The young stars, the gas and the dust of the disk lie in spiral arms. We cannot see the arms from inside, but radio waves map them, as @sec:mwy-rotation shows.

::: check chk:mwy-globular-clusters
1. Why do the globular clusters crowd toward one part of the sky, while open clusters do not?
2. The RR Lyrae stars of a cluster far from the plane have a mean magnitude $V = 16.6$. With $M_V = +0.6$ and no dust, how far away is the cluster?
3. Name two reasons why Shapley put the centre too far away.
4. Name the three parts of the galaxy, and say where the Sun is.
:::
