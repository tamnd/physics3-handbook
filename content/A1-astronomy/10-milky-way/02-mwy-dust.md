---
title: Dust
---

The band of the Milky Way is not smooth. Dark lanes and patches cut through it, and the largest, the Great Rift, splits the band in two from Cygnus down to Sagittarius. From Vietnam in the spring you can also see the Coalsack, a dark patch next to the Southern Cross, low in the south. Edward Emerson Barnard photographed hundreds of such patches in the early twentieth century [@barnard1927]. Are they holes in the layer of stars, where we look out between them? Or are they clouds in front of the stars, which hide what lies behind?

## A dark cloud

@fig:mwy-barnard68 answers the question for one of Barnard's patches, Barnard 68 in Ophiuchus. In visible light it is a black disk with no stars at all. In the infrared the same patch fills with stars. They shine through the cloud, but faint and red. So Barnard 68 is not a hole: it is a cloud of gas and dust in front of the stars. It lies about ⟦125 pc⟧ from us, it is about ⟦12 500 au⟧ across, and it holds about ⟦2⟧ solar masses [@alves2001].

::: figure fig:mwy-barnard68 {fig=a1-10-barnard68 width=1}
B68-CAPTION
:::

The cloud dims the stars behind it, and it dims blue light more than red. A cloud like this is thick enough to stop all visible light. Thinner dust is everywhere between the stars, and it dims the light of every far star a little. How much?

## Trumpler's clusters

Robert Trumpler of the Lick Observatory found out in 1930, with open clusters, groups of a few hundred young stars such as the Pleiades [@trumpler1930]. He had two ways to find the distance of each cluster. The first used the brightness of its stars. He sorted them by spectral type, gave each type its absolute magnitude, and took the distance from the distance modulus of @eq:dst-distance-modulus. The second used the size of the cluster on the sky. Clusters of the same kind should have about the same true diameter $D$. Then a cluster that looks half as wide is twice as far away.

For ⟦100⟧ clusters Trumpler compared the two. He took the distance from the brightness, and with it turned the angular diameter $\theta$ of each cluster into a true diameter $D = \theta d$. If the distances were right, $D$ would not depend on $d$. It did: the farther the cluster, the larger it seemed. The clusters at 3 kpc came out about ⟦twice⟧ as wide as those at 1 kpc. There was no reason for far clusters to be larger. Something else had gone wrong, and Trumpler found it. Light is dimmed on its way to us, so the far clusters look fainter than they should, and the distance modulus puts them too far away. Then $D = \theta d$ comes out too large as well.

@fig:mwy-trumpler replays his test with the clusters of Gaia DR3. On the left the distance comes from the brightness of the stars with no dimming, as Trumpler first took it. The radius grows with the distance. On the right the distance comes from the parallaxes of Gaia, which no dust can change, and the radius no longer grows.

::: figure fig:mwy-trumpler {fig=a1-10-trumpler width=1}
TRUMPLER-CAPTION
:::

## Extinction

The dimming of starlight by dust is called **interstellar extinction**. It is measured in magnitudes. A star whose light is dimmed by $A_V$ magnitudes in the $V$ band looks that much fainter, so the distance modulus gains a term [@carroll2007, Section 12.1]:
$$ m_V - M_V = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V . $$ {#eq:mwy-modulus-extinction}
Near the plane of the galaxy, the dust takes on average about 1 magnitude in $V$ for each kiloparsec of path, as @sec:dst-luminosity noted [@carroll2007, Section 12.1]. Trumpler found ⟦0.7⟧ magnitudes per kiloparsec in the blue light of his plates [@trumpler1930]. Both are averages: along some lines of sight there is far more, and along others less.

::: example ex:mwy-extinction (The error from the dust)
A star lies at $\qty{2}{kpc}$ in the plane, behind 1 magnitude of extinction in each kiloparsec. How far away would it seem if we forgot the dust?

The dust takes $A_V = \qty{1}{mag/kpc} \times \qty{2}{kpc} = 2$ magnitudes. Without the dust term, @eq:mwy-modulus-extinction gives a distance $d'$ with
$$ 5 \log_{10} \frac{d'}{\qty{10}{pc}} = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V , \qquad d' = d \times 10^{A_V/5} = \qty{2}{kpc} \times 2.51 = \qty{5.0}{kpc} . $$
The star seems two and a half times as far as it is. Two magnitudes is a factor of 6.3 in flux, and the inverse square turns that into a factor of $\sqrt{6.3} = 2.5$ in distance.
:::

## Reddening

The dust grains are smaller than a micrometre, about the size of the wavelength of light. Grains of that size scatter and absorb blue light more than red. @fig:mwy-extinction shows the extinction against the wavelength. Through the visible it grows with $1/\lambda$, so blue light is dimmed about ⟦1.3⟧ times as much as yellow, and the infrared at $\qty{2.2}{\micro m}$ only about ⟦a tenth⟧ as much [@cardelli1989]. A star seen through dust therefore looks redder than it is. This **interstellar reddening** is the reddening of the setting Sun on a larger scale, although the grains that cause it are much larger than the molecules of the air.

::: figure fig:mwy-extinction {fig=a1-10-extinction width=1}
EXTINCTION-CAPTION
:::

The reddening also measures the dust. The spectrum of a star gives its type, and the type gives the colour index that the star would have without dust. The difference between the colour we see and that colour is the **colour excess**,
$$ E(B-V) = (B-V) - (B-V)_0 = A_B - A_V . $$ {#eq:mwy-colour-excess}
For the dust of the Milky Way the extinction in $V$ is about ⟦3.1⟧ times the colour excess [@cardelli1989]:
$$ A_V = R_V\, E(B-V) , \qquad R_V \approx 3.1 . $$ {#eq:mwy-rv}
So a star whose colour is redder by $0.5$ magnitude is dimmed by about $1.6$ magnitudes in $V$. With @eq:mwy-modulus-extinction the distance follows.

## Through the dust

The dust hides most of the disk. @fig:mwy-disk puts an observer inside a model disk of stars and counts the stars in each direction, as Herschel did. Without dust, the counts are largest toward the centre of the disk, and the observer can tell where it is. With dust, the counts are nearly the same all along the plane, because in every direction the light runs out after a few kiloparsecs. The observer seems to sit at the centre of a disk of stars, wherever it really is. That is the error of Herschel and Kapteyn.

::: figure fig:mwy-disk {fig=a1-10-disk width=1 interactive=mwy-disk}
DISK-CAPTION
:::

Light of longer wavelength gets through. Toward the centre of the galaxy the dust takes about ⟦30⟧ magnitudes in $V$, so only one photon in $10^{12}$ reaches us. In the $K$ band at $\qty{2.2}{\micro m}$ it takes only about ⟦3⟧ magnitudes, a factor of 16 [@fritz2011]. So the infrared map of @fig:mwy-sky shows the bulge of stars around the centre, which visible light hides. Radio waves get through all the dust, and @sec:mwy-rotation uses them to map the whole disk.

::: check chk:mwy-dust
1. In visible light Barnard 68 shows no stars, and in the infrared it shows faint red ones. What does this tell you about the patch?
2. Why did Trumpler's far clusters come out larger than his near ones?
3. A star at $\qty{1.5}{kpc}$ lies behind $A_V = 1.2$ magnitudes of dust. How far away does it seem, if we leave out the dust?
4. A B star should have $(B-V)_0 = -0.20$, and we see $B-V = +0.30$. Find $E(B-V)$ and $A_V$.
:::
