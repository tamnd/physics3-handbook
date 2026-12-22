---
title: Stars move
---

The stars are called fixed, and over a lifetime their patterns do not change. Yet each star moves through space, and from the Sun we see two parts of its motion: across the sky and along the line of sight. This section turns the two parts into the velocity of the star, follows the stars of the Hyades as they move together, and ends with the motion of the Sun itself.

## Proper motion

The angle by which a star moves across the sky in one year is its **proper motion** $\mu$, in arcseconds or milliarcseconds per year. Gaia measures it together with the parallax (@sec:dst-gaia). Over the years the position of a star moves along a straight line on the sky, and the parallax adds a small ellipse to it once a year. Gaia gives two parts of the proper motion, towards the east and towards the north, and $\mu$ is the square root of the sum of their squares.

In 1916 E. E. Barnard found a faint star in Ophiuchus with a large proper motion [@barnard1916]. In Gaia DR3 Barnard's star moves $-801.6$ mas a year towards the east and $10\,362.4$ mas a year towards the north, so $\mu = 10\,393$ mas/yr, or $\qty{10.39}{″}$ a year [@vallenari2023]. It moves almost due north, a little to the west. In 20 years it moves $\qty{208}{″}$, @fig:dst-barnard, and it crosses the width of the full Moon, about $\qty{1800}{″}$, in 173 years. Its parallax is 547.0 mas, so it is $\qty{1.828}{pc}$ away.

::: figure fig:dst-barnard {fig=a1-06-barnard width=0.5}
Barnard's star (accent) every 5 years from 2006 to 2026, against the stars of $G < 18$ in a field $\qty{6}{′}$ square, north up and east to the left. The places come from its position and proper motion in Gaia DR3 [@vallenari2023], along a straight line. The yearly ellipse of its parallax, $\qty{0.55}{″}$, is too small to see at this scale, and so are the motions of the other stars.
:::

## Tangential velocity

A proper motion is an angle per year. To turn it into a speed we need the distance. The speed of a star across the line of sight is its **tangential velocity** $v_\mathrm{t}$.

::: derivation der:dst-tangential (The factor 4.74)
A star at the distance $d$ moves across the line of sight with the speed $v_\mathrm{t}$. In a time $t$ it moves $v_\mathrm{t} t$, and from the Sun this step makes the small angle $\mu t = v_\mathrm{t} t/d$ in radians. Now measure $d$ in parsecs and $\mu$ in arcseconds per year. A parsec is the distance at which 1 au makes an angle of $\qty{1}{″}$ (@eq:dst-parsec). So a star at $d$ parsecs that moves 1 au in a year has $\mu = 1/d$ arcseconds per year, and in general $v_\mathrm{t} = \mu d$ in au per year. One au in one Julian year of $\qty{31557600}{s}$ is
$$ \frac{\const[full]{au}}{\qty{31557600}{s}} = \qty{4740.5}{m/s} = \qty{4.74}{km/s} . $$
So
$$ v_\mathrm{t} = 4.74\,\mu d , $$ {#eq:dst-tangential}
with $\mu$ in arcseconds per year, $d$ in parsecs and $v_\mathrm{t}$ in kilometres per second. With $d = 1/\varpi$ the same rule reads $v_\mathrm{t} = 4.74\,\mu/\varpi$, with $\mu$ in mas/yr and $\varpi$ in mas.
:::

::: example ex:dst-barnard-vt (How fast Barnard's star crosses the sky)
Barnard's star has $\mu = \qty{10.393}{″}$ a year and $d = \qty{1.828}{pc}$ in Gaia DR3 [@vallenari2023]. Find its tangential velocity.

By @eq:dst-tangential,
$$ v_\mathrm{t} = 4.74 \times 10.393 \times 1.828\ \mathrm{km/s} = \qty{90.1}{km/s} . $$
This is three times the speed of the Earth on its orbit about the Sun, $\qty{29.8}{km/s}$. Yet the star moves only $\qty{10.4}{″}$ a year across the sky, because it is $\qty{377000}{au}$ away.
:::

## Radial velocity

The proper motion shows only the motion across the sky. The motion along the line of sight, towards the Sun or away from it, is the *radial velocity* $v_\mathrm{r}$. Chapter 5 measures it from the Doppler shift of the lines in the spectrum of the star. It is positive for a star that moves away and negative for a star that comes closer. Unlike the tangential velocity, it needs no distance: the shift gives the speed in kilometres per second. Gaia DR3 gives the radial velocities of more than 33 million stars [@vallenari2023]. For Barnard's star it is $v_\mathrm{r} = \qty{-110.47}{km/s}$, so the star comes closer.

## Space velocity

The two parts are at right angles, @fig:dst-velocity-triangle. The velocity of the star relative to the Sun is its **space velocity** $v$. Its size is
$$ v = \sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2} , $$ {#eq:dst-space-velocity}
and it makes the angle $\theta$ with the line of sight, with $\tan\theta = v_\mathrm{t}/\lvert v_\mathrm{r}\rvert$. Here $\theta$ is measured from the line of sight away from the Sun for a star that moves away, and towards the Sun for one that comes closer.

::: figure fig:dst-velocity-triangle {fig=a1-06-velocity-triangle width=0.8 interactive=dst-space-velocity}
The velocity of a star at the distance $d$, a sketch not to scale. The space velocity $v$ (accent) splits into the radial velocity $v_\mathrm{r}$ along the line of sight and the tangential velocity $v_\mathrm{t}$ across it. The angle $\theta$ lies between $v$ and the line of sight. In one year the star moves across the sky by the angle $\mu$, seen from the Sun.
:::

::: example ex:dst-space-velocity (The space velocity of Barnard's star)
Barnard's star has $v_\mathrm{r} = \qty{-110.47}{km/s}$ and $v_\mathrm{t} = \qty{90.1}{km/s}$ (@ex:dst-barnard-vt). Find its space velocity and its direction.

By @eq:dst-space-velocity,
$$ v = \sqrt{(\qty{110.47}{km/s})^2 + (\qty{90.1}{km/s})^2} = \qty{142.6}{km/s} . $$
The angle from the line of sight is $\theta = \arctan(90.1/110.47) = \qty{39.2}{°}$, on the side towards the Sun, since $v_\mathrm{r}$ is negative. The star comes towards us at a slant, and @exr:dst-barnard-close finds how close it comes.
:::

## A cluster that moves together

The stars of a cluster move with nearly one space velocity. Their paths through space are then parallel, and parallel lines seen in perspective meet at one point, like the rails of a long straight track. On the sky, the proper motions of the members all point towards that point, the *convergent point*, @fig:dst-hyades-sky. Its direction is the direction of the velocity of the cluster.

For the 514 members of the Hyades with a parallax in Gaia DR3, the direction nearest to all the great circles of their proper motions is at right ascension $\qty{97.3}{°}$ and declination $\qty{7.0}{°}$. The great circles of single stars pass it at $\qty{0.9}{°}$ (rms). Gaia DR2 gave $\qty{97.5}{°}$ and $\qty{6.8}{°}$ [@babusiaux2018].

::: figure fig:dst-hyades-sky {fig=a1-06-hyades-sky width=1}
The Hyades on the sky from Gaia DR3 [@babusiaux2018; @vallenari2023], north up and east to the left, on a map that draws every great circle as a straight line. The dots are the 514 members with a parallax. The arrows are the paths of the 63 members brighter than $G = 8$ over 80 000 years at their present proper motions. The dashed lines continue the paths of the 8 brightest. All of them point to the convergent point (cross), at right ascension $\qty{97.3}{°}$ and declination $\qty{7.0}{°}$. The bar is $\qty{5}{°}$ near the centre of the map.
:::

The centre of the cluster is $\qty{30.5}{°}$ from the convergent point, so the velocity of the cluster makes the angle $\theta = \qty{30.5}{°}$ with the line of sight. The 334 members with a radial velocity in DR3 have the mean $v_\mathrm{r} = \qty{39.42}{km/s}$. Then @fig:dst-velocity-triangle gives the speed of the cluster:
$$ v = \frac{v_\mathrm{r}}{\cos\theta} = \frac{\qty{39.42}{km/s}}{\cos(\qty{30.5}{°})} = \qty{45.7}{km/s} . $$
Gaia DR2 found $\qty{46.4}{km/s}$ from the full velocities of the members [@babusiaux2018]. The tangential part, $v_\mathrm{t} = v_\mathrm{r}\tan\theta = \qty{23.2}{km/s}$, also gives the distance of each star from its proper motion by @eq:dst-tangential, with no parallax at all. @exr:dst-moving-cluster does this for one star.

## The Sun moves too

The Sun has its own motion among the stars near it. In 1783 William Herschel concluded from the proper motions of stars that the Sun moves towards the constellation Hercules [@herschel1783]. The stars ahead of the Sun seem to spread apart from that point, and those behind seem to close up, as the trees beside a road do for a driver.

Schönrich, Binney and Dehnen give the motion of the Sun relative to the local standard of rest, a circular orbit about the centre of the Galaxy at the place of the Sun. It is $\qty{11.1}{km/s}$ towards the centre of the Galaxy, $\qty{12.24}{km/s}$ in the direction of its rotation and $\qty{7.25}{km/s}$ towards its north pole [@schoenrich2010]. Together these give $\qty{18.0}{km/s}$ towards galactic longitude $\qty{47.8}{°}$ and latitude $\qty{23.7}{°}$. That is right ascension $\qty{267}{°}$ and declination $\qty{23}{°}$, in Hercules, where Herschel put it. Every space velocity of this section is relative to the Sun, so it holds the motion of the Sun as well as that of the star.

::: check chk:dst-motions
1. Two stars have the same proper motion, and one is twice as far as the other. How do their tangential velocities compare?
2. A star has $v_\mathrm{r} = 0$. Does it move relative to the Sun?
3. Why does the radial velocity need no distance, while the tangential velocity does?
:::
