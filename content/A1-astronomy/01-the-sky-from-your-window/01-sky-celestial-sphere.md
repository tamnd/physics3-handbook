---
title: The celestial sphere
---

Go out on a clear night, away from street lights, and watch the sky for a few hours. What you see is what people have seen for thousands of years. We describe it first. Then we build from it the first model of astronomy, the sphere of the sky.

## What you see in one night

Face south first. Stars rise on the left, in the east, and climb on slanted paths. They are highest when they pass the south, then sink on the right, in the west. Now face north. Here some stars never set. They go round one point of the sky in circles, against the hands of a clock. Polaris, a star of middle brightness, sits almost at that point. @fig:sky-one-night shows the two views, computed for six hours of a night in Hanoi.

::: figure fig:sky-one-night {fig=a1-01-one-night width=1}
Six hours of the sky of Hanoi, from 18:00 to 24:00 on 1 January 2027, computed with `skychart`. Each line is the path of one bright star, with a dot at its place at 24:00. (a) Facing south: stars rise in the east (left), are highest at the south and set in the west (right). (b) Facing north: stars turn against the clock about the pole, marked with a cross, $\qty{21}{°}$ above the horizon.
:::

Three facts stand out. First, the stars keep their places with respect to each other. The pattern of Orion is the same all night and every year; only the whole pattern turns. Second, every star turns about the same point at the same rate, about $\qty{15}{°}$ in an hour. Third, the next night the stars come back to the same places about four minutes earlier. So after a month, the sky of 20:00 is the sky that you saw at 22:00 a month before.

## The sphere as a model

If the stars keep their places, perhaps they are fixed to one thing that turns. Picture them on the inside of a large sphere, with you at its centre. The sphere turns once a day about an axis through you. This is the **celestial sphere**. It is a model of the directions to the stars, and nothing more. Every star has a direction from you, and a direction is a point on a sphere of any radius about you. The radius does not matter, so we take it to be 1.

But the sphere does not turn. The Earth turns under it, from west to east, once a day. So the sky seems to turn from east to west about the axis of the Earth. In the same way the trees seem to move past the window of a train. For the directions of the stars the two pictures give the same result, and the turning sphere of @fig:sky-sphere is the simpler one to draw.

::: figure fig:sky-sphere {fig=a1-01-sphere width=1}
The celestial sphere of an observer O at the latitude $\phi$ in the north. The horizon is the great circle at right angles to the plumb line; the zenith Z is straight up. The axis of the sky goes through O and the poles P and P′; the celestial equator is the great circle halfway between them. The meridian is the great circle through the zenith and the poles. It meets the horizon at the north point N and the south point S. The arrow shows the turning of the sky, from east to west.
:::

@fig:sky-sphere names the parts. The horizon is the great circle of the sphere at right angles to the plumb line. Half of the sphere is above it, and half below, hidden by the ground. The point straight above you, on the plumb line, is the **zenith**. The point straight below is the nadir.

The sky turns about an axis parallel to the axis of the Earth. This axis meets the sphere at two points, the north and the south **celestial pole**. The great circle halfway between them is the **celestial equator**, the equator of the Earth carried out onto the sky. A star on the celestial equator is above the equator of the Earth at some time of each day.

The great circle through the zenith and the two celestial poles is the **meridian**. It runs from the north point of the horizon, up through the zenith, down to the south point. Every star crosses the meridian twice a day, once above the pole and once below it. The crossing above the pole, at the greatest height of the star, is its upper transit.

## The pole and the latitude

How high above your horizon does the pole stand? The axis of the sky is parallel to the axis of the Earth. The stars are so far away that a parallel line through you points to the same place on the sky. So you can find the angle from a section of the Earth through the poles and through you, @fig:sky-pole-latitude.

::: derivation der:sky-pole-altitude (The altitude of the pole is the latitude)
Let O be the observer at the latitude $\phi$, the angle at the centre of the Earth between the equator and O. The plumb line at O points away from the centre, and the horizon at O is at right angles to it. The axis of the Earth is at right angles to the plane of the equator. So the angle between the plumb line and the axis is $\qty{90}{°} - \phi$, and the line from O toward the north celestial pole makes the same angle with the plumb line. The angle of the pole above the horizon is then
$$ h_\mathrm{pole} = \qty{90}{°} - (\qty{90}{°} - \phi) = \phi . $$ {#eq:sky-pole-altitude}
In the south, with $\phi < 0$, the north pole is $|\phi|$ below the horizon, and the south celestial pole is $|\phi|$ above it.
:::

::: figure fig:sky-pole-latitude {fig=a1-01-pole-latitude width=0.8}
A section of the Earth through the poles and through the observer O at the latitude $\phi$, not to scale. The horizon at O is at right angles to the plumb line. The line from O to the pole of the sky is parallel to the axis of the Earth, so it makes the angle $\phi$ with the horizon.
:::

This is the main fact of the chapter. At the North Pole the celestial pole is at the zenith. At the equator it is on the horizon. In between, its altitude is the latitude. So a sailor in the north could find the latitude of the ship from the altitude of the pole star. This worked long before any clock was good enough to find the longitude. In @sec:sky-pole-lab you do the same with a phone.

::: example ex:sky-polaris-vietnam (Polaris from Hanoi and from Ho Chi Minh City)
Hanoi is at the latitude $\phi = \qty{21.03}{°}$ and Ho Chi Minh City at $\phi = \qty{10.82}{°}$. By @eq:sky-pole-altitude the north celestial pole stands $\qty{21.03}{°}$ above the north horizon of Hanoi and $\qty{10.82}{°}$ above that of Ho Chi Minh City. Polaris is not exactly at the pole. In 2027 its declination is $\qty{89.38}{°}$ (@sec:sky-coordinates), so it lies $\qty{0.62}{°}$ from the pole and draws a small circle around it each day. Its altitude swings between $\phi - \qty{0.62}{°}$ and $\phi + \qty{0.62}{°}$: from Hanoi between $\qty{20.41}{°}$ and $\qty{21.65}{°}$, and from Ho Chi Minh City between $\qty{10.20}{°}$ and $\qty{11.44}{°}$. At 20:00 on 1 January 2027 Polaris is near the top of its circle, and `skychart` gives $\qty{21.65}{°}$ from Hanoi and $\qty{11.44}{°}$ from Ho Chi Minh City.
:::

## Three latitudes

The sky turns in the same way for everyone, but it does not look the same everywhere. The tilt of its axis above your horizon decides how the stars move for you. @fig:sky-three-latitudes shows the sphere at three places.

::: figure fig:sky-three-latitudes {fig=a1-01-three-latitudes width=1}
The celestial sphere at three latitudes, with the paths of four stars in one day. The horizon is the thick line, and the part of each path below it is dashed. (a) At the North Pole the pole is at the zenith, and every star moves on a circle parallel to the horizon; no star rises or sets. (b) At the equator both poles are on the horizon, and every star rises straight up and is up for 12 hours. (c) At $\qty{21}{°}$ N, the latitude of Hanoi, the paths are slanted; stars near the north pole never set and stars near the south pole never rise.
:::

At the North Pole the axis of the sky is vertical. Each star moves on a circle parallel to the horizon, at a fixed altitude. The stars of the southern half of the sky are never seen. At the equator the axis lies on the horizon. Each star rises straight up in the east, crosses the meridian and sets straight down in the west. Every star of the sky is above the horizon for half of each day. In Vietnam the axis is tilted by the latitude, and the paths of the stars are slanted, as in the south view of @fig:sky-one-night.

## Circumpolar stars

Some stars of the north never set, as the north view of @fig:sky-one-night shows. Which ones? At a latitude $\phi$ in the north, a star close to the north celestial pole moves on a small circle about it. If the circle stays above the horizon, the star never sets: it is a **circumpolar star**. In the same way, a star close to the south celestial pole moves on a circle that stays below the horizon, and it never rises.

The declination $\delta$ of a star is its angle north of the celestial equator, negative to the south (@sec:sky-coordinates). So the star is $\qty{90}{°} - \delta$ from the north celestial pole, and each day it goes round the pole on a circle of that angular radius.

::: derivation der:sky-circumpolar (The limits of the circumpolar stars)
For an observer at the latitude $\phi > 0$, a star of declination $\delta$ is lowest when it crosses the meridian below the pole, at the altitude $h_\text{low} = \phi - (\qty{90}{°} - \delta) = \phi + \delta - \qty{90}{°}$. It never sets if $h_\text{low} > 0$:
$$ \delta > \qty{90}{°} - \phi . $$ {#eq:sky-circumpolar}
By the symmetry of the sphere, a star near the south pole is highest when it crosses the meridian in the south, at $h_\text{high} = \qty{90}{°} - \phi + \delta$ (@eq:sky-meridian-altitude). It never rises if $h_\text{high} < 0$:
$$ \delta < -(\qty{90}{°} - \phi) . $$ {#eq:sky-never-rises}
Every star between the two limits rises and sets once a day, @fig:sky-circumpolar. In the south, with $\phi < 0$, the roles of the poles swap.
:::

::: figure fig:sky-circumpolar {fig=a1-01-circumpolar width=0.9 interactive=sky-latitude}
The sphere at $\qty{21}{°}$ N, seen from the west, so that the meridian is the circle of the drawing and the paths of the stars are straight lines at right angles to the axis. Stars with $\delta > \qty{69}{°}$ (the cap round P) never set. Stars with $\delta < -\qty{69}{°}$ (the cap round P′) never rise. The others rise and set. Kochab, Betelgeuse, Canopus and Acrux are marked.
:::

::: example ex:sky-never-rise (The stars that Hanoi never sees)
At Hanoi, with $\phi = \qty{21.03}{°}$, @eq:sky-never-rises says that a star with $\delta < -(\qty{90}{°} - \qty{21.03}{°}) = -\qty{68.97}{°}$ never rises. The cap of the sky that Hanoi never sees has the angular radius $\qty{68.97}{°}$ about the south celestial pole. The stars of Crux, the Southern Cross, are a little outside it: Acrux, at $\delta = -\qty{63.24}{°}$, reaches $h_\text{high} = \qty{90}{°} - \qty{21.03}{°} - \qty{63.24}{°} = \qty{5.73}{°}$ above the south horizon, low but visible on a clear spring evening. Canopus, at $\delta = -\qty{52.71}{°}$, reaches $\qty{16.26}{°}$. By @eq:sky-circumpolar, the stars with $\delta > \qty{68.97}{°}$ never set: Polaris and Kochab do not, while Dubhe, at $\delta = \qty{61.60}{°}$, dips below the north horizon each day.
:::

So Kochab, $\qty{16}{°}$ from the pole and so at $\delta = \qty{74}{°}$, stays up all night, while Betelgeuse and Canopus set. This answers the first question of @fig:sky-predict.

## The stars are not on a sphere

The celestial sphere is a model of directions. It says nothing about distances, so it would be wrong to read it as a real shell. Two stars that look close together on the sky can lie at distances that differ by a large factor. In Orion, Bellatrix is about 250 light-years away, but Rigel is about 860. @fig:sky-star-distances puts twenty bright stars on a scale of distance.

::: figure fig:sky-star-distances {fig=a1-01-star-distances width=1}
The distances of twenty bright stars, on a log scale in light-years, rounded from the tables of @fraknoi2022. They span a factor of about 600, from Alpha Centauri at 4.4 light-years to Deneb at about 2600. The distances of Betelgeuse, Antares and Deneb are uncertain by 20 percent or more. The Moon and the Sun, at 1.3 light-seconds and 8.3 light-minutes, would be far off the left edge.
:::

Why does a model that ignores the distances work so well? Because the stars are far compared with the size of the Earth and with the distance the Earth moves in a day. The nearest star is $\qty{4e16}{m}$ away. Two observers $\qty{1e7}{m}$ apart on the Earth see it in directions that differ by about $\qty{1e7}{m}/\qty{4e16}{m} = 2.5 \times 10^{-10}$ rad. This is far less than any instrument of this chapter can measure. For each star the lines of sight from every place on the Earth are parallel, @fig:sky-parallel, and that is all the sphere needs. The Moon is the exception. It is close enough that its place on the sky shifts by up to about $\qty{2}{°}$ between two places on the Earth. Chapter 2 uses this shift, and Chapter 6 measures the small shifts of the stars over a year to find their distances.

::: figure fig:sky-parallel {fig=a1-01-parallel width=0.8}
Why the directions to a star are the same from every place on the Earth, not to scale. The lines of sight from two observers to a star are parallel, because the star is more than $10^9$ times farther away than the size of the Earth. The direction to the star makes a different angle with each local horizon, so the star stands at a different altitude for each observer.
:::

::: check chk:sky-sphere
1. At what altitude is the north celestial pole for an observer at the latitude $\qty{45}{°}$ N? At the equator?
2. At the latitude $\qty{45}{°}$ N, which declinations are circumpolar, and which never rise?
3. A star rises exactly in the east. Where on the sky is it?
:::
