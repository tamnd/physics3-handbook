---
title: The parsec
---

Bessel put 61 Cygni at 657 700 au. A number that large in astronomical units says that the unit is too small for the stars. Astronomers use a unit made from the parallax itself, the parsec. This section defines it, relates it to the metre and the light-year, and uses it to measure the nearest star and the space around the Sun.

## A unit from an angle

The distance at which the baseline of $\qty{1}{au}$, square to the line of sight, covers an angle of $\qty{1}{″}$ is one **parsec**, written pc. The name joins the first syllables of "parallax" and "second". A star at one parsec has the parallax $\qty{1}{″}$, @fig:dst-parsec. An arcsecond is $\pi/648000$ of a radian, so @eq:dst-au gives
$$ \qty{1}{pc} = \frac{648000}{\pi} \unit{au} = \qty{206264.8}{au} . $$ {#eq:dst-parsec}
The International Astronomical Union fixed this as the definition in 2015 [@mamajek2015]. The parsec is now exact in astronomical units, and so in metres too, since the astronomical unit is exact.

::: figure fig:dst-parsec {fig=a1-06-parsec-triangle width=0.8}
The parsec. In the right triangle of the Sun, the Earth and a star, the side from the Sun to the Earth is $\qty{1}{au}$, and the angle at the star is $\qty{1}{″}$. The side from the Sun to the star is then one parsec, $\qty{206265}{au}$. Not to scale: drawn to scale with $\qty{1}{au}$ as $\qty{1}{mm}$, the star would be $\qty{206}{m}$ away.
:::

A star at 2 pc has half the parallax, $\qty{0.5}{″}$, and a star at 10 pc has $\qty{0.1}{″}$. The parallax and the distance are inverse, so with the distance in parsecs and the parallax in arcseconds
<!-- phb:allow U003 the distance is in parsecs and the parallax in arcseconds -->
$$ d = \frac{1}{\varpi} . $$ {#eq:dst-parallax}
This rule holds for the small angles of @eq:dst-au, which every star meets: the error is $\varpi^2/3$, less than $10^{-11}$ for every star. The limit of @eq:dst-parallax lies elsewhere, in the uncertainty of the measured parallax (@sec:dst-gaia).

Gaia measures parallaxes in thousandths of an arcsecond, milliarcseconds, written mas. A parallax of 1 mas is a distance of 1000 pc, a kiloparsec. With the parallax in mas, the distance in parsecs is 1000 divided by the parallax.

## Parsecs, metres and light-years

The astronomical unit is $\const[full]{au}$, so
$$ \qty{1}{pc} = \qty{206264.8}{au} \times \const[full]{au} = \qty{3.0857e16}{m} . $$
Books for the public give the distances of the stars in light-years. The distance that light travels in a vacuum in one Julian year of 365.25 days is one **light-year**, written ly. The Julian year has $365.25 \times \qty{86400}{s} = \qty{3.15576e7}{s}$, so
$$ \qty{1}{ly} = \const[full]{c} \times \qty{3.15576e7}{s} = \qty{9.4607e15}{m} . $$
The ratio of the two gives $\qty{1}{pc} = \qty{3.2616}{ly}$, and $\qty{1}{ly} = \qty{63241}{au} = \qty{0.3066}{pc}$. Astronomers prefer the parsec because it comes straight from the parallax. The light-year tells how old the light is: we see a star at 10 ly as it was 10 years ago.

## Proxima Centauri

The star with the largest parallax is Proxima Centauri, a red star in the southern sky. Its magnitude in the band $G$ of Gaia is 8.98 [@vallenari2023], too faint for the eye (@sec:tel-light-gathering). Gaia DR3 gives its parallax as 768.07 mas, with the standard uncertainty 0.05 mas [@vallenari2023].

::: example ex:dst-proxima (How far is Proxima Centauri?)
Find the distance of Proxima Centauri from its parallax in Gaia DR3, $\varpi = \qty{0.76807}{″}$, in parsecs, light-years and astronomical units. How long does its light take to reach us?

By @eq:dst-parallax,
$$ d = \frac{1}{0.76807} \unit{pc} = \qty{1.3020}{pc} . $$
In light-years, $d = 1.3020 \times \qty{3.2616}{ly} = \qty{4.247}{ly}$, and in astronomical units, $d = 1.3020 \times \qty{206264.8}{au} = \qty{2.686e5}{au}$. Light takes 4.25 years to cover the distance: we see Proxima as it was 4.25 years ago.

The relative uncertainty of the parallax is $0.05/768.07 = 6.5 \times 10^{-5}$. For a small relative uncertainty the distance has the same relative uncertainty, so $d = \qty{1.3020}{pc}$ to better than a part in ten thousand.
:::

A scale model shows how empty the space between the stars is. Shrink $\qty{1}{au}$ to $\qty{1}{m}$. The Sun becomes a bead $\qty{9.3}{mm}$ across, and the Earth goes around it at a distance of $\qty{1}{m}$. Proxima Centauri, the nearest star, is then $\qty{269}{km}$ away.

## The size of the neighbourhood

How many stars lie near the Sun? Reylé and her co-workers listed every known object within 10 pc in 2021 [@reyle2021]. They found 540 objects in 339 systems. In their count 375 are stars, 20 of them white dwarfs, 85 are brown dwarfs, which are too small to burn hydrogen, and 77 are planets. @fig:dst-census sorts the objects by their spectral type. About 61 percent of the stars and brown dwarfs are red dwarfs, small, cool and faint like Proxima [@reyle2021].

::: figure fig:dst-census {fig=a1-06-census width=1}
The objects within 10 pc of the Sun, from the census of Reylé and co-workers [@reyle2021]. (a) The 540 objects by spectral type. There are 68 of the types A to K, 249 of type M, 85 of the cool types L, T and Y, 20 white dwarfs, 41 with no type and 77 planets. (b) The 339 systems by the number of their stars and brown dwarfs: 246 single, 69 double, 19 triple, 3 quadruple and 2 quintuple.
:::

The sphere of 10 pc has the volume $\frac{4}{3}\pi \times (\qty{10}{pc})^3 = \qty{4189}{pc^3}$. With 375 stars in it, each star has about $\qty{11}{pc^3}$ to itself, a cube $\qty{2.2}{pc}$ on a side. So the stars near the Sun are about 2 pc apart, and the Sun with its nearest neighbour at 1.30 pc is a typical case (@exr:dst-neighbourhood). Many stars near the Sun have companions. Of the 339 systems, 93 hold two or more stars or brown dwarfs, and 217 of the 463 objects that are not planets live in them.

The census reaches only 10 pc, a distance that light covers in 33 years. Gaia goes much farther. @sec:dst-gaia shows how it measured the parallaxes of more than a billion stars, and how the uncertainty grows with the distance.

::: check chk:dst-parsec
1. A star has the parallax $\qty{0.050}{″}$. Find its distance in parsecs and in light-years.
2. Gaia gives a star the parallax 2.5 mas. How far is it, in parsecs?
3. Why is the parsec exactly $648000/\pi$ astronomical units, and not exactly 206 265?
4. A star is $\qty{2.64}{pc}$ away. How long does its light take to reach us?
:::
