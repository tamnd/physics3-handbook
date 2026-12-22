---
title: The size of the Earth
---

How can anyone measure the whole Earth without leaving home? The Greeks of the fourth century BCE already knew that the Earth is a ball. In the third century BCE Eratosthenes measured how big it is. We first look at the evidence for the ball, then at the geometry of his measurement and at what his numbers were worth. Then you do the same measurement with two cities of Vietnam, or with one city and the declination of the Sun from Chapter 1.

## The evidence for a round Earth

Why did the Greeks believe in a round Earth? Aristotle gave two pieces of evidence in his book *On the Heavens*, and both still work. The first is the shadow of the Earth on the Moon in an eclipse, as in @fig:ems-opening. Its edge is always an arc of a circle. A flat disc would cast a round shadow only when the Sun stood straight behind it. At other times its shadow would be a thin ellipse or a line. Only a sphere casts a round shadow from every direction. The second is the sky itself. A traveller who goes north sees the pole of the sky rise, and one who goes south sees new stars appear in the south. Chapter 1 showed that the altitude of the pole is the latitude, @eq:sky-pole-altitude: it is $\qty{9.2}{°}$ at Cà Mau and $\qty{22.8}{°}$ at Hà Giang. But on a flat Earth the pole would stand at the same height everywhere.

A third piece of evidence comes from the sea. A ship that sails away does not shrink to a point. Its hull goes out of sight first, then the deck, then the top of the mast, as if it went down a hill. The curve of the water hides the lower part, @fig:ems-round-evidence. How far can you see over that curve? The horizon of an eye at the height $h$ above the sea lies where the line of sight touches the sphere, at the distance $d$. There the line of sight is at right angles to the radius, so by Pythagoras

$$ (R + h)^2 = R^2 + d^2 , \qquad d = \sqrt{2Rh + h^2} \approx \sqrt{2Rh} , $$ {#eq:ems-horizon}

where $R$ is the radius of the Earth, and the approximation holds for $h \ll R$. The same rule, seen from the far side, tells how much of a far object is hidden. At the distance $D$ from the eye, its lowest part is hidden up to the height $(D - d)^2/(2R)$.

::: figure fig:ems-round-evidence {fig=a1-02-round-evidence width=1}
Three pieces of evidence for a round Earth. (a) The shadow of the Earth on the Moon in an eclipse has a round edge at every angle. (b) A boat $\qty{15}{km}$ from an eye $\qty{2.0}{m}$ above the sea: the horizon is at $\qty{5.05}{km}$, and the curve of the sea hides the lowest $\qty{7.8}{m}$ of the boat. The height of the bulge is enlarged 300 times, not to scale. (c) The altitude of the pole equals the latitude, so it rises from $\qty{9.2}{°}$ at Cà Mau to $\qty{22.8}{°}$ at Hà Giang.
:::

::: example ex:ems-boat (A boat beyond the horizon)
On the beach at Đà Nẵng your eye is $\qty{2.0}{m}$ above the sea. How far away is the horizon, and how much of a boat $\qty{15}{km}$ away is hidden? Use the mean radius $R = \const{R_E_mean}$.

The horizon is at
$$ d = \sqrt{2Rh} = \sqrt{2 \times \const{R_E_mean} \times \qty{2.0}{m}} = \qty{5.05e3}{m} = \qty{5.05}{km} . $$
The boat is $\qty{15}{km} - \qty{5.05}{km} = \qty{9.95}{km}$ beyond the horizon, so its lowest part is hidden up to
$$ \frac{(D - d)^2}{2R} = \frac{(\qty{9.95e3}{m})^2}{2 \times \const{R_E_mean}} = \qty{7.8}{m} . $$
A fishing boat of Đà Nẵng is a few metres tall, so at $\qty{15}{km}$ only the top of its mast shows, if anything. Refraction in the air bends the light a little around the curve, so in practice a little less is hidden. On a flat sea the boat would shrink but stay whole.
:::

## Eratosthenes at Syene and Alexandria

Eratosthenes of Cyrene was the librarian of the great library of Alexandria, in Egypt, about 240 BCE. His own book on the measurement is lost, so the account that we have comes from the Greek writer Cleomedes, some centuries later [@bowen2004]. It goes like this.

Syene, the Aswan of today, lies south of Alexandria on the Nile. There the Sun at noon on the day of the summer solstice stands straight overhead. The pointer of a sundial there casts no shadow. But at the same moment in Alexandria the pointer does cast a shadow. Eratosthenes measured its angle in a bowl-shaped sundial: one fiftieth of a full circle, $\qty{7.2}{°}$. He took the two cities to be on one meridian, and the distance between them to be 5000 stadia. The stadion was the unit of length of a running track.

Why should one angle give the size of the whole Earth? The geometry rests on two assumptions. The Earth is a sphere, and the Sun is so far away that its rays reach the two cities parallel to each other. Then the angle of the shadow at Alexandria is the angle at the centre of the Earth between the two cities, @fig:ems-eratosthenes.

::: figure fig:ems-eratosthenes {fig=a1-02-eratosthenes width=0.9 interactive=ems-eratosthenes}
The measurement of Eratosthenes. Parallel rays of the Sun reach Syene and Alexandria. At Syene the ray runs along the vertical and the pointer casts no shadow. At Alexandria the ray makes the angle $\Delta\theta = \qty{7.2}{°}$ with the pointer. The verticals of the two cities meet at the centre of the Earth at the same angle $\Delta\theta$, and the arc between the cities is $s = 5000$ stadia. Not to scale.
:::

::: derivation der:ems-circumference (The circumference from the angle of a shadow)
The vertical at each city points away from the centre of the Earth. The ray that grazes the top of the pointer at Alexandria is parallel to the ray that runs down the vertical at Syene. The vertical of Alexandria crosses both lines. The angle between the ray and the pointer at Alexandria, $\Delta\theta$, and the angle between the two verticals at the centre are alternate angles of two parallel lines. So they are equal. The arc $s$ between the cities is the same fraction of the whole circumference $C$ as $\Delta\theta$ is of a full turn:
$$ \frac{s}{C} = \frac{\Delta\theta}{\qty{360}{°}} , \qquad C = \frac{\qty{360}{°}}{\Delta\theta}\, s . $$ {#eq:ems-circumference}
The two cities must be on one meridian, so that the arc runs from north to south. If they are not, $s$ is the distance between the parallels of the two cities, measured along a meridian. The shadows must be read at the local noon of each city, when the Sun is on its meridian.
:::

With $\Delta\theta = \qty{360}{°}/50$ and $s = 5000$ stadia, @eq:ems-circumference gives $C = 50 \times 5000 = 250\,000$ stadia. Later writers give 252 000 stadia.

## What were his numbers worth?

Every input of Eratosthenes was a little off. Aswan is at $\qty{24.09}{°}$ N. In 240 BCE the obliquity of the ecliptic was $\qty{23.72}{°}$, and it shrinks by about $\qty{0.013}{°}$ a century. So the noon Sun of the solstice stood $\qty{0.37}{°}$ from the zenith of Aswan, not overhead. A pointer there cast a shadow 0.0065 of its height, hard to see beside the blur of the edge. Alexandria is at $\qty{31.20}{°}$ N, so the true difference of latitude is $\qty{7.11}{°}$, not $\qty{7.20}{°}$. Aswan is $\qty{3.0}{°}$ east of Alexandria, so the cities are not on one meridian. Along a meridian the two parallels are 788 km apart, but in a straight line on the ground the two cities are 843 km apart.

The largest doubt is the stadion. Greek cities used stadia of different lengths, from about 157.5 m to about 185 m, and we do not know which one Eratosthenes meant. @fig:ems-eratosthenes-numbers shows what his 250 000 stadia become with each. With 157.5 m they give 39 400 km, 1.6 percent below the circumference through the poles, 40 008 km. With 185 m they give 46 300 km, 16 percent above. So the true error of Eratosthenes is somewhere between 2 and 16 percent, and some of his errors cancel. The method is right, and that is what matters: two angles and one distance give the size of a planet.

::: figure fig:ems-eratosthenes-numbers {fig=a1-02-eratosthenes-numbers width=0.9}
The circumference of Eratosthenes, 250 000 stadia, turned into kilometres with three lengths of the stadion that historians discuss: 157.5 m, 166.7 m and 185 m. The dashed line is the circumference through the poles, 40 008 km, from the GRS80 ellipsoid. The same method with the true latitudes of Alexandria and Aswan and the distance of 788 km between their parallels gives 39 900 km.
:::

Even a perfect measurement in Vietnam gives less than 40 008 km, because the Earth is a little flattened. The value 40 008 km is the circumference through the poles, from the GRS80 ellipsoid of the Earth. One degree of latitude on it is 110.57 km long at the equator and 111.69 km at the poles. A measurement over a short arc near Vietnam gives the length of a degree there, about 110.66 km. That gives a circumference of 39 840 km. The difference from 40 008 km, 0.4 percent, is a real effect of the shape of the Earth, not an error.

## Noon and the shortest shadow

@eq:ems-circumference needs the angle of the Sun at local noon, when the Sun crosses the meridian. Then the Sun is highest in the sky, and a vertical stick casts its shortest shadow, pointing due north from Vietnam. @fig:ems-shadow-day follows the tip of the shadow of a stick $\qty{1.00}{m}$ tall in Hanoi through one day. But local noon is not 12:00 on the clock. On 20 March 2027 the local noon of Hanoi comes at 12:04:11, from `skychart`. The clock of Vietnam keeps the time of the meridian $\qty{105}{°}$ E. Hanoi is $\qty{0.85}{°}$ east of it, which brings the noon 3.4 min earlier. The equation of time of that day delays it by 7.6 min (@sec:sky-time).

::: figure fig:ems-shadow-day {fig=a1-02-shadow-day width=0.9}
The tip of the shadow of a vertical stick $\qty{1.00}{m}$ tall in Hanoi, from 08:00 to 16:00, seen from above, with north up. On 20 March 2027, less than a day before the equinox, the tip moves on a nearly straight line from west to east. The shortest shadow, $\qty{0.390}{m}$ toward the north, comes at the local noon, 12:04, from `skychart`. On 15 October 2027 the tip draws a curve, and the shortest shadow, $\qty{0.565}{m}$, comes at 11:42.
:::

Near noon the length of the shadow changes slowly, so its shortest length is easy to read but its time is not. A better way to find the noon is by symmetry. Mark the tip of the shadow on the ground at equal times before and after noon. Two points of equal length lie on either side of the meridian. So the line from the foot of the stick to the middle of the two points is the north-south line. @sec:ems-shadow-lab uses both ways.

Why does the tip run straight in March but curve in October? At the equinox the Sun moves along the celestial equator, and its rays sweep a plane that is parallel to the equator of the Earth. The tip of the shadow then runs on a straight line, the intersection of that plane with the ground. On other days the rays sweep a cone, and the tip draws a curve, a hyperbola in Vietnam.

## Two cities in Vietnam

You can repeat the measurement of Eratosthenes with a friend in another city, and neither of you needs the Sun overhead. Each of you reads the angle of the Sun from the zenith at local noon. The difference of the two angles is then the angle at the centre of the Earth, @fig:ems-hanoi-hcmc. The declination of the Sun drops out, because it is the same for both on the same day.

::: figure fig:ems-hanoi-hcmc {fig=a1-02-hanoi-hcmc width=0.9}
Hanoi and Ho Chi Minh City on 20 March 2027, at the local noon of each, 12:04 and 12:01. The Sun stands $\qty{21.31}{°}$ from the zenith of Hanoi and $\qty{11.09}{°}$ from that of Ho Chi Minh City, so the verticals of the two cities meet at $\qty{10.22}{°}$ at the centre of the Earth. The parallels of the two cities are 1129 km apart along a meridian. Not to scale.
:::

::: example ex:ems-two-cities (The Earth from Hanoi and Ho Chi Minh City)
On 20 March 2027 a reader in Hanoi and a reader in Ho Chi Minh City each stand a stick $\qty{1.000}{m}$ tall upright. Each measures the shortest shadow of the stick. The shadow in Hanoi is $\qty{0.390}{m}$, and in Ho Chi Minh City $\qty{0.196}{m}$, both toward the north. The parallels of the two cities are 1129 km apart along a meridian. Find the circumference of the Earth.

The angle of the Sun from the zenith is $z = \arctan(s/L)$ for a shadow $s$ of a stick $L$:
$$ z_\mathrm{HN} = \arctan 0.390 = \qty{21.31}{°} , \qquad z_\mathrm{HCM} = \arctan 0.196 = \qty{11.09}{°} . $$
Both shadows point north, so the Sun is south of both zeniths, and the angle at the centre is the difference, $\Delta\theta = \qty{21.31}{°} - \qty{11.09}{°} = \qty{10.22}{°}$. By @eq:ems-circumference,
$$ C = \frac{\qty{360}{°}}{\qty{10.22}{°}} \times \qty{1129}{km} = \qty{39770}{km} . $$
This is 0.6 percent below 40 008 km. Of that, 0.4 percent is the flattening of the Earth, and the rest is the reading of the shadows. An error of 1 mm in a shadow moves $z$ by $\qty{0.05}{°}$ and $C$ by 0.5 percent.
:::

Does it matter that the two cities are not on one meridian? Ho Chi Minh City is $\qty{0.78}{°}$ east of Hanoi, so its noon comes 3.1 min earlier. But in 3 min the declination of the Sun changes by less than $\qty{0.001}{°}$. So each reader can measure at the local noon of their own city. What counts in @eq:ems-circumference is only the distance from north to south.

## One city and the declination of the Sun

Eratosthenes needed Syene, where the Sun stood overhead. Today you know where the Sun is overhead on any day: at the latitude equal to its declination, which Chapter 1 gives, @eq:sky-sun-declination. So one reader in one city can do the whole measurement. Measure the angle of the Sun from your zenith at local noon, $z$. It is the angle at the centre between you and the place where the Sun is overhead. If the Sun is south of your zenith,
$$ z = \phi - \delta_\odot , $$ {#eq:ems-noon-zenith}
where $\phi$ is your latitude. The arc $s$ is the distance from your parallel to the parallel of latitude $\delta_\odot$, which you measure on a map with its scale bar.

::: example ex:ems-one-city (The Earth from one city)
On 20 March 2027 the shortest shadow of a stick $\qty{1.000}{m}$ tall in Hanoi is $\qty{0.390}{m}$ toward the north. `skychart` gives the declination of the Sun at the noon of Hanoi that day as $\delta_\odot = -\qty{0.25}{°}$. On a map, the parallel of Hanoi is 2354 km north of the parallel $\qty{0.25}{°}$ S. Find the circumference.

The angle from the zenith is $z = \arctan 0.390 = \qty{21.31}{°}$. This is the angle at the centre between Hanoi and the point where the Sun is overhead, $\qty{0.25}{°}$ S. So
$$ C = \frac{\qty{360}{°}}{\qty{21.31}{°}} \times \qty{2354}{km} = \qty{39770}{km} . $$
The latitude of Hanoi follows from @eq:ems-noon-zenith too: $\phi = z + \delta_\odot = \qty{21.31}{°} - \qty{0.25}{°} = \qty{21.06}{°}$, against $\qty{21.03}{°}$ on the map.
:::

But does the map not hide the size of the Earth in its scale? It does not, so the argument does not run in a circle. The scale bar of a map comes from surveys on the ground, by triangles measured with tapes and angles. Surveyors of the eighteenth century measured the arc of one degree in this way, in Lapland and in Peru. They found the Earth flattened at the poles.

::: check chk:ems-size-of-earth
1. On some day the noon Sun is $\qty{5.0}{°}$ from the zenith in city A and $\qty{12.0}{°}$ in city B, $\qty{780}{km}$ to the north. In both cities the Sun is to the south of the zenith. Find the circumference of the Earth.
2. On the June solstice the noon Sun is $\qty{2.41}{°}$ north of the zenith in Hanoi. How long is the shadow of a stick $\qty{1.00}{m}$ tall, and which way does it point?
3. Why must the rays of the Sun be parallel for @eq:ems-circumference? What would change if the Sun were only a few thousand kilometres away?
:::
