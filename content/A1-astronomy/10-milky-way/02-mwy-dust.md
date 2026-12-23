---
title: Dust
---

The band of the Milky Way is not smooth. Dark lanes and patches cut through it, and the largest, the Great Rift, splits the band in two from Cygnus down to Sagittarius. From the south of Vietnam you can also see the Coalsack, on April and May evenings. It is a dark patch next to the Southern Cross, low in the south. Edward Emerson Barnard photographed hundreds of such patches in the early twentieth century [@barnard1927]. Are they holes in the layer of stars, where we look out between them? Or are they clouds in front of the stars, which hide what lies behind?

## A dark cloud

@fig:mwy-barnard68 answers the question for one of Barnard's patches, Barnard 68 in Ophiuchus. In visible light it is a black disk with no stars at all. In the infrared the same patch fills with stars. They shine through the cloud, but faint and red. So Barnard 68 is not a hole: it is a cloud of gas and dust in front of the stars. It lies about $\qty{125}{pc}$ from us and has a radius of about $\qty{12500}{au}$. It holds about 2 solar masses at a temperature of $\qty{16}{K}$ [@eso2001b68].

::: figure fig:mwy-barnard68 {fig=a1-10-barnard68 width=1}
The dark cloud Barnard 68 in Ophiuchus, the same field of 4.9 arcminutes in two kinds of light, with north up. Both are negatives, so the stars are dark dots. (a) Visible light, from the VLT [@eso2001b68]. No star shows through the middle of the cloud. (b) The near infrared, from the NTT [@eso1999b68]. Faint stars behind the cloud shine through it, fewer at its centre, where the dust is thickest.
:::

The cloud dims the stars behind it, and it dims blue light more than red. A cloud like this is thick enough to stop all visible light. Thinner dust is everywhere between the stars, and it dims the light of every far star a little. How much?

## Trumpler's clusters

Robert Trumpler of the Lick Observatory found out in 1930, with **open clusters**, groups of a few hundred young stars such as the Pleiades [@trumpler1930]. He had two ways to find the distance of each cluster. The first used the brightness of its stars. He sorted them by spectral type, gave each type its absolute magnitude, and took the distance from the distance modulus of @eq:dst-distance-modulus. The second used the size of the cluster on the sky. Clusters of the same kind should have about the same true diameter $D$. Then a cluster that looks half as wide is twice as far away.

For 100 clusters Trumpler compared the two. He took the distance from the brightness, and with it turned the angular diameter $\theta$ of each cluster into a true diameter $D = \theta d$. If the distances were right, $D$ would not depend on $d$. It did: the farther the cluster, the larger it seemed. There was no reason for far clusters to be larger. Something else had gone wrong, and Trumpler found it. Light is dimmed on its way to us. So the far clusters look fainter than they should, and the distance modulus puts them too far away. Then $D = \theta d$ comes out too large as well.

@fig:mwy-trumpler repeats the lesson with the open clusters of Gaia [@cantatgaudin2020]. Their distances come from parallaxes, which no dust can change. On the left, the dimming of each cluster grows with its distance. On the right, the distance from the brightness of its stars with no dimming, as Trumpler first took it. It is too large, and more so for the far clusters.

::: figure fig:mwy-trumpler {fig=a1-10-trumpler width=1}
Trumpler's lesson, with the open clusters of Gaia: 990 clusters within $\qty{3}{kpc}$ of the Sun and $\qty{5}{°}$ of the plane, with distances from their parallaxes [@cantatgaudin2020]. (a) The extinction $A_V$ of each cluster grows with its distance; the line is the median rate, $0.68\ \mathrm{mag/kpc}$. (b) The distance from the distance modulus with the dust left out. On the dashed line it would equal the true distance. Within $\qty{1}{kpc}$ the clusters seem about 27 percent too far, and at 2 to $\qty{3}{kpc}$ about twice as far as they are.
:::

## Extinction

The dimming of starlight by dust is called **interstellar extinction**. It is measured in magnitudes. A star whose light is dimmed by $A_V$ magnitudes in the $V$ band looks that much fainter, so the distance modulus gains a term [@carroll2007, Section 12.1]:
$$ m_V - M_V = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V . $$ {#eq:mwy-modulus-extinction}
Near the plane of the galaxy, the dust takes on average about 1 magnitude in $V$ for each kiloparsec of path, as @sec:dst-luminosity noted [@carroll2007, Section 12.1]. Trumpler found 0.67 magnitudes per kiloparsec in the blue light of his plates [@trumpler1930]. The clusters of Gaia in @fig:mwy-trumpler give a median of 0.68 magnitudes per kiloparsec in $V$. Measures of the gas between the stars give nearer 2 [@bohlin1978]. All of these are averages: along some lines of sight there is far more, and along others less.

::: example ex:mwy-extinction (The error from the dust)
A star lies at $\qty{2}{kpc}$ in the plane, behind 1 magnitude of extinction in each kiloparsec. How far away would it seem if we forgot the dust?

The dust takes $A_V = 1\ \mathrm{mag/kpc} \times \qty{2}{kpc} = 2$ magnitudes. Without the dust term, @eq:mwy-modulus-extinction gives a distance $d'$ with
$$ 5 \log_{10} \frac{d'}{\qty{10}{pc}} = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V , \qquad d' = d \times 10^{A_V/5} = \qty{2}{kpc} \times 2.51 = \qty{5.0}{kpc} . $$
The star seems two and a half times as far as it is. Two magnitudes is a factor of 6.3 in flux, and the inverse square turns that into a factor of $\sqrt{6.3} = 2.5$ in distance.
:::

## Reddening

The dust grains are smaller than a micrometre, about the size of the wavelength of light. Grains of that size scatter and absorb blue light more than red. @fig:mwy-extinction shows the extinction against the wavelength. Through the visible it grows with $1/\lambda$, so blue light is dimmed about 1.3 times as much as yellow. The infrared at $\qty{2.2}{\micro m}$ is dimmed only about a ninth as much [@cardelli1989]. A star seen through dust therefore looks redder than it is. This **interstellar reddening** is the reddening of the setting Sun on a larger scale. The grains that cause it, though, are much larger than the molecules of the air.

::: figure fig:mwy-extinction {fig=a1-10-extinction width=1}
(a) The extinction by the dust of the Milky Way at each wavelength, in units of the extinction in $V$, for $R_V = 3.1$ [@cardelli1989], with the photometric bands from $U$ to $K$. (b) The light of a star like the Sun, without dust and through $A_V = 2$ magnitudes of dust, each curve scaled to its own peak. The dust takes more blue light than red, so the star looks redder.
:::

The reddening also measures the dust. The spectrum of a star gives its type, and the type gives the colour index that the star would have without dust. The difference between the colour we see and that colour is the colour excess,
$$ E(B-V) = (B-V) - (B-V)_0 = A_B - A_V . $$ {#eq:mwy-colour-excess}
For the dust of the Milky Way the extinction in $V$ is about 3.1 times the colour excess [@cardelli1989]:
$$ A_V = R_V\, E(B-V) , \qquad R_V \approx 3.1 . $$ {#eq:mwy-rv}
So a star whose colour is redder by $0.5$ magnitude is dimmed by about $1.6$ magnitudes in $V$. With @eq:mwy-modulus-extinction the distance follows.

## Through the dust

The dust hides most of the disk. @fig:mwy-disk puts an observer inside a model disk of stars and counts the stars in each direction, as Herschel did. Without dust, the counts are largest toward the centre of the disk, and the observer can tell where it is. With dust, the counts change far less along the plane, because in every direction the light runs out after a few kiloparsecs. The observer seems to sit near the centre of a disk of stars, wherever it is in truth. That is the error of Herschel and Kapteyn.

::: figure fig:mwy-disk {fig=a1-10-disk width=1 interactive=mwy-disk}
Star counts inside a model disk, whose stars thin out by a factor of $e$ every $\qty{2.6}{kpc}$ from the centre and end at $\qty{15}{kpc}$. Each star has $M_V = 0$, and the counts go down to $V = 15$. (a) The disk from above, with the Sun $\qty{8.2}{kpc}$ from the centre. Without dust the counts reach $\qty{10}{kpc}$, past the centre. Through $1\ \mathrm{mag/kpc}$ of dust they reach only $\qty{2.8}{kpc}$. (b) The counts toward each galactic longitude. Without dust they are 125 times higher toward the centre than away from it; with dust, only 4 times. In the moving version you set the dust and the place of the observer.
:::

Light of longer wavelength gets through. Toward the centre of the galaxy the dust takes more than 30 magnitudes in $V$, so fewer than one photon in $10^{12}$ reaches us. In the $K$ band at $\qty{2.2}{\micro m}$ it takes only about 2.4 magnitudes, a factor of 9 [@fritz2011]. So the infrared map of @fig:mwy-sky shows the bulge of stars around the centre, which visible light hides. Radio waves get through all the dust, and @sec:mwy-rotation uses them to map the whole disk.

::: check chk:mwy-dust
1. In visible light Barnard 68 shows no stars, and in the infrared it shows faint red ones. What does this tell you about the patch?
2. Why did Trumpler's far clusters come out larger than his near ones?
3. A star at $\qty{1.5}{kpc}$ lies behind $A_V = 1.2$ magnitudes of dust. How far away does it seem, if we leave out the dust?
4. A B star should have $(B-V)_0 = -0.20$, and we see $B-V = +0.30$. Find $E(B-V)$ and $A_V$.
:::
