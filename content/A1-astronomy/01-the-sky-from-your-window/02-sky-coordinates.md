---
title: Coordinates on the sky
---

How do you tell a friend where to look for a star? A point on the sky is a direction, and a direction takes two angles to give. Latitude and longitude do the same for a place on the Earth. On the sky we use two pairs of angles. One pair is tied to your horizon and tells you where to look now. The other is tied to the stars and stays the same all night and for many years. We need both, and a way to turn one into the other.

## Altitude and azimuth

To point at a star, you turn to face it and then tip your head up. The two angles of these two moves are the **altitude and azimuth** of the star, @fig:sky-altaz. The altitude $h$ is the angle of the star above the horizon, from $\qty{0}{°}$ on the horizon to $\qty{90}{°}$ at the zenith. Below the horizon it is negative. The azimuth $A$ is the angle along the horizon from the north point to the foot of the star. It is measured through the east: north is $\qty{0}{°}$, east $\qty{90}{°}$, south $\qty{180}{°}$ and west $\qty{270}{°}$. A phone compass reads the azimuth to a few degrees, and a phone inclinometer reads the altitude.

::: figure fig:sky-altaz {fig=a1-01-altaz width=0.8}
The altitude $h$ and the azimuth $A$ of a star X. The great circle through the zenith Z and X meets the horizon at F. The altitude is the arc FX, up from the horizon. The azimuth is the arc NF, along the horizon from the north point N through the east point E.
:::

The two angles are easy to measure and easy to use, but they belong to one place and one instant. As the sky turns, the altitude and the azimuth of every star change all the time. An observer in another city also sees the same star at other angles. So a catalogue of stars cannot list them.

## Right ascension and declination

A catalogue needs angles that turn with the sky. Take the celestial equator in place of the horizon, and the celestial poles in place of the zenith and the nadir, @fig:sky-radec. The **declination** $\delta$ of a star is its angle north of the celestial equator. It runs from $\qty{90}{°}$ at the north celestial pole to $-\qty{90}{°}$ at the south one. It is the latitude of the sky.

::: figure fig:sky-radec {fig=a1-01-radec width=0.8}
The right ascension $\alpha$ and the declination $\delta$ of a star X. The great circle through the poles and X meets the celestial equator at F. The declination is the arc FX, north from the equator. The right ascension is the arc from the vernal equinox V to F, measured east along the equator, in hours.
:::

The longitude of the sky needs a zero point that turns with the stars. Astronomers use the vernal equinox, the point of the celestial equator where the Sun crosses it going north each year in March (@sec:sky-sun-year). The **right ascension** $\alpha$ of a star is the angle along the celestial equator from the vernal equinox to the foot of the star. It is measured to the east. It is given in hours, minutes and seconds, with $\qty{1}{h}$ for $\qty{15}{°}$, so that a full circle is 24 h. Why hours? Because the sky is a clock of its own: it turns by about one hour of right ascension in one hour of time.

Sirius, for example, has the right ascension 6 h 45 min 9 s and the declination −16° 43′ in the catalogue. These numbers are the same tonight in Hanoi and in Sydney, and the same next year. But they change slowly over decades, as @sec:sky-moving-axis explains, so a catalogue gives them for a fixed date, its epoch. The catalogue of this chapter, the Bright Star Catalogue [@hoffleit1991], uses the epoch J2000, noon on 1 January 2000.

## The hour angle

What links the two pairs is the turning of the sky. The **hour angle** $H$ of a star is the angle along the celestial equator from the meridian to the foot of the star. It is measured to the west, @fig:sky-hour-angle. A star on the meridian, above the pole, has $H = 0$. Three hours later the sky has turned by $\qty{45}{°}$, and the star has $H = 3$ h. The hour angle grows at the rate of the turning of the sky, so it tells you how long ago the star crossed the meridian.

::: figure fig:sky-hour-angle {fig=a1-01-hour-angle width=0.8}
The sky seen from above the north celestial pole P. The meridian is the line from P toward the south. The hour angle $H$ of the star X is measured west from the meridian, and it grows as the sky turns. The right ascension $\alpha$ is measured east from the vernal equinox V. Their sum is the hour angle of the vernal equinox, the local sidereal time $\theta_\mathrm{L}$.
:::

The vernal equinox turns with the sky too, so it also has an hour angle. @fig:sky-hour-angle shows that the hour angle of the equinox is the sum of the hour angle and the right ascension of any star. This angle is the local sidereal time $\theta_\mathrm{L}$ (@sec:sky-time), and
$$ H = \theta_\mathrm{L} - \alpha . $$ {#eq:sky-hour-angle}
A star crosses the meridian when $H = 0$, that is when the local sidereal time equals its right ascension. So the right ascension in hours is also the sidereal time at which the star crosses.

## The change of frame as a rotation

The catalogue and the sidereal time give the hour angle and the declination of a star. But to point at the star, you need its altitude and azimuth. We turn one pair into the other with unit vectors, because then the change is one rotation and nothing else.

Take two frames at the observer, @fig:sky-frames. The horizon frame has the unit vectors $\hat{\mathbf{s}}$ to the south point, $\hat{\mathbf{e}}$ to the east point and $\hat{\mathbf{z}}$ to the zenith. The equator frame keeps the same $\hat{\mathbf{e}}$ and has $\hat{\mathbf{p}}$ to the north celestial pole. Its third vector $\hat{\mathbf{m}}$ points to where the celestial equator crosses the meridian above the horizon. Both frames are right-handed: $\hat{\mathbf{s}}\times\hat{\mathbf{e}} = \hat{\mathbf{z}}$ and $\hat{\mathbf{m}}\times\hat{\mathbf{e}} = \hat{\mathbf{p}}$.

::: figure fig:sky-frames {fig=a1-01-frames width=0.9 interactive=sky-frames}
The two frames, drawn in the plane of the meridian; the east vector $\hat{\mathbf{e}}$ points out of the page and is shared by both. The horizon frame has $\hat{\mathbf{s}}$ and $\hat{\mathbf{z}}$; the equator frame has $\hat{\mathbf{m}}$ and $\hat{\mathbf{p}}$. A turn by the angle $\qty{90}{°} - \phi$ about $\hat{\mathbf{e}}$ takes $\hat{\mathbf{z}}$ to $\hat{\mathbf{p}}$ and $\hat{\mathbf{s}}$ to $\hat{\mathbf{m}}$.
:::

The unit vector $\hat{\mathbf{u}}$ toward a star has components in each frame. In the horizon frame, the star is at the altitude $h$, and its azimuth is $A$ from the north, which is $-\hat{\mathbf{s}}$. In the equator frame, it is at the declination $\delta$, and its hour angle $H$ is measured to the west, which is $-\hat{\mathbf{e}}$. So
$$ \hat{\mathbf{u}} = -\cos h\cos A\,\hat{\mathbf{s}} + \cos h\sin A\,\hat{\mathbf{e}} + \sin h\,\hat{\mathbf{z}} = \cos\delta\cos H\,\hat{\mathbf{m}} - \cos\delta\sin H\,\hat{\mathbf{e}} + \sin\delta\,\hat{\mathbf{p}} . $$ {#eq:sky-two-frames}

::: derivation der:sky-rotation (The altitude and azimuth from the hour angle and the declination)
In the plane of the meridian, @fig:sky-frames, the pole is at the altitude $\phi$ in the north (@eq:sky-pole-altitude), and $\hat{\mathbf{m}}$ is at right angles to it, at the altitude $\qty{90}{°} - \phi$ in the south. So
$$ \hat{\mathbf{m}} = \sin\phi\,\hat{\mathbf{s}} + \cos\phi\,\hat{\mathbf{z}} , \qquad \hat{\mathbf{p}} = -\cos\phi\,\hat{\mathbf{s}} + \sin\phi\,\hat{\mathbf{z}} . $$
Put these into the right side of @eq:sky-two-frames and collect the terms of $\hat{\mathbf{s}}$, $\hat{\mathbf{e}}$ and $\hat{\mathbf{z}}$. In matrix form,
$$ \begin{pmatrix} -\cos h\cos A \\ \cos h\sin A \\ \sin h \end{pmatrix} = \begin{pmatrix} \sin\phi & 0 & -\cos\phi \\ 0 & 1 & 0 \\ \cos\phi & 0 & \sin\phi \end{pmatrix} \begin{pmatrix} \cos\delta\cos H \\ -\cos\delta\sin H \\ \sin\delta \end{pmatrix} . $$ {#eq:sky-rotation}
The three rows give
$$ \sin h = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H , $$ {#eq:sky-sin-h}
$$ \cos h\sin A = -\cos\delta\sin H , \qquad \cos h\cos A = \cos\phi\sin\delta - \sin\phi\cos\delta\cos H . $$ {#eq:sky-azimuth}
The first gives $h$ between $-\qty{90}{°}$ and $\qty{90}{°}$. The two in @eq:sky-azimuth give $\sin A$ and $\cos A$, and so $A$ in the right quarter of the circle.
:::

The matrix $R$ of @eq:sky-rotation is a rotation by $\qty{90}{°} - \phi$ about the east axis. Its columns are the vectors $\hat{\mathbf{m}}$, $\hat{\mathbf{e}}$ and $\hat{\mathbf{p}}$ written in the horizon frame, and they are unit vectors at right angles to each other. So $R^\mathsf{T}R = I$, the matrix keeps the length of every vector, and its determinant is $\sin^2\phi + \cos^2\phi = 1$. The inverse change, from the horizon to the equator, is the transpose $R^\mathsf{T}$, a turn back by the same angle. The program `skychart` makes the change in exactly this way (@sim:sky-skychart in @sec:sky-sun-year).

Two checks test the rotation against what we already know. For the north celestial pole, $\delta = \qty{90}{°}$, and @eq:sky-sin-h gives $\sin h = \sin\phi$, so $h = \phi$: the rotation gives @eq:sky-pole-altitude again. Now take a star on the celestial equator, $\delta = 0$, at $H = \pm\qty{90}{°}$. Then @eq:sky-sin-h gives $h = 0$ and @eq:sky-azimuth gives $\cos A = 0$: the star is on the horizon at the east or the west point. So every star of the celestial equator rises due east and sets due west, at every latitude.

::: example ex:sky-sirius-now (Sirius at 20:00 in Hanoi)
At 20:00 on 1 January 2027 in Hanoi, $\phi = \qty{21.03}{°}$, Sirius has the declination of the date $\delta = -\qty{16.75}{°}$ and the hour angle $H = -\qty{59.78}{°}$. The minus sign says that it is east of the meridian, and it crosses the meridian about 4 hours later. By @eq:sky-sin-h,
$$ \sin h = \sin\qty{21.03}{°}\sin(-\qty{16.75}{°}) + \cos\qty{21.03}{°}\cos\qty{16.75}{°}\cos\qty{59.78}{°} = -0.1034 + 0.4499 = 0.3464 , $$
so $h = \qty{20.27}{°}$. By @eq:sky-azimuth, $\cos h\sin A = -\cos\qty{16.75}{°}\sin(-\qty{59.78}{°}) = 0.8274$ and $\cos h\cos A = \cos\qty{21.03}{°}\sin(-\qty{16.75}{°}) - \sin\qty{21.03}{°}\cos\qty{16.75}{°}\cos\qty{59.78}{°} = -0.4420$. The sine is positive and the cosine negative, so $A$ is between $\qty{90}{°}$ and $\qty{180}{°}$: $A = \qty{118.1}{°}$, in the east-south-east. Sirius is $\qty{20}{°}$ up in the east-south-east, as on the map of @fig:sky-map-south.
:::

## The altitude at the meridian

A star is best seen at its highest, when it crosses the meridian above the pole, at $H = 0$. Then @eq:sky-sin-h gives $\sin h = \sin\phi\sin\delta + \cos\phi\cos\delta = \cos(\phi - \delta)$.

::: derivation der:sky-meridian-altitude (The altitude at the meridian)
At $H = 0$, $\sin h = \cos(\phi - \delta) = \sin(\qty{90}{°} - |\phi - \delta|)$, and $h$ is between $0$ and $\qty{90}{°}$ when the star is up. So $h = \qty{90}{°} - |\phi - \delta|$. For a star south of the zenith, $\delta < \phi$, this is
$$ h = \qty{90}{°} - \phi + \delta , $$ {#eq:sky-meridian-altitude}
and the star crosses the meridian in the south. For $\delta > \phi$ the star crosses north of the zenith, at $h = \qty{90}{°} + \phi - \delta$. @fig:sky-meridian-altitude shows the first case in the plane of the meridian: the celestial equator is $\qty{90}{°} - \phi$ above the south point, and the star is $\delta$ above the equator.
:::

::: figure fig:sky-meridian-altitude {fig=a1-01-meridian-altitude width=0.7}
The plane of the meridian at the latitude $\phi$. The celestial equator crosses the meridian at the altitude $\qty{90}{°} - \phi$ above the south point S. A star of declination $\delta$ crosses $\delta$ above it, at $h = \qty{90}{°} - \phi + \delta$. The pole P is at the altitude $\phi$ above the north point N.
:::

In Hanoi the celestial equator crosses the meridian at $\qty{90}{°} - \qty{21.03}{°} = \qty{68.97}{°}$ in the south. Sirius, at $\delta = -\qty{16.75}{°}$, crosses at $\qty{68.97}{°} - \qty{16.75}{°} = \qty{52.22}{°}$. Aldebaran, at $\delta = \qty{16.56}{°}$, crosses at $\qty{85.53}{°}$, almost at the zenith. A star with $\delta = \phi$ passes through the zenith itself.

## Rising and setting

How long is a star above the horizon each day? It rises or sets when $h = 0$, and then @eq:sky-sin-h gives the hour angle $H_0$ of the setting:
$$ \cos H_0 = -\tan\phi\tan\delta . $$ {#eq:sky-rising}
The star is up from $H = -H_0$ to $H = H_0$, for the angle $2H_0$ of the turn of the sky. At the setting @eq:sky-azimuth gives $\cos A = \sin\delta/\cos\phi$, so a star of positive declination rises north of east, and one of negative declination rises south of east.

::: example ex:sky-time-up (How long Betelgeuse and Canopus are up)
In Hanoi, $\phi = \qty{21.03}{°}$. Betelgeuse has $\delta = \qty{7.41}{°}$. By @eq:sky-rising, $\cos H_0 = -\tan\qty{21.03}{°}\tan\qty{7.41}{°} = -0.0500$, so $H_0 = \qty{92.87}{°}$, and the star is up for $2H_0 = \qty{185.74}{°}$ of the turn of the sky. The sky turns by $\qty{15.04}{°}$ in an hour of our clocks (@sec:sky-time), so Betelgeuse is up for $\qty{185.74}{°}/(\qty{15.04}{°/h}) = \qty{12.35}{h}$. Canopus has $\delta = -\qty{52.71}{°}$: $\cos H_0 = 0.5049$, $H_0 = \qty{59.68}{°}$, and it is up for $\qty{119.36}{°}/(\qty{15.04}{°/h}) = \qty{7.94}{h}$. A star of the celestial equator is up for $\qty{180}{°}/(\qty{15.04}{°/h}) = \qty{11.97}{h}$, half of a turn of the sky.
:::

This answers the second question of @fig:sky-predict. Betelgeuse, a little north of the celestial equator, is up for more than half of the day and rises $\qty{8}{°}$ north of east. Canopus is up for less than eight hours and never climbs more than about $\qty{16}{°}$.

## A map of the sky

To find these stars on a real night, you need a map of the sky. It shows the stars as you see them facing one way. @fig:sky-map-south shows the sky of Hanoi facing south at 20:00 on 1 January 2027, and @fig:sky-map-north the same sky facing north. On a map of the sky facing south, north is up and east is on the left. This is the opposite of a map of the ground, because you look up at the sky from below.

::: figure fig:sky-map-south {fig=a1-01-map-south width=1 interactive=sky-tonight}
The sky of Hanoi facing south at 20:00 on 1 January 2027, from `skychart`: altitude up and azimuth along the bottom, from east (left) to west (right). The area of each dot grows with the brightness of the star. The dashed line is the celestial equator, which meets the horizon at the east and west points and crosses the meridian at $\qty{69}{°}$. Orion is in the east-south-east with Sirius below it, Aldebaran is high in the east, Saturn is in the south-west, and Canopus is low in the south-south-east.
:::

::: figure fig:sky-map-north {fig=a1-01-map-north width=0.9}
The same sky facing north. The cross is the north celestial pole at $\qty{21}{°}$, with Polaris beside it. Capella is high in the north-east and Mirfak in the north-north-east; Deneb is low in the north-west and sets at 21:30. Dubhe is low in the north-north-east and climbing.
:::

Through the night the altitude of each star changes, and the way it changes depends on its declination. @fig:sky-alt-night plots three stars of the map.

::: figure fig:sky-alt-night {fig=a1-01-alt-night width=0.9}
The altitude of Polaris, Sirius and Canopus over the night of 1 January 2027 in Hanoi, from `skychart`. Polaris stays near $\qty{21}{°}$. Sirius climbs to $\qty{52}{°}$ at 23:58, when it crosses the meridian. Canopus is up for about 8 hours and climbs only to about $\qty{16}{°}$.
:::

::: check chk:sky-coordinates
1. A star is due west, halfway between the horizon and the zenith. Give its altitude and azimuth.
2. A star of the celestial equator crosses the meridian. What is its altitude in Hanoi? In Sydney, at $\phi = -\qty{33.87}{°}$, where does it cross?
3. The star Vega has $\delta = \qty{38.8}{°}$. At what altitude does it cross the meridian in Hanoi, and on which side of the zenith?
:::
