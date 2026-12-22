---
title: The Sun through the year
---

Why is the noon Sun high in June and low in December? The stars return to their places every sidereal day, but the Sun does not. It moves among the stars by about $\qty{1}{°}$ a day, and in a year it goes once around the sky. Its path, and the tilt of that path, set the seasons, the length of the day and the height of the noon Sun.

## The ecliptic

You cannot see the stars around the Sun in daylight, but you can see which stars set soon after it. In January the evening sky of the west holds Capricornus; by April it holds Taurus. So the Sun moves east among the stars, and after one year it is back at the same star. Its path on the celestial sphere is a great circle, the **ecliptic**, @fig:sky-ecliptic. The ecliptic is the plane of the orbit of the Earth, carried out onto the sky. From the Earth, the Sun is always seen in that plane.

::: figure fig:sky-ecliptic {fig=a1-01-ecliptic width=0.9}
The ecliptic (dashed, accent) on the celestial sphere, tilted by $\varepsilon = \qty{23.44}{°}$ to the celestial equator (dashed). The two circles cross at the equinoxes V (March) and A (September). The Sun is furthest north of the equator at the June solstice and furthest south at the December solstice. The arrow shows the motion of the Sun, east among the stars, about $\qty{1}{°}$ a day.
:::

The axis of the Earth is not at right angles to the plane of its orbit. It is tilted by $\qty{23.44}{°}$ from the normal of the orbit, so the celestial equator is tilted by the same angle to the ecliptic, @fig:sky-ecliptic. This angle is the **obliquity of the ecliptic** $\varepsilon$. In 2027 it is $\qty{23.436}{°}$, and it falls by about $\qty{0.013}{°}$ a century. It stays $\qty{23.44}{°}$ to four figures until the early 2030s, and the change is too small to matter in this chapter.

The direction of the axis is fixed in space over a year: it points at Polaris in January and in July alike. So as the Earth goes around the Sun, its north half leans toward the Sun in June and away from it in December, @fig:sky-orbit-seasons. This is the whole cause of the seasons, as the rest of the section shows.

::: figure fig:sky-orbit-seasons {fig=a1-01-orbit-seasons width=1}
The Earth on its orbit at the equinoxes and the solstices, seen from above the north side of the orbit and not to scale. The axis points the same way all year. In June the north half leans toward the Sun and has its summer; in December it leans away. At the equinoxes the axis is at right angles to the line to the Sun, and day and night are equal everywhere.
:::

## Equinoxes and solstices

The ecliptic crosses the celestial equator at two points. At the vernal equinox the Sun crosses the equator going north, about 20 March. At the autumnal equinox it crosses going south, about 23 September. Each crossing is an **equinox**, from the Latin for "equal night". On those days the Sun is on the celestial equator. So by @sec:sky-coordinates it rises due east, sets due west and is up for about 12 hours everywhere.

Halfway between the equinoxes the Sun is furthest from the equator. About 21 June it is $\qty{23.44}{°}$ north of it, and about 22 December $\qty{23.44}{°}$ south. Each of these is a **solstice**, from the Latin for "the Sun stands still". Near it the declination of the Sun stops growing and turns back. The names June and December solstice hold in both hemispheres; "summer solstice" means June in Hanoi and December in Sydney.

## The declination of the Sun

How far north of the equator is the Sun on a given day? We give its place on the ecliptic by its ecliptic longitude $\lambda_\odot$, the angle along the ecliptic from the vernal equinox, measured east. It grows by $\qty{360}{°}$ in a year, a little faster in January and slower in July. The declination then follows from a rotation, as in @sec:sky-coordinates.

::: derivation der:sky-sun-declination (The declination of the Sun)
Take a frame with $\hat{\mathbf{x}}$ toward the vernal equinox, which lies on both the ecliptic and the equator. In the ecliptic frame, $\hat{\mathbf{y}}'$ is in the ecliptic at $\qty{90}{°}$ east of the equinox and $\hat{\mathbf{z}}'$ is the north pole of the ecliptic. In the equator frame, $\hat{\mathbf{y}}$ is in the equator at $\qty{90}{°}$ east of the equinox and $\hat{\mathbf{z}}$ is the north celestial pole. The two frames share $\hat{\mathbf{x}}$, and the second is turned from the first by $\varepsilon$ about $\hat{\mathbf{x}}$: $\hat{\mathbf{y}}' = \cos\varepsilon\,\hat{\mathbf{y}} + \sin\varepsilon\,\hat{\mathbf{z}}$. The Sun is on the ecliptic, in the direction
$$ \hat{\mathbf{u}}_\odot = \cos\lambda_\odot\,\hat{\mathbf{x}} + \sin\lambda_\odot\,\hat{\mathbf{y}}' = \cos\lambda_\odot\,\hat{\mathbf{x}} + \sin\lambda_\odot\cos\varepsilon\,\hat{\mathbf{y}} + \sin\lambda_\odot\sin\varepsilon\,\hat{\mathbf{z}} . $$
The $\hat{\mathbf{z}}$ component is the sine of the declination, so
$$ \sin\delta_\odot = \sin\varepsilon\sin\lambda_\odot . $$ {#eq:sky-sun-declination}
The other two give the right ascension, $\tan\alpha_\odot = \cos\varepsilon\tan\lambda_\odot$.
:::

At the equinoxes, $\lambda_\odot = 0$ or $\qty{180}{°}$, and $\delta_\odot = 0$. At the solstices, $\lambda_\odot = \qty{90}{°}$ or $\qty{270}{°}$, and $\delta_\odot = \pm\varepsilon$. In between, the declination follows a curve close to a sine, @fig:sky-sun-declination. It changes fastest at the equinoxes, by $\qty{0.4}{°}$ a day, and hardly at all near the solstices.

::: figure fig:sky-sun-declination {fig=a1-01-sun-declination width=0.9}
The declination of the Sun at 12:00 UT on each day of 2027, from `skychart`. It crosses zero at the equinoxes, 20 March and 23 September, and reaches $\pm\qty{23.44}{°}$ at the solstices, 21 June and 22 December. The dashed lines mark the latitudes of Hanoi and of Ho Chi Minh City: on the days when the curve crosses them, the noon Sun is at the zenith of the city.
:::

## The noon Sun

Now the height of the noon Sun follows. At noon the Sun crosses the meridian, and @eq:sky-meridian-altitude gives its altitude, $h = \qty{90}{°} - \phi + \delta_\odot$, for $\delta_\odot < \phi$. If $\delta_\odot > \phi$, the Sun crosses north of the zenith, at $h = \qty{90}{°} + \phi - \delta_\odot$.

::: example ex:sky-noon-sun (The noon Sun in Hanoi and in Sydney)
Hanoi is at $\phi = \qty{21.03}{°}$. At the June solstice $\delta_\odot = \qty{23.44}{°}$ is larger than $\phi$, so the Sun crosses north of the zenith, at
$$ h = \qty{90}{°} + \qty{21.03}{°} - \qty{23.44}{°} = \qty{87.59}{°} . $$
At the December solstice $\delta_\odot = -\qty{23.44}{°}$, and $h = \qty{90}{°} - \qty{21.03}{°} - \qty{23.44}{°} = \qty{45.53}{°}$, in the south. Sydney is at $\phi = -\qty{33.87}{°}$. In June the Sun crosses in the north at $|h| = \qty{90}{°} - \qty{33.87}{°} - \qty{23.44}{°} = \qty{32.69}{°}$, and in December at $\qty{90}{°} - \qty{33.87}{°} + \qty{23.44}{°} = \qty{79.57}{°}$. `skychart` gives $\qty{87.59}{°}$, $\qty{45.54}{°}$, $\qty{32.70}{°}$ and $\qty{79.57}{°}$ for the solstices of 2027.
:::

In Hanoi the noon Sun passes through the zenith twice a year, on the days when $\delta_\odot = \phi$: about 26 May and 18 July in 2027. In Ho Chi Minh City it does so about 18 April and 25 August. On those days an upright pole casts no shadow at noon.

## The angle of sunlight

Why is a high Sun warmer? A beam of sunlight of cross-section $S$ carries a fixed power. When the Sun is at the altitude $h$, the beam falls on the ground at a slant and spreads over the area $S/\sin h$, @fig:sky-beam. The power on each square metre of flat ground is the power on each square metre of the beam times $\sin h$.

::: figure fig:sky-beam {fig=a1-01-beam width=0.9}
One beam of sunlight of width 1 m at the noon of the solstices in Hanoi, drawn to scale. (a) In June the Sun is at $\qty{87.6}{°}$, and the beam covers \qty{1.00}{m} of ground. (b) In December the Sun is at $\qty{45.5}{°}$, and the same beam covers \qty{1.40}{m}, so each square metre of ground gets 1/1.40 of the power.
:::

::: example ex:sky-sun-ratio (Sunlight on the ground in June and in December)
In Hanoi the noon Sun is at $h_1 = \qty{87.59}{°}$ at the June solstice and at $h_2 = \qty{45.54}{°}$ at the December solstice. Outside the air, and at the same distance from the Sun, the power on a square metre of flat ground is in the ratio
$$ \frac{\sin h_1}{\sin h_2} = \frac{0.9991}{0.7137} = 1.400 . $$
The June noon gives 40 percent more power on each square metre. The day is also longer in June, 13.4 h against 10.9 h. The two together, summed over the day, give 1.70 times as much sunlight at the top of the air in June as in December. The Earth is a little closer to the Sun in December, and this lowers the two ratios to 1.31 and 1.59. The air takes away more in December too, because the slanted beam crosses more of it.
:::

## The length of the day

The day is also longer in June, but by how much? The Sun rises and sets at the hour angle $\pm H_0$ of @eq:sky-rising, with its declination in place of that of a star. The hour angle of the Sun grows by $\qty{15}{°}$ in each hour of solar time, so the day lasts $2H_0/(\qty{15}{°/h})$. Two small effects make the real day a little longer. The air bends the light of a Sun on the horizon by about $\qty{0.57}{°}$. So we still see the Sun when it is already below the horizon. And sunrise is the moment when the top edge of the Sun appears, not the centre, which is $\qty{0.27}{°}$ lower. The almanacs and `skychart` take the rising and the setting when the centre of the Sun is $\qty{0.833}{°}$ below the horizon.

::: example ex:sky-day-60n (The longest day at 60° N)
At $\phi = \qty{60}{°}$ N, near Helsinki and Saint Petersburg, take the June solstice, $\delta_\odot = \qty{23.44}{°}$. Without the two effects, @eq:sky-rising gives $\cos H_0 = -\tan\qty{60}{°}\tan\qty{23.44}{°} = -0.7509$, so $H_0 = \qty{138.67}{°}$, and the day lasts
$$ \frac{2H_0}{\qty{15}{°/h}} = \frac{\qty{277.35}{°}}{\qty{15}{°/h}} = \qty{18.49}{h} . $$
With the centre of the Sun at $h = -\qty{0.833}{°}$ at the rising, @eq:sky-sin-h gives $\cos H_0 = (\sin(-\qty{0.833}{°}) - \sin\phi\sin\delta_\odot)/(\cos\phi\cos\delta_\odot) = -0.7827$ and $H_0 = \qty{141.50}{°}$, so the day lasts $\qty{18.87}{h}$. The refraction and the size of the Sun add 23 minutes. `skychart` gives 18.87 h for 21 June 2027.
:::

@fig:sky-day-length shows the length of the day through 2027 at four latitudes. At the equator the day lasts 12.1 h all year; the extra 0.1 h comes from the refraction and the radius of the Sun. The further you go from the equator, the larger the swing between summer and winter. In Sydney the long days come in December, when Hanoi has its short ones.

::: figure fig:sky-day-length {fig=a1-01-day-length width=1}
The length of the day, from sunrise to sunset, over 2027 at the equator, in Hanoi, in Sydney and at $\qty{60}{°}$ N, from `skychart`, with refraction. The days at the equinoxes are a little over 12 h at every latitude. Hanoi swings between 10.9 h and 13.4 h, Sydney between 9.9 h and 14.4 h, and $\qty{60}{°}$ N between 5.9 h and 18.9 h.
:::

Far from the equator, @eq:sky-rising can fail: it has no solution when $|\tan\phi\tan\delta_\odot| > 1$. Then the Sun never sets, or never rises. At the June solstice this happens for $\phi > \qty{90}{°} - \varepsilon = \qty{66.56}{°}$: north of this latitude the Sun stays up for at least one whole day. These are the polar circles, at $\pm\qty{66.56}{°}$. The tropics, at $\pm\varepsilon = \pm\qty{23.44}{°}$, are the furthest places from the equator where the noon Sun reaches the zenith, @fig:sky-tropics.

::: figure fig:sky-tropics {fig=a1-01-tropics width=0.8}
The Earth at the June solstice, with the sunlight from the right. The tropics of Cancer and of Capricorn are at $\pm\qty{23.44}{°}$; the Arctic and Antarctic circles at $\pm\qty{66.56}{°}$. North of the Arctic circle the whole circle of a day is in the light; south of the Antarctic circle it is all in the dark. Hanoi, Ho Chi Minh City and Sydney are marked. Not to scale.
:::

@fig:sky-sun-paths puts the paths of the Sun of one day in Hanoi on a chart of altitude and azimuth. In June the Sun rises $\qty{25}{°}$ north of east, at the azimuth $\qty{64.8}{°}$, passes almost through the zenith and sets $\qty{25}{°}$ north of west. In December it rises $\qty{25}{°}$ south of east and stays low in the south.

::: figure fig:sky-sun-paths {fig=a1-01-sun-paths width=1 interactive=sky-sun-year}
The path of the Sun across the sky of Hanoi on 21 June, 20 March and 22 December 2027, altitude against azimuth, from `skychart`, with a dot at each hour of the clock. The June path rises at $\qty{65}{°}$ of azimuth, north of east, and crosses the meridian north of the zenith, at $\qty{87.6}{°}$. The December path rises at $\qty{115}{°}$ and crosses at $\qty{45.5}{°}$ in the south.
:::

## The seasons and the distance

Many people think that the seasons come from the distance to the Sun. The distance does change, because the orbit of the Earth is an ellipse. Through the year the distance to the Sun changes by 3.4 percent, @fig:sky-sun-distance. It is least, $\qty{0.983}{au}$, at the perihelion in early January, and largest, $\qty{1.017}{au}$, at the aphelion in early July. The sunlight falls off as the inverse square of the distance. So in January the Earth gets $(1.017/0.983)^2 = 1.07$ times the sunlight of July, 7 percent more.

::: figure fig:sky-sun-distance {fig=a1-01-sun-distance width=0.9}
The distance from the Earth to the Sun over 2027, in au, with the four seasons of the north marked. The distance is least in early January, in the northern winter, and largest in early July, in the northern summer. The swing is 3.4 percent.
:::

This is the wrong way round for the north: the Earth is closest to the Sun in the northern winter. In Hanoi, the angle gives a factor of 1.4, and the angle and the length of the day together give 1.7. Beside these, the 7 percent is small. The distance would also give both halves of the Earth the same season at the same time. But Sydney has its summer when Hanoi has its winter. So the seasons come from the tilt of the axis. The distance only makes them a little milder in the north and a little harsher in the south.

## The sky computed

The program `skychart` of this volume puts all of the chapter together: the rotation of @eq:sky-rotation, the sidereal time, and the positions of the Sun, the Moon, the planets and the bright stars.

::: simulation sim:sky-skychart (The sky for a date, a time and a place) {sim=skychart}
The program `sims/A1/skychart` takes a date, a time and a place. It gives the altitude and the azimuth of the Sun, the Moon, five planets and 60 bright stars, from the Bright Star Catalogue [@hoffleit1991] (data set `bright-stars`). It finds the local sidereal time, turns each right ascension and declination into an altitude and an azimuth with the matrix of @eq:sky-rotation, and finds the sunrise, the noon and the sunset by iteration. Its tests check that the matrix is a rotation to $10^{-15}$, and that the altitude of the pole is the latitude for every quarter degree of latitude. Its sunrises and sunsets for Hanoi, Sydney and Helsinki on four dates of 2027 agree with the NOAA solar calculator [@gml2026] (data set `noaa-solar`) to 2.6 s. NOAA itself claims 1 minute. Against JPL Horizons [@horizons2026] (data set `horizons-sky`), its Sun agrees to $\qty{0.005}{°}$ and its Moon to $\qty{0.25}{°}$. It gives the equation of time of @fig:sky-eqtime, the day lengths of @fig:sky-day-length and the maps of @sec:sky-coordinates.
:::

::: check chk:sky-sun-year
1. What is the declination of the Sun at the equinoxes? At the June solstice?
2. At what altitude is the noon Sun on the equator at an equinox? At the North Pole at the June solstice?
3. On which day of the year is the noon Sun highest in Sydney? Why is the day of the year with the most sunlight at the top of the air not the day of the perihelion?
:::
