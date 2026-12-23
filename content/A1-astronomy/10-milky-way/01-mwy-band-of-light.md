---
title: The band of light
---

Point a pair of binoculars at the Milky Way, and the pale glow breaks up into stars. Galileo saw the same thing with his first telescope in 1610. He wrote that the Galaxy "is nothing else but a mass of innumerable stars planted together in clusters" [@galilei1880]. So the band is made of stars. But why do they lie in a band, and not all over the sky?

## A layer of stars

In 1750 Thomas Wright of Durham proposed that the stars fill a flat layer, and that the Sun sits inside it [@wright1750]. Five years later Immanuel Kant, who had read of Wright's idea, made the stars of the Milky Way a flat disk [@kant1900]. Look along the layer and the line of sight crosses many stars, so they crowd into a band. Look out of the layer and you soon leave it, so few stars lie in that direction. The band of the Milky Way then marks the plane of the disk all around us.

The band is not the same all along. It is brightest and widest in Sagittarius and Scorpius, and faintest on the opposite side of the sky, in Auriga. @fig:mwy-sky shows the whole sky with the band across the middle, in visible light and in the infrared. The map of Gaia in @fig:dst-opening puts numbers on it. A cell in the plane holds more than 400 times as many stars as a cell near the pole of the galaxy.

::: figure fig:mwy-sky {fig=a1-10-sky width=1}
The whole sky in galactic coordinates, with the centre of the galaxy in the middle and the longitude growing to the left. Both maps are negatives: the brighter the sky, the darker the grey. (a) Visible light, from photographs of the whole sky [@eso2009panorama]. The band is widest toward Sagittarius and Scorpius, and dark clouds split it. (b) The infrared at $\qty{2.2}{\micro m}$, from the DIRBE instrument of the COBE satellite [@cobe1997dirbe]. The dust hides less of it, and the bulge of stars around the centre shows.
:::

## Herschel counts the stars

A flat layer explains the band, but how big is the layer, and where in it is the Sun? William Herschel set out to measure its shape in the 1780s. With his reflector of 20 feet, whose field of view was 15 arcminutes across, he counted the stars in one field after another. He called each count a gauge. His richest field held 588 stars [@herschel1785].

To turn counts into a shape, Herschel made two assumptions. The stars are spread evenly through the layer, and his telescope sees all the way to its edge. Then the number of stars in a field tells how far the layer reaches in that direction. A field of solid angle $\Omega$ looks into a cone. If the layer ends at the distance $r$, the cone holds the volume $\Omega r^3/3$. With $n$ stars in each unit of volume, the gauge counts
$$ N = \frac{n\,\Omega\,r^3}{3} , \qquad r = \left( \frac{3N}{n\,\Omega} \right)^{1/3} . $$ {#eq:mwy-star-count}
The distance to the edge grows only as the cube root of the count. A field with eight times as many stars reaches twice as far.

::: example ex:mwy-gauge (From counts to depths)
In Gaia, a cell in the plane of the Milky Way holds about 400 times as many stars as a cell near the pole of the galaxy (@fig:dst-opening). If Herschel's two assumptions held, how many times farther would the layer reach in the plane?

By @eq:mwy-star-count, with the same $n$ and $\Omega$ for both cells, $r$ goes as $N^{1/3}$. So the depth in the plane is
$$ 400^{1/3} = 7.4 $$
times the depth toward the pole. The layer would be about 7 times longer than it is thick. Herschel's own gauges gave a ratio of more than 3, as the next paragraph shows.
:::

@fig:mwy-herschel shows the cross-section that Herschel drew from his gauges. The layer is long and ragged. Along the plane his deepest gauge reached 497 times the distance of Sirius. Toward the poles the layer ends before 160 times that distance [@herschel1785]. The Sun sits near the middle. The split on one side is the dark rift that runs through the band from Cygnus to Sagittarius.

::: figure fig:mwy-herschel {fig=a1-10-herschel width=0.8}
Herschel's cross-section of the Milky Way, traced from the plate of his paper of 1785 [@herschel1785]. It is a slice through the Sun at right angles to the band. The long axis lies along the plane, and the short one points to the poles of the galaxy. The Sun is the star a little right of the middle. On the left the layer splits in two.
:::

## Kapteyn's universe

Herschel did not know how far away any star was. By the start of the twentieth century parallaxes gave the distances of a few hundred near stars, and photographs counted stars to faint magnitudes. Jacobus Kapteyn of Groningen joined the two. He took the counts of stars of each magnitude in many fields, with their proper motions and the few parallaxes. From them he found how the density of stars falls with the distance from the Sun. His model of 1922 holds 47 billion stars in a flattened disk. Its density falls to a hundredth of the density near the Sun at $\qty{8.5}{kpc}$ from the centre in the plane, and at $\qty{1.7}{kpc}$ toward the poles. So the disk is about $\qty{17}{kpc}$ across and $\qty{3.3}{kpc}$ thick. The Sun lies only about $\qty{650}{pc}$ from its centre [@kapteyn1922].

@fig:mwy-kapteyn compares Kapteyn's model with the galaxy as we know it today, on the same scale. His disk is a picture of the part that we see around us in visible light. The real disk is far larger, and its centre is about 8 kiloparsecs away, in Sagittarius.

::: figure fig:mwy-kapteyn {fig=a1-10-kapteyn width=1}
Kapteyn's universe and the galaxy of today, seen edge-on on one scale, with the Sun on one vertical line through both. (a) Three of Kapteyn's surfaces of equal star density, where it falls to 0.63, 0.1 and 0.01 of the density near the Sun; his centre lies $\qty{0.65}{kpc}$ from the Sun [@kapteyn1922]. (b) The thin and thick disks and the bulge of today, with the centre $\qty{8.2}{kpc}$ from the Sun [@blandhawthorn2016].
:::

Both Herschel and Kapteyn found the Sun near the centre, for the same reason. In every direction along the plane, the stars seem to end at about the same distance. Herschel's second assumption fails: his telescope did not see to the edge. Kapteyn knew of the danger. His results rest, he wrote, "on the supposition, not yet fully demonstrated" that space does not dim the light of the stars [@kapteyn1922, p. 310]. In fact dust between the stars dims their light, more and more with distance, until we see none of the far stars at all. Then the edge we seem to see is the same in every direction, and it lies around us. @sec:mwy-dust follows that dust.

::: check chk:mwy-band
1. Why do the stars of the Milky Way lie in a band across the sky, and not spread over the whole sky?
2. A field of a star gauge counts 27 times as many stars as another of the same size. By @eq:mwy-star-count, how much farther does the layer reach in that direction, if Herschel's assumptions hold?
3. Name Herschel's two assumptions. Which one failed, and why does that put the Sun near the centre?
:::

## Count the stars yourself

::: lab lab:mwy-band-count (Star counts along and across the band) {kind=home kit=phone}
*What you need.* A clear night without the Moon and a place far from town lights. A tube of card about $\qty{10}{cm}$ long and $\qty{4}{cm}$ across (the core of a toilet roll works). A sky map on paper or in a phone app, a pencil and paper. A phone on a small tripod, if you have one.

*What to do.* Give your eyes 20 minutes to adapt, and read the map only by a dim red light. Look through the tube with one eye and count the stars that you see inside its circle. Count in five places along the band, from Sagittarius to Cygnus. Then count in five places more than $\qty{40}{°}$ from it, for example around Arcturus, or in Pisces south of the Square of Pegasus. Write down each count.

*What to compute.* Find the mean count along the band and the mean count away from it, and their ratio. By @eq:mwy-star-count, the cube root of the ratio is the ratio of the depths, if Herschel's assumptions held. Compare your ratio with the ratio of about 400 for the faint stars of Gaia. Your eye sees only stars brighter than about magnitude 5 or 6, and most of those are near. Why is your ratio much smaller?

*With a phone.* Set the phone on its tripod and choose the night mode. Or choose a manual mode, with exposures of 10 to 16 seconds and the focus at infinity [@google2019night]. Point it along the band, and then away from it. Count the stars on the two pictures in squares of the same size.

::: safety
Go out with another person, to a safe open place that you know in daylight. A dark place is often far from town: travel there with others, and tell someone where you are going and when you will be back. Do not climb onto a roof, a wall or a water tank. Keep away from roads and from the edge of water in the dark. Observe only on land where you may be. Use a red torch and watch your step. Do not leave the tripod where people may trip over it.
:::
:::
