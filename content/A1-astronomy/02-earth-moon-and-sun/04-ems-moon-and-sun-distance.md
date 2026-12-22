---
title: How far are the Moon and the Sun?
---

With the size of the Earth known, the Greeks asked how far away the Moon and the Sun are. Aristarchus of Samos, about 280 BCE, used the half Moon and the shadow of the Earth. Hipparchus, about 130 BCE, used eclipses. Their distances to the Moon were close, but their distances to the Sun were far too small. We follow both arguments and find where each one fails. The section ends with the parallax and the laser.

## Small angles

All the angles of this section are small, and small angles obey a simple rule. For an angle $\theta$ in radians, the arc of a circle of radius $d$ is $d\theta$. For a small angle the straight chord and the arc are nearly the same. So a body of diameter $D$ at the distance $d$ covers the angle
$$ \theta = \frac{D}{d} , $$ {#eq:ems-small-angle}
in radians, @fig:ems-small-angle. The exact angle is $2\arctan(D/2d)$, and @eq:ems-small-angle overestimates it by the fraction $\theta^2/12$. For the Sun or the Moon, $\theta = \qty{0.009}{rad}$, the error is 7 parts in a million. For an angle of $\qty{10}{°}$ it is still under 1 percent.

::: figure fig:ems-small-angle {fig=a1-02-small-angle width=0.8}
The small-angle rule. A body of diameter $D$ at the distance $d$ covers the angle $\theta$. For a small angle the chord $D$ and the arc $d\theta$ of the circle of radius $d$ are nearly equal, so $\theta = D/d$ in radians. Not to scale.
:::

The Moon and the Sun both cover about half a degree, $\qty{0.0093}{rad}$. So the diameter of each is about $1/107$ of its distance. The pinhole lab of @sec:ems-shadow-lab measures this ratio for the Sun. But this gives only the ratio, not the distance. To find the size of the Sun we need its distance from some other argument.

## Aristarchus and the half Moon

Aristarchus found a right angle in the half Moon. At the moment of half Moon the terminator is a straight line. Then the line from the Moon to the Sun is at right angles to the line from the Moon to the Earth, @fig:ems-aristarchus. So the Earth, the Moon and the Sun make a right triangle with the right angle at the Moon. If you measure the elongation $E$ between the Sun and the half Moon, then
$$ \frac{d_M}{d_\odot} = \cos E , $$ {#eq:ems-aristarchus}
where $d_M$ and $d_\odot$ are the distances from the Earth to the Moon and to the Sun. Aristarchus wrote the argument down in *On the Sizes and Distances of the Sun and the Moon*. He took the angle at the half Moon as a quarter of a circle less one thirtieth of a quarter, $E = \qty{87}{°}$ [@heath1913]. Then $1/\cos\qty{87}{°} = 19.1$, and he concluded that the Sun is between 18 and 20 times as far as the Moon. The Sun and the Moon look the same size in the sky. So the Sun is also between 18 and 20 times as large as the Moon.

::: figure fig:ems-aristarchus {fig=a1-02-aristarchus width=1}
The argument of Aristarchus. At half Moon the angle at the Moon between the Earth and the Sun is a right angle, so the elongation $E$ at the Earth fixes the ratio $d_M/d_\odot = \cos E$. (a) With $E = \qty{87}{°}$, the value of Aristarchus, the Sun is 19 times as far as the Moon. (b) The true angle is $\qty{89.853}{°}$, and the Sun is about 390 times as far. Not to scale.
:::

The method is correct, but the measurement is impossible. The true elongation at half Moon is $\qty{89.853}{°}$, and $1/\cos\qty{89.853}{°}$ is about 390. @fig:ems-aristarchus-ratio shows how fast the ratio grows as $E$ nears $\qty{90}{°}$: 19 at $\qty{87}{°}$, 29 at $\qty{88}{°}$, 57 at $\qty{89}{°}$. The difference between $\qty{87}{°}$ and $\qty{89.853}{°}$ is 5.6 hours of the motion of the Moon against the Sun. So Aristarchus needed the moment of exact half Moon to within minutes. Nobody can see that by eye, because the terminator looks straight for many hours. He also needed the direction of the Sun, which is below the horizon or in a bright sky when the half Moon is visible.

::: figure fig:ems-aristarchus-ratio {fig=a1-02-aristarchus-ratio width=0.9 interactive=ems-aristarchus}
The ratio $d_\odot/d_M = 1/\cos E$ against the elongation at half Moon, from $\qty{80}{°}$ to $\qty{89.9}{°}$, on a log scale. The value of Aristarchus, $\qty{87}{°}$, gives 19.1; the true value, $\qty{89.853}{°}$, gives 390. The top scale gives the time of the motion of the Moon against the Sun from the true half Moon, at $\qty{12.19}{°}$ a day.
:::

There is a subtle test that the half Moon is not at $E = \qty{90}{°}$. If it were, the Moon would take the same time from first quarter to last quarter as from last quarter to first. With the true $\qty{89.853}{°}$, the half of the month through full Moon is longer by $4 \times \qty{0.147}{°}$ of motion, about 70 minutes. But the speed of the Moon changes by about 10 percent along its ellipse, and that changes the two halves by many hours. So the 70 minutes are lost in the scatter.

## Hipparchus and the shadow of the Earth

The second method uses the eclipse of the Moon. The width of the shadow of the Earth at the Moon depends on the distance of the Moon. @fig:ems-hipparchus draws the Sun, the Earth and the umbra at the distance of the Moon. Aristarchus had already used this diagram, but Hipparchus made it work with measured angles. It links four angles seen from the centre of the Earth.

::: figure fig:ems-hipparchus {fig=a1-02-hipparchus width=1}
The eclipse diagram of Hipparchus. The line that touches the Sun and the Earth on the same side bounds the umbra. Seen from the centre of the Earth, $s_\odot$ is the angular radius of the Sun and $s_u$ the angular radius of the umbra at the distance of the Moon. $\pi_M$ is the angle that the radius of the Earth covers seen from the Moon (the parallax of the Moon), and $\pi_\odot$ the same seen from the Sun. The sum $\pi_M + \pi_\odot$ equals $s_\odot + s_u$. Not to scale.
:::

::: derivation der:ems-hipparchus (The eclipse relation of Hipparchus)
Take the line that touches the top of the Sun and the top of the Earth. It meets the plane of the Moon at the top of the umbra, at the height $r_u$ above the axis. It meets the disc of the Sun at the height $R_\odot$. Let it make the small angle $\alpha$ with the axis, so that it drops by $\alpha$ times the distance as it goes. From the Earth, at the height $R_E$, to the Moon, it drops to $r_u = R_E - \alpha d_M$. From the Sun to the Earth it drops from $R_\odot$ to $R_E$, so $R_\odot - R_E = \alpha d_\odot$. Remove $\alpha$:
$$ \frac{R_E - r_u}{d_M} = \frac{R_\odot - R_E}{d_\odot} , \qquad \frac{R_E}{d_M} + \frac{R_E}{d_\odot} = \frac{R_\odot}{d_\odot} + \frac{r_u}{d_M} . $$
By @eq:ems-small-angle each term is an angle seen from the centre of the Earth or of another body:
$$ \pi_M + \pi_\odot = s_\odot + s_u . $$ {#eq:ems-hipparchus}
Here $\pi_M = R_E/d_M$ and $\pi_\odot = R_E/d_\odot$ are the parallaxes. Seen from the Earth, $s_\odot = R_\odot/d_\odot$ is the angular radius of the Sun, and $s_u = r_u/d_M$ that of the umbra.
:::

What can we measure here? The angular radius of the Sun can be measured directly, and that of the umbra from the durations of eclipses of the Moon. The parallax of the Sun is tiny. So @eq:ems-hipparchus gives the parallax of the Moon, and with it the distance $d_M = R_E/\pi_M$. For the eclipse of 7 September 2025, Horizons gives $s_\odot = \qty{0.2645}{°}$ and $\pi_\odot = \qty{0.0024}{°}$, and the geometric umbra of @eq:ems-shadow-radii has $s_u = \qty{0.7266}{°}$. Then $\pi_M = \qty{0.7266}{°} + \qty{0.2645}{°} - \qty{0.0024}{°} = \qty{0.9887}{°}$, and $d_M = R_E/\sin\pi_M = 58.0\, R_E = \qty{369600}{km}$, against $\qty{369664}{km}$ in Horizons. This is a check of the geometry, not a measurement: the umbra comes from the distances in Horizons, and $R_E$ here is the equatorial radius.

Hipparchus did not know the parallax of the Sun, and could not see that it was small. His book on the distances is lost, but the astronomers Ptolemy and Pappus reported its results, which G. J. Toomer has reconstructed [@toomer1974]. In the first book, Hipparchus took the Sun as infinitely far. He used an eclipse of the Sun seen total near the Hellespont and partial at Alexandria. He found the Moon at least 71 and at most 83 radii of the Earth away. In the second book he used the eclipse diagram. He put the Sun at 490 radii of the Earth, the nearest he thought it could be. Then the Moon came out at least 62, and on average $67\tfrac{1}{3}$, radii of the Earth away. Ptolemy, about 150 CE, put the Moon at 59 radii and the Sun at 1210 [@ptolemy1998]. @fig:ems-moon-distances compares these with the modern mean, 60.27 radii.

::: figure fig:ems-moon-distances {fig=a1-02-moon-distances width=0.9}
The distance of the Moon in radii of the Earth. The bars are the ranges of Hipparchus in his first book (71 to 83) and in his second book (62 to $72\tfrac{2}{3}$, with the mean $67\tfrac{1}{3}$), as reconstructed by Toomer. The dot is Ptolemy (59). The band is the range of the true distance over 2026 and 2027 from Horizons, 55.9 to 63.8 radii, with the mean 60.27 (dashed).
:::

The Sun was the hard part. From Ptolemy to Copernicus and Tycho, astronomers put the Sun at about 1100 to 1200 radii of the Earth [@vanhelden1985]. The true value is about 23 500 radii, 19 times larger. Why so far off? The parallax of the Sun, $\qty{9}{″}$, was far below what the eye can measure. The first good values came in the seventeenth and eighteenth centuries, from the parallax of Mars and the transits of Venus. Chapter 3 takes up that story.

::: example ex:ems-moon-size (The size of the Moon from an eclipse)
The eclipse of the Moon of 27 July 2018 was nearly central: the Moon passed close to the middle of the umbra. NASA gives the partial phase as 3 h 55 min and the total phase as 1 h 43 min [@espenak2026]. Find the diameter of the Moon, using $D_E = \qty{12742}{km}$ for the diameter of the Earth.

For a central eclipse, the centre of the Moon moves from the first to the last contact with the umbra over the distance $2(r + R_M)$. While it is fully inside, it moves over $2(r - R_M)$. Here $r$ is the radius of the umbra at the Moon and $R_M$ that of the Moon. At a steady speed the ratio of the times is the ratio of the distances, so
$$ n = \frac{r}{R_M} = \frac{T_p + T_t}{T_p - T_t} = \frac{\qty{235}{min} + \qty{103}{min}}{\qty{235}{min} - \qty{103}{min}} = 2.5606 . $$
The umbra narrows behind the Earth at the rate set by the angular size of the Sun, the same as that of the Moon. Over the distance of the Moon it narrows by about one diameter of the Moon, so $2r = D_E - D_M$. With $2r = nD_M$,
$$ D_M = \frac{D_E}{1 + n} = \frac{\qty{12742}{km}}{3.5606} = \qty{3579}{km} . $$
The true diameter is $\qty{3474.8}{km}$ [@williams2024]. The result is 3 percent high, because the path was a little off the centre. The air of the Earth enlarges the shadow, and that pulls the result the other way.
:::

## The parallax of the Moon

The parallax $\pi_M$ in @eq:ems-hipparchus has a direct meaning. Two observers far apart on the Earth see the Moon in slightly different places against the stars, @fig:ems-moon-parallax. Take an observer who sees the Moon on the horizon. For this observer, the line to the Moon and the line from the centre of the Earth differ by the *horizontal parallax*. This is the angle that the radius of the Earth covers seen from the Moon. At the mean distance it is
$$ \pi_M = \arcsin\frac{R_E}{d_M} = \arcsin\frac{\const[4]{R_E}}{\qty{3.844e8}{m}} = \qty{0.9507}{°} = \qty{57.04}{′} , $$
nearly two diameters of the Moon. Ptolemy measured it with an instrument of rods [@ptolemy1998]. The skychart of Chapter 1 uses it too. It moves the Moon by this amount when it turns the place seen from the centre of the Earth into the place seen from Hanoi.

::: figure fig:ems-moon-parallax {fig=a1-02-moon-parallax width=0.9}
The parallax of the Moon. An observer who sees the Moon on the horizon sees it at the angle $\pi_M$ from the direction seen from the centre of the Earth. $\pi_M$ is the angle that the radius of the Earth covers seen from the Moon, $\qty{57}{′}$ at the mean distance. Not to scale.
:::

## Lasers on the Moon

Today we measure the distance of the Moon by timing light. The astronauts of Apollo 11, 14 and 15 left arrays of corner reflectors on the Moon, and two Soviet Lunokhod rovers carried more. A corner reflector sends light back along the way it came. Stations on the Earth fire short pulses of laser light at them and time the return, @fig:ems-llr. This is *lunar laser ranging*. Light takes
$$ \frac{2d_M}{c} = \frac{2 \times \qty{384400}{km}}{\const{c}} = \qty{2.564}{s} $$
for the round trip at the mean distance. A change of 1 mm in the distance changes the round trip by $\qty{6.7}{ps}$. Decades of such timings give the orbit of the Moon in fine detail. They show that the Moon moves away from the Earth by $\qty{38.30}{mm}$ a year [@williams2016]. @sec:ems-tides-and-day explains why.

::: figure fig:ems-llr {fig=a1-02-llr width=0.9}
Lunar laser ranging. A telescope on the Earth sends a pulse to a corner reflector on the Moon and times its return, 2.564 s at the mean distance. A corner reflector, three mirrors at right angles, sends the light back toward its source from any direction. Not to scale.
:::

::: check chk:ems-distances
1. A coin of diameter $\qty{2.0}{cm}$ covers the full Moon exactly. How far from your eye is it?
2. Why did the method of Aristarchus give a distance of the Sun 20 times too small, though the geometry is right?
3. In @eq:ems-hipparchus, which term is hardest to measure, and why can Hipparchus still find the distance of the Moon?
:::
